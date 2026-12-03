#!/usr/bin/env python3
"""Economics Research Evaluation Framework, method edition 1.6 (universal protocol 1.0).

Deterministic arithmetic and structural checks of a filled review folder. The script does not judge meaning,
verify sources or decide that a manuscript is ready: reviewers make every judgement and record its reason.
The separate discipline_profile.py checker verifies discipline profile structure and approval records.

Usage: python scripts/score_review.py REVIEW_DIR --historical [--output result.json]
Standard library only. Exit code 2 means the worksheets have structural errors.
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal as D, InvalidOperation
from pathlib import Path

from narrative_audit import gate_status, recorded, score_narrative

ROOT = Path(__file__).resolve().parent.parent
RULES = json.loads((ROOT / "rubric.json").read_text(encoding="utf-8"))
LW = {x["id"]: D(x["weight"]) for x in RULES["groups"]["L"]["items"]}
PARAGRAPH_CONTRIBUTION_EDITION = "1.6"
DIAGNOSTIC_WEIGHTS = {
    "1.4": LW,
    "1.5": {criterion: weight for criterion, weight in LW.items() if criterion != "L01"},
    PARAGRAPH_CONTRIBUTION_EDITION: {criterion: LW[criterion] for criterion in RULES["language_diagnostic_criteria"]},
}
# Categorical values may be written in English or in the Chinese of the original framework.
CP_STATUS = {"sufficient": "sufficient", "充分": "sufficient", "partial": "partial", "部分": "partial",
             "missing": "missing", "缺失": "missing", "ne": "NE"}
EDGE_VALIDITY = {"valid": "valid", "成立": "valid", "partly valid": "partly valid", "部分成立": "partly valid",
                 "invalid": "invalid", "不成立": "invalid", "ne": "NE"}


def norm(value, table):
    v = (value or "").strip()
    return table.get(v.lower(), v)


def rank(score):
    if score is None:
        return None
    return next(i + 1 for i, t in enumerate(RULES["rank_thresholds"]) if score >= D(t))


def serial(x):
    if isinstance(x, D):
        return str(x)
    raise TypeError(type(x))


def score_final_review(meta, full_inventory, reader_gate):
    rule = RULES["final_review"]
    record = meta.get("final_review")
    if "final_review" not in meta and meta.get("method_edition") != rule["introduced_in"]:
        return None

    pending, failures = [], []
    record = record if isinstance(record, dict) else {}
    manuscript_hash, review_hash = meta.get("sha256"), record.get("manuscript_sha256")
    version_matches = record.get("version") == rule["version"]
    hash_matches = (isinstance(manuscript_hash, str) and re.fullmatch("[0-9a-fA-F]{64}", manuscript_hash)
                    and isinstance(review_hash, str) and review_hash.lower() == manuscript_hash.lower())
    if not version_matches:
        pending.append("final review is missing or its rule version differs")
    if not hash_matches:
        pending.append("final review must be bound to the valid manuscript SHA-256")
    if not full_inventory:
        pending.append("whole-manuscript inventory is not verified or has structural errors")

    def judgements(field, required_checks):
        rows = record.get(field)
        rows = rows if isinstance(rows, dict) else {}
        checked = {}
        for name in required_checks:
            row = rows.get(name)
            row = row if isinstance(row, dict) else {}
            verdict = row.get("status")
            required = ("evidence", "finding", "action") if verdict == "FAIL" else ("evidence", "finding")
            if not (version_matches and hash_matches and verdict in ("PASS", "FAIL")
                    and all(recorded(row.get(key)) for key in required)):
                verdict = "UNKNOWN"
                pending.append(name + ": missing or unverified assessment evidence")
            if verdict == "FAIL":
                failures.append(name + ": evidenced defect requiring revision")
            checked[name] = verdict
        return checked

    checks = judgements("checks", rule["checks"])
    if version_matches and hash_matches:
        if reader_gate == "UNKNOWN":
            pending.append("comprehension: independent Agent reader evidence is incomplete")
            if checks["comprehension"] == "PASS":
                checks["comprehension"] = "UNKNOWN"
        elif reader_gate == "FAIL":
            failures.append("comprehension: independent Agent reader gate failed")
            checks["comprehension"] = "FAIL"
    gate = "FAIL" if failures else ("UNKNOWN" if pending else "PASS")
    return {"version": rule["version"], "gate": gate, "checks": checks,
            "pending": pending, "known_failures": failures}


def read_metadata(folder):
    try:
        return json.loads((folder / "review.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


def number(value, maxval, where, errors, integer=False, allow_na=False):
    text = str(value) if isinstance(value, (int, float, D)) else str(value or "").strip()
    if text in ("", "NE", "UNKNOWN"):
        return None
    if text == "N/A" and allow_na:
        return "N/A"
    try:
        result = D(text)
    except InvalidOperation:
        errors.append(f"{where}: not a valid score: {text}")
        return None
    if not result.is_finite() or not 0 <= result <= maxval or (integer and result != result.to_integral_value()):
        errors.append(f"{where}: score must be 0-{maxval}" + (" (integer)" if integer else ""))
        return None
    return result


def score_academic(rows, errors, pending):
    academic = {}
    for group in ("N", "V", "E", "C1", "C2", "C3", "A"):
        rubric = RULES["groups"][group]
        scores, weight, partial = {}, D(0), D(0)
        for item in rubric["items"]:
            criterion = item["id"]
            row = rows.get(criterion, {})
            dependency = RULES["academic_dependencies"].get(criterion)
            if dependency:
                value = academic[dependency]["total"]
                entered = number(row.get("score", "NE"), 100, criterion, errors)
                if entered is not None and entered != value:
                    errors.append(f"{criterion}: a hand-entered value must equal the {dependency} total")
            else:
                value = number(row.get("score", "NE"), rubric["scale"], criterion, errors, integer=rubric["scale"] == 5)
            if value is not None:
                weight += D(item["weight"])
                partial += value * D(item["weight"]) / D(rubric["scale"])
                if not dependency and (not row.get("evidence") or not row.get("reason")):
                    pending.append(criterion + " score lacks evidence or a reason (provisional)")
            scores[criterion] = value
        total = partial if weight == 100 else None
        academic[group] = {"scores": scores, "assessed_weight": weight, "partial_score": partial, "total": total,
                           "rank": rank(total) if group in ("A", "N", "V") else None}
    return academic


def score_review(folder, unit_diagnostics=False):
    folder = Path(folder)
    meta = read_metadata(folder)
    edition = meta.get("method_edition")
    # These version markers identify records created before method_edition was recorded.
    unversioned_history = edition is None and (
        "language_rubric_version" in meta or "statement_validity_rubric_version" in meta
    )
    if edition in ("1.0", "1.1", "1.2", "1.3") or unversioned_history:
        return score_legacy_review(folder, meta)

    result = score_current_review(folder, meta)
    if unit_diagnostics:
        legacy_metadata = dict(meta, method_edition="1.3", language_rubric_version=RULES["language_version"],
                               statement_validity_rubric_version=RULES["statement_validity_version"])
        diagnostic_edition = None if result["method_edition"] == "1.4" else result["method_edition"]
        legacy = score_legacy_review(folder, legacy_metadata, diagnostic_edition=diagnostic_edition)
        result["optional_unit_diagnostics"] = {
            "language": {key: value for key, value in legacy["language"].items() if key != "gate"},
            "statement_validity": {key: value for key, value in legacy["statement_validity"].items() if key != "gate"},
            "structural_errors": legacy["structural_errors"],
        }
    return result


def score_current_review(folder, meta):
    errors, pending, academic_pending = [], [], []
    edition = meta.get("method_edition")
    version = meta.get("rubric_version")
    supported = isinstance(edition, str) and edition in DIAGNOSTIC_WEIGHTS
    if (edition is not None and not supported) or version not in (None, RULES["version"]):
        errors.append("rule version mismatch: check the rules and templates first; never mix versions")
    edition = edition if supported else RULES["method_edition"]
    language_weights = DIAGNOSTIC_WEIGHTS[edition]
    weight_basis = sum(language_weights.values())

    def read_scores(name):
        path = folder / (name + ".csv")
        if not path.exists():
            return {}
        rows = {}
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                if not any(row.values()):
                    continue
                values = {key: (value or "").strip() for key, value in row.items() if key is not None}
                key = values.get("id", "")
                if not key or key in rows:
                    errors.append(f"{name}: missing or duplicate ID {key}")
                    continue
                rows[key] = values
        return rows

    for key in ("review_id", "work_id", "version", "sha256", "reviewer", "date", "review_scope", "core_proposition"):
        if not recorded(meta.get(key)):
            pending.append("review.json lacks " + key)
    digest = meta.get("sha256")
    if digest and (not isinstance(digest, str) or not re.fullmatch("[0-9a-fA-F]{64}", digest)):
        errors.append("sha256 has the wrong format")
    academic = score_academic(read_scores("academic_scores"), errors, academic_pending)

    language_rows = read_scores("language_scores")
    method = meta.get("language_method")
    scope = meta.get("language_scope")
    language_scope_confirmed = method in RULES["language_diagnostic_methods"] and recorded(scope)
    if language_rows and not language_scope_confirmed:
        pending.append("record a language diagnostic method and describe the passages examined")
    for criterion in sorted(language_rows.keys() - language_weights.keys()):
        if criterion in LW:
            errors.append(f"language_scores: {criterion} is retired in method edition {edition}; use the record's original edition for replay")
        else:
            errors.append("language_scores: unknown criterion " + criterion)
    scores, assessed_weight, partial = {}, D(0), D(0)
    for criterion, weight in language_weights.items():
        row = language_rows.get(criterion, {})
        score = number(row.get("score", "NE"), 100, criterion, errors)
        if score is not None and not (recorded(row.get("evidence")) and recorded(row.get("reason"))):
            pending.append(criterion + " diagnostic score lacks a location or reason")
            score = None
        if score is not None:
            assessed_weight += weight
            partial += score * weight / 100
        scores[criterion] = score
    complete_language = language_scope_confirmed and assessed_weight == weight_basis
    if weight_basis != 100:
        assessed_weight = assessed_weight * 100 / weight_basis
        partial = partial * 100 / weight_basis

    recorded_gates = meta.get("gates", {})
    gate_evidence = meta.get("gate_evidence", {})
    if not isinstance(recorded_gates, dict) or not isinstance(gate_evidence, dict):
        errors.append("gates and gate_evidence must be objects")
        recorded_gates, gate_evidence = {}, {}
    gates = {}
    for key in ("G1", "G2", "G3", "G4", "G5"):
        state = recorded_gates.get(key, "UNKNOWN")
        if state not in ("PASS", "FAIL", "UNKNOWN"):
            errors.append(key + " must be PASS, FAIL or UNKNOWN")
            state = "UNKNOWN"
        if state != "UNKNOWN" and not recorded(gate_evidence.get(key)):
            pending.append(key + " has a recorded decision without an evidence location")
            if state == "PASS":
                state = "UNKNOWN"
        gates[key] = state

    science = gate_status(gates.values())
    if science == "PASS" and (errors or not digest):
        science = "UNKNOWN"
    return {
        "framework": RULES["framework"], "rule_version": RULES["version"], "method_edition": edition,
        "review_id": meta.get("review_id"), "academic": academic, "G_status": gates,
        "gate_evidence": gate_evidence, "scientific_status": science, "review_depth": meta.get("review_depth"),
        "language": {"method": method, "scope": scope, "scores": scores, "assessed_weight": assessed_weight,
                     "partial_score": partial, "total": partial if complete_language else None},
        "structural_errors": errors, "academic_pending": academic_pending, "pending": pending,
        "notice": ("Arithmetic and reported scientific decisions only. Language diagnostics do not decide readiness. "
                   "If structural_errors is not empty, scores are for debugging only."),
    }


def score_legacy_review(folder, meta, *, diagnostic_edition=None):
    errors, pending, failures, academic_pending = [], [], [], []
    language_weights = LW if diagnostic_edition is None else DIAGNOSTIC_WEIGHTS[diagnostic_edition]
    paragraph_contribution = diagnostic_edition == PARAGRAPH_CONTRIBUTION_EDITION
    weight_basis = sum(language_weights.values())

    def read(name):
        p = folder / (name + ".csv")
        if not p.exists():
            pending.append("missing table " + p.name)
            return []
        with p.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        return [{k: (v or "").strip() for k, v in r.items() if k is not None} for r in rows if any(v for v in r.values())]

    if not (folder / "review.json").exists():
        pending.append("missing review.json")
    language_version = meta.get("language_rubric_version")
    required_reader_kind = (RULES["language_reader_kinds"].get(language_version)
                            if isinstance(language_version, str) else None)
    versions_match = (meta.get("rubric_version") == RULES["version"] and required_reader_kind is not None
                      and meta.get("statement_validity_rubric_version") == RULES["statement_validity_version"])
    if not versions_match:
        errors.append("rule version mismatch: check the rules and templates first; never mix versions")

    def keyed(name, idkey):
        out = {}
        for r in read(name):
            key = r.get(idkey, "")
            if not key:
                errors.append(f"{name}: missing {idkey}")
                continue
            if key in out:
                errors.append(f"{name}: duplicate ID {key}")
                continue
            out[key] = r
        return out

    def num(value, maxval, where, integer=False, allow_na=False):
        return number(value, maxval, where, errors, integer, allow_na)

    def has(r, k, where):
        if not r.get(k):
            pending.append(f"{where}: missing {k}")
            return False
        return True

    def need_status(k):
        st = meta.get(k, "UNKNOWN")
        if st == "FAIL":
            failures.append(k + " failed")
        elif st != "PASS":
            pending.append(k + " not yet confirmed")

    # Academic groups: the N and V totals are the only inputs to A02 and A06.
    academic = score_academic(keyed("academic_scores", "id"), errors, academic_pending)

    # Inventories. Language scores are 0-4; N/A only where the rules allow it and with a reason.
    chapters = keyed("chapters", "chapter_id")
    paragraphs = keyed("paragraphs", "paragraph_id")
    sentences = keyed("sentences", "sentence_id")
    links = keyed("links", "edge_id")
    claims = keyed("claims", "claim_id")
    branches = keyed("cp_map", "branch_id")
    evidence = keyed("evidence", "evidence_id")
    issues = keyed("issues", "issue_id")
    cp = keyed("cp_checks", "id")
    for i in range(1, 7):
        r = cp.get(f"CP{i:02}", {})
        st = norm(r.get("status", "NE"), CP_STATUS) or "NE"
        if st != "sufficient":
            academic_pending.append(f"CP{i:02} completeness is {st}; reviewed under CP and G, it does not decide L directly")
        if st == "sufficient" and not r.get("evidence"):
            academic_pending.append(f"CP{i:02} lacks a location")
    if not meta.get("core_proposition"):
        pending.append("missing the full core proposition (CP)")
    for k, rows in [("chapters", chapters), ("paragraphs", paragraphs), ("sentences", sentences), ("links", links), ("claims", claims)]:
        count = meta.get("inventory_counts", {}).get(k)
        if count is None:
            pending.append(f"{k}: no independently checked inventory count")
        elif count != len(rows):
            errors.append(f"{k}: inventory count {count} differs from {len(rows)} records")
    for key in ("review_id", "work_id", "version", "sha256", "reviewer", "date", "review_scope"):
        if not meta.get(key):
            pending.append("review.json lacks " + key)
    manuscript_hash = meta.get("sha256")
    valid_manuscript_hash = isinstance(manuscript_hash, str) and re.fullmatch("[0-9a-fA-F]{64}", manuscript_hash) is not None
    if manuscript_hash and not valid_manuscript_hash:
        errors.append("sha256 has the wrong format")
    for key in ("inventory_verified", "full_scope_verified", "cp_trace_verified", "fidelity_verified", "cross_document_verified"):
        need_status(key)

    def check_branch_ids(r, where):
        for b in r.get("branch_ids", "").split(";"):
            if b.strip() and b.strip() not in branches:
                errors.append(where + " cites unregistered branch " + b.strip())

    for b, r in branches.items():
        for k in ("proposition", "evidence_type", "status", "boundary", "cp_id"):
            has(r, k, b)
    for ch, r in chapters.items():
        check_branch_ids(r, ch)
        for k in ("source", "name", "task", "branch_ids", "location"):
            has(r, k, ch)
        if r.get("main") not in ("YES", "NO"):
            pending.append(ch + " main-section flag not set")
        if r.get("main") == "YES":
            if r.get("task_status") == "FAIL":
                failures.append(ch + " section task not achieved")
            elif r.get("task_status") != "PASS":
                pending.append(ch + " section task not yet checked")
    if not any(r.get("main") == "YES" for r in chapters.values()):
        pending.append("no main section registered")

    per_dim = defaultdict(list)
    per_ch = defaultdict(lambda: defaultdict(list))

    def add(dim, row, uid, ch, na=False, na_reason="na_reason"):
        v = num(row.get(dim, "NE"), 4, uid + "/" + dim, True, na)
        if v == "N/A":
            if not row.get(na_reason):
                errors.append(uid + "/" + dim + " N/A without a reason")
            return
        if v is not None and v < 4 and not row.get("reason"):
            pending.append(uid + "/" + dim + " scored below 4 without a specific reason")
        per_dim[dim].append(v)
        per_ch[ch][dim].append(v)
        if v is None:
            pending.append(uid + "/" + dim + " not scored")

    seq = defaultdict(list)
    bypara, bych, claim_count = Counter(), Counter(), Counter()
    fields = ("source", "location", "original_text")
    if diagnostic_edition is None:
        fields += ("plain_meaning",)
    if not paragraph_contribution:
        fields += ("function", "branch_ids", "trace_path")
    sentence_dimensions = [
        dim for dim in ("L01", "L02", "L04", "L07")
        if dim in language_weights and not (dim == "L04" and paragraph_contribution)
    ]
    for sid, r in sentences.items():
        ch, p, source = r.get("chapter_id", ""), r.get("paragraph_id", ""), r.get("source", "")
        if ch not in chapters:
            errors.append(sid + " has no valid section")
        if p not in paragraphs or paragraphs[p].get("chapter_id") != ch:
            errors.append(sid + " paragraph does not match its section")
        if ch in chapters and chapters[ch].get("source") != source:
            errors.append(sid + " source does not match its section")
        bypara[p] += 1
        bych[ch] += 1
        for k in fields:
            has(r, k, sid)
        if not paragraph_contribution:
            if r.get("function") == "UNLINKED":
                failures.append(sid + " cannot be traced to the core argument")
            elif r.get("function") not in ("DIRECT", "INDIRECT", "BOUNDARY", "STRUCTURAL", "SUMMARY"):
                pending.append(sid + " argumentative function not set")
            for b in r.get("branch_ids", "").split(";"):
                if b.strip() and b.strip() not in branches:
                    errors.append(sid + " cites unregistered branch " + b.strip())
        try:
            order = int(r.get("order", ""))
            if order < 1:
                raise ValueError
            seq[source].append((order, sid))
        except ValueError:
            errors.append(sid + " order must be a positive integer")
        for dim in sentence_dimensions:
            add(dim, r, sid, ch, na=dim == "L02", na_reason="L02_na_reason")
    for p, r in paragraphs.items():
        check_branch_ids(r, p)
        ch = r.get("chapter_id", "")
        if ch not in chapters:
            errors.append(p + " has no valid section")
        if not bypara[p]:
            pending.append(p + " has no sentence inventory")
        for k in ("location", "purpose", "branch_ids", "explanation"):
            has(r, k, p)
        if paragraph_contribution:
            add("L04", r, p, ch)
        add("L05", r, p, ch, True)
    for ch in chapters:
        if not bych[ch]:
            pending.append(ch + " has no sentences")

    adj, pairset = set(), set()
    for e, r in links.items():
        to, fr, ch = r.get("to_id", ""), r.get("from_id", ""), r.get("chapter_id", "")
        kind, relation = r.get("kind", ""), r.get("relation", "")
        if to not in sentences or sentences[to].get("chapter_id") != ch:
            errors.append(e + " target ID or section is wrong")
        if fr not in sentences and fr not in evidence and fr not in claims:
            errors.append(e + " source is not a registered sentence, claim or evidence item")
        if kind in ("sentence", "paragraph", "section"):
            if (fr, to) in adj:
                errors.append(e + " duplicate adjacency edge")
            adj.add((fr, to))
            if fr in sentences and to in sentences:
                a, b = sentences[fr], sentences[to]
                expected = ("section" if a.get("chapter_id") != b.get("chapter_id")
                            else "paragraph" if a.get("paragraph_id") != b.get("paragraph_id") else "sentence")
                if kind != expected or a.get("source") != b.get("source"):
                    errors.append(e + " adjacency level or source is wrong")
        elif kind != "dependency":
            errors.append(e + " unknown edge kind")
        if (fr, to, relation) in pairset:
            errors.append(e + " duplicate relation")
        pairset.add((fr, to, relation))
        if not re.fullmatch(r"R(0[1-9]|1[0-2])", relation):
            errors.append(e + " relation code is not R01-R12")
        for k in ("logic", "validity"):
            has(r, k, e)
        validity = norm(r.get("validity"), EDGE_VALIDITY)
        if validity not in ("valid", "partly valid", "invalid", "NE"):
            pending.append(e + " validity not decided")
        if validity == "NE":
            pending.append(e + " validity still to be checked")
        if validity == "invalid":
            failures.append(e + " a necessary logical relation is invalid")
        add("L03", r, e, ch)
    expected_adj = set()
    for source, items in seq.items():
        items.sort()
        if len(set(n for n, _ in items)) != len(items):
            errors.append(source + " duplicate order numbers")
        if [n for n, _ in items] != list(range(1, len(items) + 1)):
            errors.append(source + " order numbers are not consecutive")
        for (_, a), (_, b) in zip(items, items[1:]):
            expected_adj.add((a, b))
            if (a, b) not in adj:
                pending.append(f"missing adjacency edge {a} -> {b}")
    if adj - expected_adj:
        errors.append("an adjacency edge links sentences that are not adjacent; mark it as a dependency")
    for c, r in claims.items():
        check_branch_ids(r, c)
        sid, ch = r.get("sentence_id", ""), r.get("chapter_id", "")
        claim_count[sid] += 1
        if sid not in sentences or sentences[sid].get("chapter_id") != ch:
            errors.append(c + " sentence or section is wrong")
        for k in ("claim", "branch_ids", "evidence_type", "evidence_ids", "verification_scope", "status", "boundary"):
            has(r, k, c)
        for eid in r.get("evidence_ids", "").split(";"):
            if eid.strip() and eid.strip() not in evidence:
                errors.append(c + " cites unregistered evidence " + eid.strip())
        add("L06", r, c, ch)
    for sid, r in sentences.items():
        if r.get("has_claims") == "YES" and not claim_count[sid]:
            pending.append(sid + " has claims but no claim record")
        elif r.get("has_claims") == "NO" and claim_count[sid]:
            errors.append(sid + " has_claims conflicts with the claim records")
        elif r.get("has_claims") not in ("YES", "NO"):
            pending.append(sid + " claim applicability not reviewed")

    def dimstat(arr):
        n = len(arr)
        m = sum(v is not None for v in arr)
        subset = (sum(v for v in arr if v is not None) * D(100) / (4 * m)) if m else None
        return {"applicable": n, "scored": m, "coverage": D(m) / n if n else None, "partial_mean": subset,
                "score": subset if m == n and n > 0 else None}

    lang = {i: dimstat(per_dim[i]) for i in language_weights}
    complete = all(x["score"] is not None for x in lang.values())
    total = sum(lang[i]["score"] * w / 100 for i, w in language_weights.items()) if complete else None
    if total is not None and weight_basis != 100:
        total = total * 100 / weight_basis
    if not complete:
        pending.append(f"not all {len(language_weights)} L dimensions have complete scores"
                       if diagnostic_edition is not None else "not all seven L dimensions have complete scores")
    th = RULES["language_gate"]
    if total is not None and total < D(th["total"]):
        failures.append("L total below the gate")
    for i, v in lang.items():
        minimum = D(th.get(i, th["others"]))
        if v["score"] is not None and v["score"] < minimum:
            failures.append(f"{i} below {minimum}")
    cstats = {}
    for ch, r in chapters.items():
        ds = {i: dimstat(per_ch[ch][i]) for i in language_weights}
        app = [i for i in language_weights if ds[i]["applicable"] > 0]
        applicable_weight = sum(language_weights[i] for i in app)
        ct = (sum(ds[i]["score"] * language_weights[i] for i in app) / applicable_weight
              if app and all(ds[i]["score"] is not None for i in app) else None)
        if weight_basis != 100:
            applicable_weight = applicable_weight * D(100) / weight_basis
        cstats[ch] = {"scores": ds, "applicable_dimensions": app, "applicable_weight": applicable_weight,
                      "total": ct, "main": r.get("main"), "task_status": r.get("task_status")}
        if r.get("main") == "YES":
            if ct is None:
                pending.append(ch + " section score incomplete")
            elif ct < D(th["main_chapter"]):
                failures.append(ch + " section score below the gate")
    openhi = []
    for uid, r in issues.items():
        severity, status = r.get("severity"), r.get("status")
        if severity not in ("P0", "P1", "P2", "P3"):
            errors.append(uid + " severity must be P0-P3")
        if status not in ("OPEN", "IN_PROGRESS", "RECHECK", "CLOSED"):
            pending.append(uid + " status unclear")
        closed = status == "CLOSED" and all(r.get(k) for k in ("verification", "reviewer", "date"))
        if status == "CLOSED" and not closed:
            pending.append(uid + " closed without verification, reviewer and date")
        is_w_only = (r.get("dimension") in {"W", *RULES["narrative_gate"]["required_gates"]}
                     and not any(field.strip().startswith("L") for field in r.get("related_gates", "").split(";")))
        if severity in ("P0", "P1") and not closed and not is_w_only:
            openhi.append(uid)
    if openhi:
        failures.append("open P0/P1: " + ",".join(openhi))

    reader_error_start = len(errors)
    readers = keyed("reader_test", "question_id")
    reader_pending, reader_failures = [], []
    unrecorded = {"", "UNKNOWN", "NE", "N/A"}
    read_scores, crit = {}, []
    question_count = th["reader_question_count"]
    if set(readers) != {f"Q{i}" for i in range(1, question_count + 1)}:
        reader_pending.append(f"the reader test must have exactly the questions Q1-Q{question_count}")
    for uid, r in readers.items():
        v = num(r.get("score", "NE"), 2, uid, True)
        read_scores[uid] = v
        for k in ("question", "expected_answer", "source_location", "actual_answer", "reason"):
            value = r.get(k, "")
            if not value or (required_reader_kind == "AGENT" and value.upper() in unrecorded):
                reader_pending.append(f"{uid}: missing {k}")
        if r.get("critical") == "YES":
            crit.append(uid)
            if v is not None and v < D(th["reader_critical_score"]):
                reader_failures.append(uid + " critical question not fully understood")
        elif r.get("critical") != "NO":
            reader_pending.append(uid + " critical flag must be YES or NO")
    rt = (sum(read_scores.values())
          if len(read_scores) == question_count and all(v is not None for v in read_scores.values()) else None)
    if rt is None:
        reader_pending.append("reader test incomplete")
    elif rt < D(th["reader_total"]):
        reader_failures.append(f"reader test below {th['reader_total']}/{th['reader_max']}")
    if len(crit) < 3:
        reader_pending.append("at least three reader questions (core proposition, key indicator, evidence boundary) must be marked critical")
    if len(errors) != reader_error_start:
        reader_pending.append("reader worksheet has structural errors")

    reader_hash = meta.get("reader_manuscript_sha256")
    if not versions_match:
        reader_pending.append("reader test rule version mismatch")
    elif required_reader_kind == "HUMAN":
        if (meta.get("reader_kind") != "HUMAN" or meta.get("reader_independent") != "PASS"
                or not meta.get("reader_date") or not meta.get("reader_evidence")):
            reader_pending.append("no independent human reader test with evidence")
    elif required_reader_kind == "AGENT":
        if meta.get("reader_kind") != "AGENT":
            reader_pending.append("no formal Agent reader test (reader_kind must be AGENT)")
        if meta.get("reader_independent") != "PASS":
            reader_pending.append("Agent reader independence unverified (reader_independent must be PASS)")
        if meta.get("reader_isolated") != "PASS":
            reader_pending.append("Agent reader isolation to the manuscript and questions unverified (reader_isolated must be PASS)")
        for key in ("reader_agent", "reader_run_id", "reader_date", "reader_evidence"):
            value = meta.get(key)
            if not isinstance(value, str) or value.strip().upper() in unrecorded:
                reader_pending.append("Agent reader record lacks " + key)
        if not (valid_manuscript_hash and isinstance(reader_hash, str) and reader_hash.lower() == manuscript_hash.lower()):
            reader_pending.append("reader_manuscript_sha256 must match the valid SHA-256 in review.json")

    # Under L-V1.1 only a complete, qualifying run can establish a comprehension failure.
    confirmed_reader_failures = reader_failures if versions_match and (required_reader_kind == "HUMAN" or not reader_pending) else []
    reader_gate = "FAIL" if confirmed_reader_failures else ("UNKNOWN" if reader_pending else "PASS")
    pending.extend(reader_pending)
    failures.extend(confirmed_reader_failures)
    reader_result = {"gate": reader_gate, "required_kind": required_reader_kind, "kind": meta.get("reader_kind"),
                     "agent": meta.get("reader_agent"), "run_id": meta.get("reader_run_id"), "date": meta.get("reader_date"),
                     "evidence": meta.get("reader_evidence"), "independent": meta.get("reader_independent"),
                     "isolated": meta.get("reader_isolated"), "manuscript_sha256": reader_hash,
                     "critical_questions": crit, "pending": reader_pending, "known_failures": confirmed_reader_failures}

    # Q-V1.0 statement validity: shares the sentence inventory; no weight; zero confirmed defects.
    QV = RULES["statement_validity"]
    qcodes = {x["id"] for x in QV["types"]}
    flag = QV["evidence_flag"]
    q_fail, q_pending, q_failures = {}, [], []
    q_cells = q_done = 0

    def qsplit(v):
        return [c.strip().upper() for c in (v or "").split(";") if c.strip()]

    for sid, r in sentences.items():
        failed = []
        for t in QV["tests"]:
            v = (r.get(t["field"]) or "").strip().upper()
            if diagnostic_edition is not None and t["id"] == "Q-T2" and v in ("", "NE", "N/A"):
                continue
            q_cells += 1
            if v in ("", "NE"):
                q_pending.append(f"{sid}/{t['id']} not reviewed")
                continue
            if v == "N/A":
                if not t["na_allowed"]:
                    errors.append(f"{sid}/{t['id']} cannot be N/A")
                elif not r.get("Q_na_reason"):
                    errors.append(f"{sid}/{t['id']} N/A without a reason")
                else:
                    q_done += 1
                continue
            if v not in ("PASS", "FAIL"):
                errors.append(f"{sid}/{t['id']} must be PASS, FAIL, N/A or NE")
                continue
            q_done += 1
            if v == "FAIL":
                failed.append(t["id"])
        codes = qsplit(r.get("Q_codes"))
        bad = [c for c in codes if c not in qcodes and c != flag]
        if bad:
            errors.append(f"{sid} invalid Q_codes: {','.join(bad)}")
        if failed:
            q_fail[sid] = {"tests": failed, "codes": codes}
            if not any(c in qcodes for c in codes):
                q_pending.append(sid + " failed a Q test but has no Q01-Q08 type")
        elif any(c in qcodes for c in codes):
            errors.append(sid + " has a Q type but no failed Q test")
    q_issues = {uid: r for uid, r in issues.items() if r.get("dimension", "").strip().upper() == "Q"}
    for uid, r in q_issues.items():
        if not any(c in qcodes for c in qsplit(r.get("code"))):
            errors.append(uid + " Q issue lacks a Q01-Q08 code")
    q_open = [uid for uid, r in q_issues.items()
              if not (r.get("status") == "CLOSED" and all(r.get(k) for k in ("verification", "reviewer", "date")))]
    for sid in q_fail:
        if not any(r.get("unit_id") == sid for r in q_issues.values()):
            q_pending.append(sid + " failed a Q test but has no Q issue record")

    def qhit(cat, cs):
        return (any(c in cs for c in cat.get("codes", []))
                or any(c in cs and flag not in cs for c in cat.get("codes_without_evidence_flag", []))
                or any(c in cs and flag in cs for c in cat.get("codes_with_evidence_flag", [])))

    q_counts = {cat["name"]: sum(1 for x in q_fail.values() if qhit(cat, set(x["codes"]))) for cat in QV["categories"]}
    if q_fail:
        q_failures.append("confirmed invalid statements: " + ",".join(sorted(q_fail)))
    if q_open:
        q_failures.append("open Q issues: " + ",".join(q_open))
    if not sentences:
        q_pending.append("no sentence inventory")
    if meta.get("inventory_verified") != "PASS" or meta.get("full_scope_verified") != "PASS":
        q_pending.append("inventory or review scope not checked by a person")

    status = "FAIL" if failures else ("UNKNOWN" if pending or errors else "PASS")
    full_inventory = (meta.get("inventory_verified") == "PASS" and meta.get("full_scope_verified") == "PASS"
                      and all(meta.get("inventory_counts", {}).get(k) == len(rows) for k, rows in
                              [("chapters", chapters), ("paragraphs", paragraphs), ("sentences", sentences), ("links", links), ("claims", claims)]))
    full_total = total if full_inventory and not errors else None
    q_gate = "FAIL" if q_failures else ("UNKNOWN" if q_pending or errors else "PASS")
    q_result = {"version": RULES["statement_validity_version"], "gate": q_gate, "tests_total": q_cells, "tests_answered": q_done,
                "coverage": (D(q_done) / q_cells if q_cells else None), "failed_sentences": q_fail, "counts": q_counts,
                "open_Q_issues": q_open, "pending": q_pending, "known_failures": q_failures}
    narrative = score_narrative(folder, meta, RULES, sentences, issues, branches, cp, evidence)
    acceptance_gates = {"L": status, "Q": q_gate}
    if narrative is not None:
        acceptance_gates["W"] = narrative["gate"]
    text_acceptance = gate_status([acceptance_gates[key] for key in RULES["historical_text_gate"] if key in acceptance_gates])
    final_reader_gate = reader_gate if required_reader_kind == "AGENT" else "UNKNOWN"
    final_review = score_final_review(meta, full_inventory and not errors, final_reader_gate)
    result = {"framework": RULES["framework"], "rule_version": RULES["version"], "language_version": language_version,
            "statement_validity_version": RULES["statement_validity_version"], "review_id": meta.get("review_id"),
            "academic": academic, "G_status": meta.get("gates", {}), "review_depth": meta.get("review_depth"),
            "language": {"dimension_results": lang, "total": full_total, "recorded_total": total,
                         "inventory_and_scope_confirmed": full_inventory, "chapter_results": cstats, "reader_total": rt,
                         "reader_scores": read_scores, "reader_test": reader_result, "open_P0_P1": openhi, "gate": status},
            "statement_validity": q_result, "text_acceptance": text_acceptance, "structural_errors": errors,
            "academic_pending": academic_pending, "pending": pending, "known_failures": failures,
            "notice": ("Arithmetic and structural checks only. Reviewers verify sources, meaning, inventories, evidence and reader "
                       "run provenance. Reader scores are worksheet entries, with the official status in language.reader_test.gate. "
                       "If structural_errors is not empty, "
                       "every score is for debugging only.")}
    if final_review is not None:
        result["final_review"] = final_review
    if narrative is not None:
        result["narrative"] = narrative
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("review_dir")
    ap.add_argument("--historical", action="store_true", required=True,
                    help="replay a previously recorded weighted review under its recorded edition")
    ap.add_argument("--output")
    ap.add_argument("--unit-diagnostics", action="store_true", help="include optional sentence and claim checks")
    args = ap.parse_args()
    metadata = read_metadata(Path(args.review_dir))
    if not metadata.get("method_edition") and not any(
        metadata.get(key) for key in ("language_rubric_version", "statement_validity_rubric_version")
    ):
        ap.error("Historical replay requires a recorded method edition or original early-version rubric markers.")
    result = score_review(args.review_dir, unit_diagnostics=args.unit_diagnostics)
    out = json.dumps(result, ensure_ascii=False, indent=2, default=serial)
    if args.output:
        Path(args.output).write_text(out + "\n", encoding="utf-8")
    print(out)
    return 2 if result["structural_errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
