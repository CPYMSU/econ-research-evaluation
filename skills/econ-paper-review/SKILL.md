---
name: econ-paper-review
description: Review economics papers and theses before submission or defense. Assess causal evidence, novelty, real-world significance, and whether readers can follow the paper's central claim. Calibrate field-specific economics rubrics and produce evidence-linked findings, revision priorities and scores.
license: MIT for scripts and templates; CC BY 4.0 for the rule text
metadata:
  version: "1.4"
  author: "Peiyuan Cai (CPYMSU)"
  based-on: "MK V2.5 / L-V1.1 / Q-V1.0 / W-V1.0"
---

# Economics paper review

This skill applies the Economics Research Evaluation Framework, method edition 1.3. Read the applicable rules in `references/` in full before scoring. Reproduce locked reviews under their original edition.

- `references/framework.md`: principles, evidence types, hard gates G1-G5, verification depth R0-R3, core proposition (CP), journal-paper scores (A, N, V), grades, thesis scores (D: E01-E16, C1-C3), manuscript states, review procedure and report.
- `references/language-audit-L.md`: the sentence-by-sentence language and argument audit (L01-L07), logic edges R01-R12, the reader test and the L gate.
- `references/statement-validity-Q.md`: the statement-validity audit (Q01-Q08, Q-T1-Q-T6) and its zero-defect gate.
- `references/narrative-preservation-W.md`: W01–W06, the Claims & Boundaries Ledger and mandatory V2.5 text acceptance.
- [Final manuscript review (FR-V1.0)](references/final-review.md) and its [Traditional Chinese counterpart](references/zh-Hant/final-review.zh-Hant.md): the technical synthesis of the central claim, practical meaning, comprehension and expression.
- [Economic Judgment & Scholarly Taste Committee (J-V1.1)](references/economic-judgment.md) and its [Traditional Chinese counterpart](references/zh-Hant/economic-judgment.zh-Hant.md): the concluding qualitative recommendation for a full paper, thesis or research proposal review. The [calibration index](references/nobel-calibration.md) is for use after the Committee's independent reading.
- `references/discipline-calibration.md` and its [Traditional Chinese counterpart](references/zh-Hant/discipline-calibration.zh-Hant.md) guide discipline calibration and separate institution or venue readiness.
- `references/zh-Hant/evaluation-framework.zh-Hant.md`: the governing Chinese version of the evaluation framework, including L and Q.

