#!/usr/bin/env python3
"""Synthetic regression tests for score_review.py. No real manuscript, review or reader result is asserted.
Usage: python scripts/self_test.py"""
import csv
import json
import shutil
import sys
import tempfile
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from score_review import ROOT, RULES, score_review  # noqa: E402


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


def setup(p, chinese_values=False):
    shutil.copytree(ROOT / "templates", p, dirs_exist_ok=True)
    m = json.loads((p / "review.json").read_text(encoding="utf-8"))
    m.update(review_id="SYNTHETIC", work_id="TEST", version="synthetic", sha256="0" * 64, reviewer="synthetic fixture",
             date="2026-12-02", review_scope="synthetic test only", core_proposition="Synthetic test, not a real review.",
             inventory_verified="PASS", full_scope_verified="PASS", cp_trace_verified="PASS", fidelity_verified="PASS",
             cross_document_verified="PASS", reader_kind="HUMAN", reader_independent="PASS", reader_date="synthetic",
             reader_evidence="synthetic fixture; no actual reader",
             inventory_counts={"chapters": 2, "paragraphs": 2, "sentences": 3, "links": 2, "claims": 2})
    (p / "review.json").write_text(json.dumps(m), encoding="utf-8")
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
        assert r["academic"]["N"]["total"] == D("84.55") and r["academic"]["V"]["total"] == D("90.1")
        assert r["academic"]["A"]["total"] == D("88.62") and r["academic"]["A"]["rank"] == 3
        assert r["statement_validity"]["gate"] == "PASS" and r["text_acceptance"] == "PASS", r["statement_validity"]
        print("PASS: synthetic all-complete; N/V/A weights and the A02/A06 dependencies; L = 100; Q gate PASS.")
        setup(p, chinese_values=True)
        r = score_review(p)
        assert r["language"]["gate"] == "PASS" and not r["structural_errors"] and not r["academic_pending"], r
        print("PASS: the Chinese values of the original framework are accepted.")
        setup(p)
        write_rows(p / "issues.csv", [dict(issue_id="I1", severity="P0", status="OPEN")])
        r = score_review(p)
        assert r["language"]["gate"] == "FAIL" and r["language"]["total"] == D(100)
        print("PASS: an open P0 overrides a perfect score.")
        setup(p)
        m = json.loads((p / "review.json").read_text(encoding="utf-8"))
        m["reader_kind"] = "AI"
        (p / "review.json").write_text(json.dumps(m), encoding="utf-8")
        r = score_review(p)
        assert r["language"]["gate"] == "UNKNOWN" and r["text_acceptance"] == "UNKNOWN"
        print("PASS: an AI-only reader check cannot pass the gate.")
        setup(p)
        m = json.loads((p / "review.json").read_text(encoding="utf-8"))
        m["inventory_verified"] = "UNKNOWN"
        (p / "review.json").write_text(json.dumps(m), encoding="utf-8")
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
    r = score_review(ROOT / "templates")
    assert r["language"]["gate"] == "UNKNOWN" and r["language"]["total"] is None and not r["structural_errors"]
    assert r["statement_validity"]["gate"] == "UNKNOWN" and r["text_acceptance"] == "UNKNOWN"
    print("PASS: blank templates stay UNKNOWN; no false approval.")


if __name__ == "__main__":
    main()
