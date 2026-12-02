"""Structural checks for W-V1.0. The specialist reviewers supply the judgements."""
import csv
import hashlib
import io
import re


def recorded(value):
    return isinstance(value, str) and value.strip().upper() not in ("", "NE", "UNKNOWN", "N/A")


def tokens(value):
    return [token.strip() for token in (value or "").split(";") if token.strip()]


def gate_status(statuses):
    return "FAIL" if "FAIL" in statuses else ("PASS" if all(s == "PASS" for s in statuses) else "UNKNOWN")


def rows(data):
    return [{key: (value or "").strip() for key, value in row.items() if key is not None}
            for row in csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""))
            if any(row.values())]


def score_narrative(folder, meta, rules, sentences, issues, branches, cp, evidence):
    config = rules["narrative_gate"]
    if ("narrative_rubric_version" not in meta and "narrative" not in meta
            and meta.get("method_edition") != config["introduced_in"]):
        return None

    pending, failures = [], []

    def read(name):
        try:
            data = (folder / name).read_bytes()
            return rows(data), hashlib.sha256(data).hexdigest()
        except (OSError, UnicodeError, csv.Error):
            pending.append(f"{name} is missing or unreadable")
            return [], ""

    narrative = meta.get("narrative")
    narrative = narrative if isinstance(narrative, dict) else {}
    version_ok = meta.get("narrative_rubric_version") == rules["narrative_version"]
    source_hash, reviewed_hash = meta.get("sha256"), narrative.get("manuscript_sha256")
    version_ok = (version_ok and isinstance(source_hash, str) and re.fullmatch("[0-9a-fA-F]{64}", source_hash)
                  and isinstance(reviewed_hash, str) and source_hash.lower() == reviewed_hash.lower())
    if not version_ok:
        pending.append("W version and valid manuscript SHA-256 must match the locked review")
    if meta.get("full_scope_verified") != "PASS" or meta.get("inventory_verified") != "PASS":
        pending.append("W requires verified whole-manuscript scope and sentence inventory")

    ledger, ledger_hash = read("claims_boundaries_ledger.csv")
    frozen_hash = narrative.get("ledger_sha256")
    ledger_ok = (bool(ledger_hash) and isinstance(frozen_hash, str) and ledger_hash == frozen_hash.lower()
                 and recorded(narrative.get("ledger_version")))
    if not ledger_ok:
        pending.append("Claims & Boundaries Ledger is missing a matching frozen version and SHA-256")
    if type(narrative.get("ledger_count")) is not int or narrative["ledger_count"] != len(ledger) or not ledger:
        pending.append("Claims & Boundaries Ledger needs a positive verified row count")

    mode = narrative.get("mode")
    ledger_source_hash = narrative.get("ledger_manuscript_sha256")
    ledger_source_valid = isinstance(ledger_source_hash, str) and re.fullmatch("[0-9a-fA-F]{64}", ledger_source_hash)
    ledger_source_matches = (mode == "REVISION" or (ledger_source_valid and isinstance(source_hash, str)
                                                  and ledger_source_hash.lower() == source_hash.lower()))
    if not ledger_source_valid:
        pending.append("record the locked source manuscript of the Claims & Boundaries Ledger")
    elif not ledger_source_matches:
        pending.append("review-only ledger and Council records must concern the same manuscript")
    roles = ["auditor", "council"]
    if mode == "REVISION":
        roles.append("writer")
        if not recorded(narrative.get("ledger_approval")):
            pending.append("authorized revision needs recorded approval of the frozen ledger")
    elif mode != "REVIEW_ONLY":
        pending.append("narrative mode must be REVIEW_ONLY or REVISION")
    run_ids = [narrative.get(f"{role}_run") for role in roles]
    if (not all(recorded(run) for run in run_ids)
            or len({run.strip() for run in run_ids}) != len(roles)
            or not all(recorded(narrative.get(f"{role}_evidence")) for role in roles)
            or narrative.get("council_independent") != "PASS"):
        pending.append("W needs verifiably separate role runs and an independent Council review")

    known_ids, expected = set(), set()
    sentence_ids_in_inventory = set(sentences)
    for claim in ledger:
        claim_id = claim.get("ledger_id", "")
        if not recorded(claim_id) or claim_id in known_ids:
            pending.append("Claims & Boundaries Ledger needs unique, nonempty ledger IDs")
            continue
        known_ids.add(claim_id)
        importance = claim.get("importance")
        if importance == "OPTIONAL":
            continue
        if importance != "REQUIRED":
            pending.append(f"{claim_id}: importance must be REQUIRED or OPTIONAL")
            continue
        locations = tokens(claim.get("required_locations"))
        if not locations or len(locations) != len(set(locations)):
            pending.append(f"{claim_id}: supply unique required manuscript functions or locations")
        expected.update((claim_id, location) for location in locations)
        fields = ("branch_ids", "cp_ids", "role", "necessity", "source_ids", "source_location", "evidence_version",
                  "evidence_type",
                  "review_depth", "exact_result", "conditions", "upper_bound", "minimum_informative_claim",
                  "economic_mechanism", "mechanism_status", "decision_implication", "local_qualifier", "limitation_home")
        if (not all(recorded(claim.get(k)) for k in fields)
                or claim.get("verification") not in ("VERIFIED", "CONDITIONAL", "REFUTED")
                or claim.get("evidence_type") not in ("T", "D", "A", "I", "U")
                or claim.get("review_depth") not in ("R0", "R1", "R2", "R3")):
            pending.append(f"{claim_id}: required claim evidence, bound or preservation fields are incomplete")
        for field, registry in (("branch_ids", branches), ("cp_ids", cp), ("source_ids", evidence)):
            if set(tokens(claim.get(field))) - registry.keys():
                pending.append(f"{claim_id}: invalid {field} reference")
    if not expected:
        pending.append("W06 needs required claims with required locations")

    entries, _ = read("narrative_gates.csv")
    gates = {gate_id: [] for gate_id in config["required_gates"]}
    coverage, unit_ids = {}, set()
    locked_review = version_ok and ledger_ok and ledger_source_valid and ledger_source_matches
    for row in entries:
        gate_id, unit_id = row.get("gate_id"), row.get("unit_id")
        if gate_id not in gates or not recorded(unit_id) or (gate_id, unit_id) in unit_ids:
            pending.append("narrative rows need a valid gate and unique nonempty unit ID per gate")
            continue
        unit_ids.add((gate_id, unit_id))
        claim_ids = tokens(row.get("ledger_ids"))
        location = row.get("required_location", "")
        row_id = f"{gate_id}/{unit_id}"
        sentence_ids = tokens(row.get("actual_sentence_ids"))
        verdict = row.get("status")
        well_evidenced = (locked_review and verdict in ("PASS", "FAIL")
                          and all(recorded(row.get(k)) for k in ("basis", "reviewer", "date", "required_location"))
                          and set(claim_ids) <= known_ids and set(sentence_ids) <= sentence_ids_in_inventory)
        if gate_id == "W03":
            arc_fields = ("evidence_sentence_ids", "mechanism_sentence_ids", "implication_sentence_ids")
            arc = [set(tokens(row.get(key))) for key in arc_fields]
            well_evidenced = (well_evidenced and bool(claim_ids)
                              and all(part <= sentence_ids_in_inventory for part in arc)
                              and (verdict != "PASS" or all(arc)))
        if verdict == "PASS" and not sentence_ids:
            well_evidenced = False
        issue = issues.get(row.get("issue_id"), {})
        if verdict == "FAIL" and not issue:
            well_evidenced = False
        if gate_id == "W06":
            if len(claim_ids) != 1 or (claim_ids[0], location) not in expected:
                pending.append(f"{row_id}: cite one required ledger ID and the exact required location")
                continue
            key = (claim_ids[0], location)
            if key in coverage:
                pending.append(f"{row_id}: duplicate required claim/location verdict")
                continue
            directions = (row.get("upper_bound_status"), row.get("minimum_claim_status"))
            if any(status not in config["statuses"] for status in directions) or verdict != gate_status(directions):
                well_evidenced = False
            if verdict == "FAIL":
                direction = "BOTH" if directions == ("FAIL", "FAIL") else ("OVER" if directions[0] == "FAIL" else "UNDER")
                well_evidenced = (well_evidenced and issue.get("direction") in (direction, "BOTH")
                                  and issue.get("ledger_id") == key[0] and issue.get("expected_location") == key[1])
            coverage[key] = {"status": verdict if well_evidenced else "UNKNOWN",
                             "upper_bound": directions[0] if well_evidenced else "UNKNOWN",
                             "minimum_claim": directions[1] if well_evidenced else "UNKNOWN"}
        if not well_evidenced:
            pending.append(f"{row_id}: missing or inconsistent verdict, evidence or provenance")
            verdict = "UNKNOWN"
        if verdict == "FAIL":
            failures.append(f"{row_id}: confirmed defect ({row['issue_id']})")
        gates[gate_id].append(verdict)

    for claim_id, location in sorted(expected - coverage.keys()):
        pending.append(f"W06: missing verdict for {claim_id} at {location}")
    for gate_id, verdicts in gates.items():
        if not verdicts:
            pending.append(f"{gate_id}: no recorded checks")
    if expected - coverage.keys():
        gates["W06"].append("UNKNOWN")
    for issue_id, issue in issues.items():
        implicated = set(tokens(issue.get("related_gates"))) | {issue.get("dimension")}
        if implicated.intersection(gates) or issue.get("dimension") == "W":
            closed = issue.get("status") == "CLOSED" and all(issue.get(k) for k in ("verification", "reviewer", "date"))
            if issue.get("severity") in ("P0", "P1") and not closed and locked_review:
                failures.append(f"{issue_id}: unresolved serious W defect")

    statuses = {gate_id: gate_status(verdicts) if verdicts else "UNKNOWN" for gate_id, verdicts in gates.items()}
    completed = sum(result["status"] != "UNKNOWN" for result in coverage.values())
    return {"version": rules["narrative_version"], "gate": "FAIL" if failures else ("UNKNOWN" if pending else "PASS"),
            "gates": statuses, "required_locations": len(expected), "assessed_locations": completed,
            "claim_coverage": [{"ledger_id": key[0], "required_location": key[1], **coverage[key]}
                               for key in sorted(coverage)], "pending": pending, "known_failures": failures}
