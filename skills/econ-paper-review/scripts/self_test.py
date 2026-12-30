#!/usr/bin/env python3
"""Synthetic regression tests for score_review.py. No real manuscript, review or reader result is asserted.
Usage: python scripts/self_test.py"""
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from score_review import ROOT, RULES, score_review  # noqa: E402
import shared_skill  # noqa: E402


def write_rows(p, rows):
    with p.open(encoding="utf-8-sig", newline="") as f:
        fields = next(csv.reader(f))
    with p.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def read_rows(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def update_metadata(p, **updates):
    path = p / "review.json"
    m = json.loads(path.read_text(encoding="utf-8"))
    m.update(updates)
    path.write_text(json.dumps(m), encoding="utf-8")


def setup(p, chinese_values=False):
    shutil.copytree(ROOT / "templates", p, dirs_exist_ok=True)
    metadata_path = p / "review.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    for key in ("method_edition", "final_review", "narrative_rubric_version", "narrative"):
        metadata.pop(key, None)
    metadata.update(language_rubric_version="L-V1.1", statement_validity_rubric_version="Q-V1.0")
    metadata_path.write_text(json.dumps(metadata), encoding="utf-8")
    update_metadata(p, review_id="SYNTHETIC", work_id="TEST", version="synthetic", sha256="ab" * 32, reviewer="synthetic fixture",
                    date="2026-12-02", review_scope="synthetic test only", core_proposition="Synthetic test, not a real review.",
                    inventory_verified="PASS", full_scope_verified="PASS", cp_trace_verified="PASS", fidelity_verified="PASS",
                    cross_document_verified="PASS", reader_kind="AGENT", reader_independent="PASS", reader_isolated="PASS",
                    reader_agent="synthetic Agent", reader_run_id="synthetic run", reader_manuscript_sha256="AB" * 32,
                    reader_date="2026-12-02", reader_evidence="synthetic fixture; no actual reader",
                    inventory_counts={"chapters": 2, "paragraphs": 2, "sentences": 3, "links": 2, "claims": 2})
    ok, valid = ("充分", "成立") if chinese_values else ("sufficient", "valid")
    write_rows(p / "cp_checks.csv", [dict(id=f"CP{i:02}", status=ok, evidence="synthetic") for i in range(1, 7)])
    write_rows(p / "cp_map.csv", [dict(branch_id="B01", proposition="synthetic proposition", evidence_type="D", status="synthetic",
                                       boundary="synthetic", cp_id="CP01")])
    write_rows(p / "chapters.csv", [dict(chapter_id=f"C{i}", source="DOC", name=f"section {i}", task="synthetic", branch_ids="B01",
                                         main="YES", task_status="PASS", location="synthetic") for i in (1, 2)])
    write_rows(p / "paragraphs.csv", [dict(paragraph_id=f"P{i}", chapter_id=f"C{i}", location="synthetic", purpose="synthetic",
                                           branch_ids="B01", explanation="synthetic", L05=4) for i in (1, 2)])
    write_rows(p / "sentences.csv", [dict(sentence_id=f"S{i}", paragraph_id="P1" if i < 3 else "P2", chapter_id="C1" if i < 3 else "C2",
                                          source="DOC", order=i, location="synthetic", original_text="Synthetic sentence.",
                                          plain_meaning="synthetic", function="DIRECT", branch_ids="B01", trace_path="synthetic",
                                          L01=4, L02=4, L04=4, L07=4, Q_T1="PASS", Q_T2="PASS", Q_T3="PASS", Q_T4="PASS", Q_T5="PASS",
                                          Q_T6="PASS", has_claims="YES" if i != 2 else "NO") for i in (1, 2, 3)])
    write_rows(p / "links.csv", [dict(edge_id="E1", from_id="S1", to_id="S2", chapter_id="C1", kind="sentence", relation="R02",
                                      logic="synthetic", validity=valid, L03=4),
                                 dict(edge_id="E2", from_id="S2", to_id="S3", chapter_id="C2", kind="section", relation="R10",
                                      logic="synthetic", validity=valid, L03=4)])
    write_rows(p / "evidence.csv", [dict(evidence_id="EV1", type="synthetic", source="synthetic", location="synthetic",
                                         summary="synthetic", verification="synthetic")])
    write_rows(p / "claims.csv", [dict(claim_id=f"CL{i}", sentence_id=f"S{i}", chapter_id="C1" if i == 1 else "C2", branch_ids="B01",
                                       claim="synthetic", evidence_type="D", evidence_ids="EV1", verification_scope="synthetic",
                                       status="synthetic", boundary="synthetic", L06=4) for i in (1, 3)])
    write_rows(p / "reader_test.csv", [dict(question_id=f"Q{i}", question="synthetic question", expected_answer="synthetic answer",
                                            source_location="synthetic", critical="YES" if i in (1, 3, 5) else "NO",
                                            actual_answer="synthetic answer", score=2, reason="synthetic") for i in range(1, 7)])
    rows, ns, vs = [], [79, 87, 90, 82, 88], [94, 89, 90, 88, 87]
    av = {"A01": 91, "A03": 90, "A04": 87, "A05": 89}
    for group, g in RULES["groups"].items():
        if group == "L":
            continue
        for j, x in enumerate(g["items"]):
            value = ns[j] if group == "N" else vs[j] if group == "V" else av.get(x["id"], "NE") if group == "A" else "NE"
            rows.append(dict(id=x["id"], score=value, evidence="synthetic", reason="synthetic"))
    write_rows(p / "academic_scores.csv", rows)


def main():
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "fixture"
        setup(p)
        r = score_review(p)
        assert r["language"]["gate"] == "PASS", r
        assert r["language"]["total"] == D(100)
        assert r["language_version"] == "L-V1.1" and r["language"]["reader_total"] == D(12)
        reader = r["language"]["reader_test"]
        assert reader["gate"] == "PASS" and reader["kind"] == reader["required_kind"] == "AGENT", reader
        assert reader["agent"] == "synthetic Agent" and reader["run_id"] == "synthetic run" and reader["date"] == "2026-12-02", reader
        assert reader["independent"] == reader["isolated"] == "PASS" and reader["manuscript_sha256"] == "AB" * 32, reader
        assert reader["evidence"] and reader["critical_questions"] == ["Q1", "Q3", "Q5"], reader
        assert r["academic"]["N"]["total"] == D("84.55") and r["academic"]["V"]["total"] == D("90.1")
        assert r["academic"]["A"]["total"] == D("88.62") and r["academic"]["A"]["rank"] == 3
        assert r["statement_validity"]["gate"] == "PASS" and r["text_acceptance"] == "PASS", r["statement_validity"]
        print("PASS: synthetic all-complete; N/V/A weights and the A02/A06 dependencies; L = 100; Q gate PASS.")
        command = [sys.executable, str(Path(__file__).with_name("score_review.py")), str(p)]
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        bare = subprocess.run(command, capture_output=True, encoding="utf-8", env=env, check=False)
        assert bare.returncode == 2 and "--historical" in bare.stderr, bare
        replay = subprocess.run(command + ["--historical"], capture_output=True, encoding="utf-8", env=env, check=False)
        assert replay.returncode == 0 and json.loads(replay.stdout)["academic"]["A"]["rank"] == 3, replay
        update_metadata(p, method_edition="", language_rubric_version="", statement_validity_rubric_version="")
        unknown = subprocess.run(command + ["--historical"], capture_output=True, encoding="utf-8", env=env, check=False)
        assert unknown.returncode == 2 and "recorded method edition" in unknown.stderr, unknown
        print("PASS: the CLI requires an explicit historical replay and a recorded method edition or early rubric marker.")
        setup(p, chinese_values=True)
        r = score_review(p)
        assert r["language"]["gate"] == "PASS" and not r["structural_errors"] and not r["academic_pending"], r
        print("PASS: the Chinese values of the original framework are accepted.")
        setup(p)
        write_rows(p / "issues.csv", [dict(issue_id="I1", severity="P0", status="OPEN")])
        r = score_review(p)
        assert r["language"]["gate"] == "FAIL" and r["language"]["total"] == D(100)
        print("PASS: an open P0 overrides a perfect score.")
        for field, value in (("reader_kind", "AI"), ("reader_kind", "HUMAN"), ("reader_independent", "FAIL"),
                             ("reader_isolated", "UNKNOWN"), ("reader_isolated", "FAIL"), ("reader_agent", "  "),
                             ("reader_run_id", "UNKNOWN"), ("reader_date", ""), ("reader_evidence", "NE"),
                             ("reader_evidence", False), ("reader_manuscript_sha256", ""),
                             ("reader_manuscript_sha256", "cd" * 32), ("reader_manuscript_sha256", "invalid")):
            setup(p)
            update_metadata(p, **{field: value})
            r = score_review(p)
            reader = r["language"]["reader_test"]
            assert r["language"]["gate"] == r["text_acceptance"] == reader["gate"] == "UNKNOWN", (field, value, reader)
            assert any(field in reason for reason in reader["pending"]), (field, value, reader)
        print("PASS: informal and unverified runs, including runs bound to an older manuscript hash, remain UNKNOWN.")
        setup(p)
        update_metadata(p, sha256="invalid", reader_manuscript_sha256="invalid")
        r = score_review(p)
        assert r["structural_errors"] and r["language"]["reader_test"]["gate"] == "UNKNOWN"
        print("PASS: a matching malformed hash cannot qualify a reader record.")
        setup(p)
        rows = read_rows(p / "reader_test.csv")
        for field, value in (("question", "NE"), ("expected_answer", "UNKNOWN"), ("source_location", "N/A"),
                             ("actual_answer", "ne"), ("reason", "unknown")):
            row = rows[0].copy()
            row[field] = value
            write_rows(p / "reader_test.csv", [row, *rows[1:]])
            r = score_review(p)
            reader = r["language"]["reader_test"]
            assert r["language"]["gate"] == reader["gate"] == "UNKNOWN" and f"Q1: missing {field}" in reader["pending"], reader
        print("PASS: worksheet placeholders leave the Agent test UNKNOWN even with full scores.")
        setup(p)
        rows = read_rows(p / "reader_test.csv")
        rows[1]["score"] = "1"
        write_rows(p / "reader_test.csv", rows)
        r = score_review(p)
        assert r["language"]["gate"] == r["language"]["reader_test"]["gate"] == "PASS" and r["language"]["reader_total"] == D(11)
        rows[1]["score"] = "0"
        write_rows(p / "reader_test.csv", rows)
        r = score_review(p)
        assert r["language"]["gate"] == r["language"]["reader_test"]["gate"] == r["text_acceptance"] == "FAIL"
        assert r["language"]["reader_test"]["known_failures"] == ["reader test below 11/12"]
        print("PASS: a complete Agent test at 11/12 passes; 10/12 fails.")
        setup(p)
        rows = read_rows(p / "reader_test.csv")
        rows[0]["score"] = "1"
        rows[0]["actual_answer"] = "Not clear from the text."
        write_rows(p / "reader_test.csv", rows)
        r = score_review(p)
        assert r["language"]["gate"] == r["language"]["reader_test"]["gate"] == "FAIL" and r["language"]["reader_total"] == D(11)
        assert r["language"]["reader_test"]["known_failures"] == ["Q1 critical question not fully understood"]
        rows[0]["actual_answer"] = ""
        write_rows(p / "reader_test.csv", rows)
        r = score_review(p)
        assert r["language"]["gate"] == r["language"]["reader_test"]["gate"] == "UNKNOWN" and not r["known_failures"]
        rows[0]["actual_answer"] = "synthetic answer"
        write_rows(p / "reader_test.csv", rows)
        update_metadata(p, reader_isolated="FAIL")
        r = score_review(p)
        assert r["language"]["gate"] == r["language"]["reader_test"]["gate"] == "UNKNOWN" and not r["known_failures"]
        print("PASS: a supported critical miss fails at 11/12; missing answers or isolation leave it UNKNOWN.")
        setup(p)
        update_metadata(p, language_rubric_version="L-V1.0", reader_kind="HUMAN", reader_isolated="UNKNOWN", reader_agent="",
                        reader_run_id="", reader_manuscript_sha256="")
        r = score_review(p)
        assert r["language_version"] == "L-V1.0" and r["language"]["gate"] == r["language"]["reader_test"]["gate"] == "PASS"
        assert not r["structural_errors"] and r["language"]["reader_test"]["required_kind"] == "HUMAN"
        update_metadata(p, reader_kind="AGENT")
        r = score_review(p)
        assert r["language_version"] == "L-V1.0" and r["language"]["gate"] == r["language"]["reader_test"]["gate"] == "UNKNOWN"
        print("PASS: a historical L-V1.0 review uses the human-reader rule and retains its version.")
        setup(p)
        update_metadata(p, language_rubric_version="L-UNKNOWN")
        r = score_review(p)
        assert r["language_version"] == "L-UNKNOWN" and r["language"]["reader_test"]["gate"] == "UNKNOWN" and r["structural_errors"]
        print("PASS: an unsupported language rule version cannot establish a reader outcome.")
        setup(p)
        update_metadata(p, inventory_verified="UNKNOWN")
        r = score_review(p)
        assert r["language"]["total"] is None and r["language"]["gate"] == "UNKNOWN" and r["statement_validity"]["gate"] == "UNKNOWN"
        print("PASS: an unverified inventory gives no full-text score.")
        setup(p)
        rows = read_rows(p / "sentences.csv")
        rows[0]["L01"] = "NE"
        write_rows(p / "sentences.csv", rows)
        r = score_review(p)
        assert r["language"]["total"] is None and r["language"]["dimension_results"]["L01"]["scored"] == 2 and r["language"]["gate"] == "UNKNOWN"
        print("PASS: NE is neither zero nor full credit.")
        setup(p)
        rows = read_rows(p / "links.csv")
        rows.append(rows[0].copy())
        write_rows(p / "links.csv", rows)
        r = score_review(p)
        assert r["structural_errors"] and r["language"]["total"] is None
        print("PASS: duplicate IDs block the full-text score.")
        setup(p)
        rows = read_rows(p / "sentences.csv")
        for row in rows:
            row["L04"] = "3"
            row["reason"] = "synthetic low score"
        write_rows(p / "sentences.csv", rows)
        r = score_review(p)
        assert r["language"]["dimension_results"]["L04"]["score"] == D(75) and r["language"]["gate"] == "FAIL"
        print("PASS: L04 below 90 fails although the aggregate is high.")
        setup(p)
        rows = read_rows(p / "sentences.csv")
        rows[0]["Q_T6"] = "FAIL"
        rows[0]["Q_codes"] = "Q08"
        write_rows(p / "sentences.csv", rows)
        write_rows(p / "issues.csv", [dict(issue_id="Q1", unit_id="S1", dimension="Q", code="Q08", severity="P2", status="OPEN")])
        r = score_review(p)
        q = r["statement_validity"]
        assert r["language"]["gate"] == "PASS" and r["language"]["total"] == D(100), r["language"]
        assert q["gate"] == "FAIL" and r["text_acceptance"] == "FAIL" and q["counts"]["redundant content with no necessary function"] == 1, q
        print("PASS: a confirmed Q defect blocks text acceptance although L = 100 and the issue is only P2.")
        setup(p)
        rows = read_rows(p / "sentences.csv")
        rows[1]["Q_T1"] = "FAIL"
        rows[1]["Q_codes"] = "Q07;EVI"
        write_rows(p / "sentences.csv", rows)
        write_rows(p / "issues.csv", [dict(issue_id="Q2", unit_id="S2", dimension="Q", code="Q07;EVI", severity="P0", status="OPEN")])
        r = score_review(p)
        c = r["statement_validity"]["counts"]
        assert c["distorted or fabricated empirical evidence"] == 1 and c["confirmed incorrect academic statements"] == 0, c
        assert r["language"]["gate"] == "FAIL"
        print("PASS: Q07 with EVI counts as distorted evidence, not as a plain error.")
        setup(p)
        rows = read_rows(p / "sentences.csv")
        rows[0]["Q_T2"] = "N/A"
        rows[0]["Q_na_reason"] = "synthetic"
        write_rows(p / "sentences.csv", rows)
        r = score_review(p)
        assert r["structural_errors"] and r["statement_validity"]["gate"] == "UNKNOWN" and r["text_acceptance"] != "PASS"
        print("PASS: Q-T2, Q-T3 and Q-T6 can never be N/A.")
        setup(p)
        rows = read_rows(p / "sentences.csv")
        rows[0]["Q_T4"] = "N/A"
        write_rows(p / "sentences.csv", rows)
        r = score_review(p)
        assert r["structural_errors"] and r["statement_validity"]["gate"] == "UNKNOWN"
        rows[0]["Q_na_reason"] = "definition, not inferred"
        write_rows(p / "sentences.csv", rows)
        r = score_review(p)
        assert not r["structural_errors"] and r["statement_validity"]["gate"] == "PASS"
        print("PASS: N/A on Q-T1, Q-T4 or Q-T5 needs a reason.")
        setup(p)
        rows = read_rows(p / "sentences.csv")
        rows[2]["Q_T3"] = "NE"
        write_rows(p / "sentences.csv", rows)
        r = score_review(p)
        assert r["statement_validity"]["gate"] == "UNKNOWN" and r["text_acceptance"] == "UNKNOWN"
        print("PASS: an unreviewed Q test is UNKNOWN, never PASS.")
        setup(p)
        rows = read_rows(p / "sentences.csv")
        rows[0]["Q_T5"] = "FAIL"
        write_rows(p / "sentences.csv", rows)
        r = score_review(p)
        q = r["statement_validity"]
        assert q["gate"] == "FAIL" and any("no Q01-Q08 type" in x for x in q["pending"]) and any("no Q issue record" in x for x in q["pending"])
        print("PASS: a failed Q test without a type or an issue record is still FAIL and is listed as incomplete.")

        setup(p)
        r = score_review(p)
        assert "final_review" not in r and "narrative" not in r and r["text_acceptance"] == "PASS"
        update_metadata(p, method_edition="1.3")
        r = score_review(p)
        assert r["final_review"]["gate"] == "UNKNOWN" and r["narrative"]["gate"] == "UNKNOWN"
        assert r["text_acceptance"] == "UNKNOWN"
        print("PASS: edition 1.3 requires W and FR; earlier reviews retain the original gate result and shape.")

        final = {
            "version": "FR-V1.0", "manuscript_sha256": "ab" * 32,
            "checks": {key: {"status": "PASS", "evidence": "synthetic section locator", "finding": "synthetic review"}
                       for key in RULES["final_review"]["checks"]},
        }
        update_metadata(p, final_review=final)
        assert score_review(p)["final_review"]["gate"] == "PASS"
        update_metadata(p, reader_isolated="UNKNOWN")
        assert score_review(p)["final_review"]["checks"]["comprehension"] == "UNKNOWN"
        final["checks"]["expression"].update(status="FAIL", action="Restore the missing premise.")
        update_metadata(p, final_review=final, reader_isolated="PASS")
        assert score_review(p)["final_review"]["gate"] == "FAIL"
        final["manuscript_sha256"] = "cd" * 32
        update_metadata(p, final_review=final)
        assert set(score_review(p)["final_review"]["checks"].values()) == {"UNKNOWN"}
        print("PASS: FR uses the isolated reader and rejects stale or unsupported judgements.")

        setup(p)
        ledger = p / "claims_boundaries_ledger.csv"
        write_rows(ledger, [dict(ledger_id="WCL1", branch_ids="B01", cp_ids="CP01", role="FACT", importance="REQUIRED",
                                 necessity="Carries the main contrast", source_ids="EV1", source_location="Table 1",
                                 evidence_version="synthetic-v1", evidence_type="D", verification="VERIFIED", review_depth="R1",
                                 exact_result="Primary hypothesis failed; exploratory association 5 to 2 units",
                                 conditions="Synthetic sample", upper_bound="Descriptive only",
                                 minimum_informative_claim="5 to 2 in the exploratory series; null main result",
                                 economic_mechanism="Common exposure could move both outcomes", mechanism_status="Conditional",
                                 decision_implication="Monitor both series", local_qualifier="The measure is exploratory",
                                 limitation_home="Results and Discussion limitations", required_locations="abstract;discussion")])
        gates_file = p / "narrative_gates.csv"
        gate_rows = [dict(gate_id=f"W{i:02}", unit_id=f"UNIT{i}", ledger_ids="WCL1", required_location="discussion",
                          actual_sentence_ids="S1", status="PASS", basis="Synthetic verified text at S1",
                          reviewer="Synthetic Council", date="2026-12-02") for i in range(1, 6)]
        gate_rows[2].update(evidence_sentence_ids="S1", mechanism_sentence_ids="S2", implication_sentence_ids="S3")
        gate_rows.extend(dict(gate_id="W06", unit_id=f"WCL1-{location}", ledger_ids="WCL1", required_location=location,
                              actual_sentence_ids="S3", status="PASS", upper_bound_status="PASS", minimum_claim_status="PASS",
                              basis="Numbers, negative result and exploratory status preserved at S3 after moving paragraph",
                              reviewer="Synthetic Council", date="2026-12-02") for location in ("abstract", "discussion"))
        write_rows(gates_file, gate_rows)
        narrative = dict(mode="REVIEW_ONLY", manuscript_sha256="ab" * 32, ledger_manuscript_sha256="ab" * 32,
                         ledger_version="1", ledger_count=1,
                         ledger_sha256=hashlib.sha256(ledger.read_bytes()).hexdigest(), auditor_run="AUD-1",
                         auditor_evidence="parts/auditor.md", council_run="CNC-1", council_evidence="parts/council.md",
                         council_independent="PASS")
        update_metadata(p, method_edition="1.3", narrative_rubric_version="W-V1.0", narrative=narrative)
        r = score_review(p)
        assert r["narrative"]["gate"] == r["text_acceptance"] == "PASS"
        assert r["narrative"]["assessed_locations"] == r["narrative"]["required_locations"] == 2
        print("PASS: supported moves, deliberate short sentences and retained negative results qualify with adequate evidence.")

        write_rows(p / "issues.csv", [dict(issue_id="I-L", dimension="L03", severity="P1", status="OPEN")])
        r = score_review(p)
        assert r["narrative"]["gate"] == "PASS" and r["language"]["gate"] == r["text_acceptance"] == "FAIL"
        write_rows(p / "issues.csv", [dict(issue_id="I-Q", dimension="Q", code="Q08", severity="P2", status="OPEN")])
        r = score_review(p)
        assert r["narrative"]["gate"] == "PASS" and r["statement_validity"]["gate"] == r["text_acceptance"] == "FAIL"
        write_rows(p / "issues.csv", [])
        print("PASS: L and Q each block joint text acceptance independently of passing W.")

        for invalid_rows in (gate_rows[1:], gate_rows[:-1], [dict(gate_rows[0], basis="")]+gate_rows[1:],
                             gate_rows[:2]+[dict(gate_rows[2], mechanism_sentence_ids="")]+gate_rows[3:],
                             gate_rows[:-1]+[dict(gate_rows[-1], actual_sentence_ids="")]):
            write_rows(gates_file, invalid_rows)
            assert score_review(p)["narrative"]["gate"] == "UNKNOWN"
        write_rows(gates_file, gate_rows)
        contents = ledger.read_bytes()
        ledger.unlink()
        assert score_review(p)["narrative"]["gate"] == "UNKNOWN"
        ledger.write_bytes(contents+b"\n")
        assert score_review(p)["narrative"]["gate"] == "UNKNOWN"
        ledger.write_bytes(contents)
        update_metadata(p, narrative=dict(narrative, council_independent="UNKNOWN"))
        assert score_review(p)["narrative"]["gate"] == "UNKNOWN"
        update_metadata(p, narrative=dict(narrative, ledger_manuscript_sha256="cd" * 32))
        assert score_review(p)["narrative"]["gate"] == "UNKNOWN"
        print("PASS: missing structure, required locations, verified ledger, provenance or evidence remain UNKNOWN.")

        update_metadata(p, narrative=dict(narrative, mode="REVISION", writer_run="WR-1", writer_evidence="parts/writer.md"))
        assert score_review(p)["narrative"]["gate"] == "UNKNOWN"
        revision = dict(narrative, mode="REVISION", ledger_manuscript_sha256="cd" * 32,
                        writer_run="WR-1", writer_evidence="parts/writer.md", ledger_approval="APP-1")
        update_metadata(p, narrative=revision)
        assert score_review(p)["narrative"]["gate"] == "PASS"
        update_metadata(p, narrative=dict(revision, writer_run="AUD-1"))
        assert score_review(p)["narrative"]["gate"] == "UNKNOWN"
        update_metadata(p, narrative=narrative)
        print("PASS: authorized revision needs approved ledger and independent Writer; review-only does not.")

        for direction, field, problem in (("UNDER", "minimum_claim_status", "Core comparison 5 to 2 omitted"),
                                          ("OVER", "upper_bound_status", "Exploratory qualifier missing, result becomes causal")):
            write_rows(p / "issues.csv", [dict(issue_id="I-W", dimension="W06", severity="P0", status="OPEN", direction=direction,
                                              ledger_id="WCL1", expected_location="discussion", problem=problem)])
            defect = dict(gate_rows[-1], status="FAIL", basis=problem, issue_id="I-W")
            defect[field] = "FAIL"
            if direction == "UNDER":
                defect["actual_sentence_ids"] = ""
            write_rows(gates_file, gate_rows[:-1]+[defect])
            r = score_review(p)
            assert r["language"]["gate"] == r["statement_validity"]["gate"] == "PASS"
            assert r["narrative"]["gate"] == r["text_acceptance"] == "FAIL"
        print("PASS: deleted core evidence and a removed exploratory qualifier each fail W and joint text acceptance.")

        setup(p)
        historical = score_review(p)
        previous_scores = [dict(id=item["id"], score=20 if item["id"] == "L01" else 70,
                                evidence="Section 3", reason="Synthetic finding")
                           for item in RULES["groups"]["L"]["items"]]
        write_rows(p / "language_scores.csv", previous_scores)
        update_metadata(p, method_edition="1.4", language_method="sampled", language_scope="Selected evidence passages",
                        gates={f"G{i}": "PASS" for i in range(1, 6)},
                        gate_evidence={f"G{i}": "Synthetic source record" for i in range(1, 6)})
        for name in ("sentences.csv", "reader_test.csv", "narrative_gates.csv"):
            (p / name).unlink()
        current = score_review(p)
        assert not current["structural_errors"] and not current["pending"], current
        assert current["academic"] == historical["academic"]
        assert current["method_edition"] == "1.4" and current["language"]["scores"]["L01"] == D(20)
        assert current["language"]["total"] == D("62.5") and current["scientific_status"] == "PASS"
        assert "text_acceptance" not in current and "gate" not in current["language"]
        assert "optional_unit_diagnostics" not in current
        diagnosed = score_review(p, unit_diagnostics=True)
        assert diagnosed["scientific_status"] == "PASS" and diagnosed["optional_unit_diagnostics"]
        update_metadata(p, gates={"G3": "FAIL"}, gate_evidence={"G3": "Table 4 contradicts the claim"})
        assert score_review(p)["scientific_status"] == "FAIL"
        update_metadata(p, gates={"G3": "PASS"}, gate_evidence={})
        assert score_review(p)["G_status"]["G3"] == "UNKNOWN"
        print("PASS: pinned edition 1.4 reproduces all seven diagnostic scores and its original weighted total.")

        setup(p)
        update_metadata(p, method_edition="1.5", language_method="sampled", language_scope="Selected evidence passages")
        current_scores = [dict(row, score=87) if row["id"] == "L03" else row
                          for row in previous_scores if row["id"] != "L01"]
        write_rows(p / "language_scores.csv", current_scores)
        current = score_review(p)
        assert set(current["language"]["scores"]) == {"L02", "L03", "L04", "L05", "L06", "L07"}
        assert current["language"]["total"] == D(75) and current["language"]["assessed_weight"] == D(100)
        assert not current["structural_errors"] and "text_acceptance" not in current
        write_rows(p / "language_scores.csv", current_scores[:-1])
        missing = score_review(p)["language"]
        assert missing["total"] is None and missing["assessed_weight"] == D(75) * 100 / 85
        write_rows(p / "language_scores.csv", previous_scores)
        assert any("L01 is retired" in message for message in score_review(p)["structural_errors"])
        print("PASS: pinned edition 1.5 reproduces the six-dimension total.")

        rows = read_rows(p / "sentences.csv")
        for row in rows:
            row["L01"] = row["plain_meaning"] = row["Q_T2"] = ""
        write_rows(p / "sentences.csv", rows)
        write_rows(p / "language_scores.csv", current_scores)
        detail = score_review(p, unit_diagnostics=True)["optional_unit_diagnostics"]
        assert detail["language"]["total"] == D(100) and "L01" not in detail["language"]["dimension_results"]
        assert detail["statement_validity"]["tests_total"] == 5 * len(rows) and not detail["structural_errors"]
        print("PASS: edition 1.5 unit diagnostics accept legacy worksheets without L01 scores or compulsory Q-T2 entries.")

        update_metadata(p, method_edition=RULES["method_edition"])
        latest_scores = [dict(row, score=85) if row["id"] == "L03" else row
                         for row in current_scores if row["id"] != "L07"]
        write_rows(p / "language_scores.csv", latest_scores)
        latest = score_review(p)
        assert set(latest["language"]["scores"]) == {"L02", "L03", "L04", "L05", "L06"}
        assert latest["language"]["total"] == D(75) and latest["language"]["assessed_weight"] == D(100)
        assert not latest["structural_errors"]
        write_rows(p / "language_scores.csv", current_scores)
        assert any("L07 is retired" in message for message in score_review(p)["structural_errors"])
        write_rows(p / "language_scores.csv", latest_scores)
        for row in rows:
            row.update(branch_ids="unused-legacy-sentence-branch", trace_path="", function="UNLINKED")
        write_rows(p / "sentences.csv", rows)
        detail = score_review(p, unit_diagnostics=True)["optional_unit_diagnostics"]["language"]
        assert detail["dimension_results"]["L04"]["score"] is None and detail["total"] is None
        assert "L07" not in detail["dimension_results"]
        paragraphs = read_rows(p / "paragraphs.csv")
        for row, score in zip(paragraphs, (4, 2)):
            row.update(L04=score, reason="Synthetic paragraph argument finding")
        write_rows(p / "paragraphs.csv", paragraphs)
        detail = score_review(p, unit_diagnostics=True)["optional_unit_diagnostics"]
        contribution = detail["language"]["dimension_results"]["L04"]
        assert contribution["score"] == D(75) and contribution["scored"] == 2
        assert not detail["structural_errors"] and detail["language"]["total"] == D(7000) / 75
        print("PASS: edition 1.6 excludes L07 and calculates L04 only from paragraph scores.")

    r = score_review(ROOT / "templates")
    assert r["language"]["total"] is None and not r["structural_errors"]
    assert r["scientific_status"] == "UNKNOWN" and "text_acceptance" not in r
    print("PASS: blank current templates give no scores or scientific approval.")

    differences = shared_skill.check()
    assert not differences, "\n".join(differences)
    print("PASS: the copy of Research Kingdom and the agents match their sources.")


if __name__ == "__main__":
    main()