Peiyuan Cai developed the framework. [Author and research](https://github.com/CPYMSU/econ-research-evaluation#author-and-research)

## Rules that are never relaxed

1. Read the whole manuscript, its appendices and its figures. Render the pages that hold figures and equations and look at them; never judge a figure from its caption or score from an abstract.
2. Do not change the manuscript, data, code or author list unless the user asks. Write only to the review folder.
3. What you have not seen or verified is NE or UNKNOWN: never zero, never PASS. Do not guess scores and do not claim a replication you did not run.
4. Label every claim with its evidence type: T theory, D descriptive, A statistical association, I identified causal effect, U unverified. Never present an association as a cause.
5. Judge novelty against the closest existing literature you actually found and read, not by how surprising an idea sounds. If a key comparison paper cannot be obtained, the affected N items are NE.
6. Resolve failed hard gates (G1-G5), open P0/P1 findings, confirmed Q defects, and any W material defect before recommending readiness. Apply the same severity to overclaiming and underclaiming of comparable impact.
7. The L-V1.1 reader test uses an independent Agent in a fresh session with only the version-locked manuscript and six fixed questions. Report the provenance of that run. Record `UNKNOWN` when the host cannot provide a separate reader context or the run cannot be verified.
8. Review results, scores and the framework's terms never go into the manuscript's own text.

## Choose the mode

| The user asks for | Mode |
| --- | --- |
| the core proposition of a paper | 1 |
| a full review, a grade or a pre-submission check | 2 |
| a sentence-level audit of a section or a short text | 3 |
| a check of a revised version | 2, with the re-review rules (framework section 12; L section 14.9; Q section 15.3) |
| establish, revise or apply a subfield-specific scoring profile | 4 |
| assess the economic value and feasibility of a research proposal | 5 |

### Mode 1: core proposition

Read the whole manuscript. Write the heading "<manuscript ID> | Core proposition" and under it one connected paragraph that moves from proposition to method, evidence, mechanism, boundary and value, with the opening idea and the closing significance in bold. Use the manuscript's own verifiable numbers (framework section 01A). Then mark CP01-CP06 as sufficient, partial, missing or NE, with locations. Give no scores unless asked.

### Mode 2: full review

1. **Lock the version.** Record the path and SHA-256 of every file you read (for example `python -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" FILE`) and list the materials you could not obtain.
   If the review includes field fit, confirm the approved discipline profile before scoring. Follow [mode 4](#mode-4-discipline-calibration) when the profile needs calibration. Record applicable institution or venue requirements separately from universal academic and text checks.
2. **Open a review folder.** Create `reviews/<work-id>/<date>_<version>_<review-id>/` in the user's project (ask where if unclear) and copy every file from this skill's `templates/` into it. Fill `review.json`: identity, versions, scope, `review_type` A for a journal paper or D for a thesis.
3. **Extract the text** (DOCX: python-docx or pandoc; PDF: pdftotext or PyMuPDF) and render the figure and equation pages to images.
4. **Core proposition and local propositions.** Write the CP (mode 1). Fill `cp_map.csv` (B01, B02 and so on, each with T/D/A/I/U), `evidence.csv` and `cp_checks.csv`. Fix the section list in `chapters.csv` (main = YES or NO) before any scoring; a main section cannot be dropped later to pass a gate.
5. **Delegate the independent judgements** to the plugin's agents. In Claude Code use `econ-research-evaluation:<agent>`. With other tools, use the same role instructions in separate agent runs. Give the specialist reviewers the manuscript paths, the review folder and the rules, with outputs under `<review folder>/parts/<agent name>/`. Give the independent reader only the handoff below.
   - `core-proposition-reviewer`: A01, A03, A04 and A05 (or E01-E16 and C1-C3 for a thesis), gates G1-G5, depth R0-R3.
   - `novelty-comparator`: the closest literature and N01-N05. Give it the CP and the manuscript, not your scores.
   - `figure-reviewer`: V01-V05 after rendering and viewing every figure.
   - `statement-auditor`: one per main section, run in parallel: the sentence inventory, L scores, logic edges, claims and the six Q tests for every sentence, with issues graded P0-P3.
   - `independent-reader`: freeze Q1–Q6 and their expected answers and source locations before delegation. Mark the core proposition, key indicator and evidence boundary questions critical. Start a fresh Agent session that did not take part in drafting, revising or reviewing this work. Provide only the locked manuscript and the six questions. Keep the key, CP summary and all review files outside the handoff. Have a separate reviewer score the returned answers against the frozen key. In `reader_test.csv`, record the actual answers, source locations and scoring reasons. In `review.json`, record `reader_kind: AGENT`, `reader_agent`, `reader_run_id`, `reader_date`, `reader_evidence` and `reader_manuscript_sha256`. Record `reader_independent: PASS` and `reader_isolated: PASS` only after verifying the run and its actual inputs.
6. **Merge the parts** into the folder's own worksheets: one inventory, unique IDs, consecutive `order` within each source, exactly one adjacency edge for each pair of adjacent sentences (add the section edges between sections yourself; a cross-section edge belongs to the later section). Count sentences, paragraphs, edges, claims and sections yourself and enter the counts in `review.json` under `inventory_counts`. Set `inventory_verified` and `full_scope_verified` to PASS only after checking the inventory against the manuscript.
7. **Run the scorer**: `python "${CLAUDE_SKILL_DIR}/scripts/score_review.py" <review folder> --output <review folder>/score_result.json` (outside Claude Code: `python scripts/score_review.py ...` from this skill's folder). Fix every `structural_errors` entry first, then read `pending`, `academic_pending` and `known_failures`. The scorer checks arithmetic and structure only.
8. **Complete W and FR.** Have the methods Auditor verify and freeze `claims_boundaries_ledger.csv` before any narrative revision. Use `narrative-writer` in a separate authorized revision stage with the passage mapping. Use authorial **we** throughout English manuscript text, including single-author drafts, abstracts and appendices. Use we/our/us/ours and correct agreement, preserving quoted text and authorship records. On review-only work, preserve the source and return findings. The independent `final-manuscript-reviewer` checks the locked draft, ledger, revision records where applicable, CP, L/Q and reader record. Fill `narrative_gates.csv` and the W/FR records in `review.json`, then rerun the scorer.
9. **Dispatch the final qualitative Committee.** Start `economic-judgment-committee` in a new context with the locked draft, necessary appendices and first-reading instructions. Wait for its initial reading and core proposition before providing reviewed evidence, prior judgments or calibration cases. In a separate follow-up, reconcile both claim bounds, earlier requests and the independent reader result. In J-V1.1, use one to three cases relevant to the manuscript's question or mechanism. When there is no useful match, record why and use closer primary research. Record the comparison, its evidence boundary, J1–J7 and the qualitative recommendation. Apply this step to each complete work in a portfolio. For research proposals, distinguish planned work from evidence obtained.
10. **Write `report.md`** from the template. Lead with the core proposition, evidence and practical significance. Give the FR synthesis, six W decisions, evidence coverage, the Committee recommendation and the minimum necessary actions. Record any outstanding evidence and keep the qualitative recommendation, formal readiness, academic scores and actual submission separate.

### Mode 3: sentence-level audit

For a section or a short text, build the inventory, score L01-L07 where they apply, run Q-T1-Q-T6 on every sentence, record the logic edges, and list every Q failure with its type, the failed test, the reason and a corrected sentence or a deletion. A partial audit never yields a full-text L score or a PASS.

### Mode 4: discipline calibration

Run [the calibration workflow](references/discipline-calibration.md) with the `research-discipline` Agent and a separate council Agent. Pin the approved discipline profile before scoring any target. Record discipline fit on its own 0–5 anchors and record venue readiness against verified requirements. If an approved profile is unavailable, report field fit as pending and continue any requested universal review.

### Mode 5: research proposal

Lock the proposal and available supporting materials. Follow the two-stage Committee handoff in step 9. Evaluate the economic question, likely knowledge gain, plausible mechanism, identification or evidence plan, and scope of the expected interpretation. Mark planned tests and expected findings as pending. Apply only verified requirements in scope and report a qualitative recommendation with the minimum validation or revision needed.

## When is a manuscript READY?

Only when all of the following hold:
- the academic review is complete and every applicable hard gate has passed;
- the L gate passes: L >= 90, L03 and L04 >= 90, every other L dimension >= 80, each main section >= 85, no open P0 or P1, the full inventory reviewed, and an independent Agent reader scoring at least 11/12, with 2/2 for each critical question;
- the Q gate passes: every sentence passes all six tests or has a justified N/A, and there are zero confirmed invalid statements of any type.
- the W gate passes all six checks with a locked, verified ledger, all required placements and an independent Gatekeeper. Use L/Q/W for V2.5 text acceptance.
- the FR-V1.0 gate passes all four final checks for the same full manuscript. A failed check requires revision; incomplete evidence keeps readiness pending.

These thresholds are internal and not yet calibrated across many manuscripts; say so when you report against them.

## Field values

- `cp_checks.csv` status: sufficient, partial, missing, NE.
- `links.csv`: kind sentence, paragraph, section or dependency; relation R01-R12; validity valid, partly valid, invalid or NE.
- `sentences.csv`: L01, L02, L04 and L07 are 0-4 or NE (L02 may be N/A with `L02_na_reason`); function DIRECT, INDIRECT, BOUNDARY, STRUCTURAL, SUMMARY or UNLINKED; Q_T1-Q_T6 are PASS, FAIL, N/A or NE (Q-T2, Q-T3 and Q-T6 are never N/A; any N/A needs `Q_na_reason`); `Q_codes` lists Q01-Q08, plus EVI when empirical evidence is distorted, for example `Q07;EVI`.
- `paragraphs.csv`: L05 is 0-4, NE or N/A (with `na_reason`). `claims.csv`: L06 is 0-4 or NE.
- `issues.csv`: dimension (L01-L07, Q, G1-G5 and so on); code SEM, REF, LOG, REL, EXP, EVI, STY or Q01-Q08; severity P0-P3; status OPEN, IN_PROGRESS, RECHECK or CLOSED (closing needs verification, reviewer and date).
- `academic_scores.csv`: A01 and A03-A05, N01-N05 and V01-V05 are 0-100; E and C items are whole numbers 0-5; NE where not assessed; A02 and A06 are computed from the N and V totals.

The Chinese values of the original framework (for example 充分, 成立) are accepted as well.
