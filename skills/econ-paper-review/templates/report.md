# <work ID> | Review report: academic value, language and statement validity

Rules: method edition 1.1 (MK V2.4 basis, L-V1.1 / Q-V1.0) | Review ID: | Manuscript version: | SHA-256: | Authors: | Date: | Reviewer:

## 1. Scope and limits
Main text, figures, appendices, sources and code actually read; verification depth R0–R3; materials not obtained. Never write an unverified item as PASS.

## 2. Core proposition
One connected paragraph following CP01–CP06 (proposition, method, evidence, mechanism, boundary, value), with the opening idea and the closing general significance in bold. Keep the evidence, the mechanism and the limits; a short summary is no substitute.

CP01–CP06: see cp_checks.csv. Local propositions and evidence: cp_map.csv, claims.csv, evidence.csv.

## 3. Academic assessment
| Item | Weight | Score / NE | Location | Reason and limits |
| --- | --- | --- | --- | --- |
| A/N/V (journal paper) or E/C (thesis) | | | | |

Assessed weight / partial score: ; total (only when nothing is NE): ; suggested grade: ; novelty N: ; visualisation V: ; long-term potential and the conditions for it: .
Closest literature and the precise addition: novelty.csv. Figure problems: figures.csv.

Gates G1–G5 (PASS / FAIL / UNKNOWN) with evidence: ; verification depth R: .

## 4. Language and argument quality (L; not part of the academic score)
| Dimension | Weight | Applicable / scored | Score / NE | Main defects and locations |
| --- | --- | --- | --- | --- |
| L01 Sentence clarity | 15 | | | |
| L02 Terms and reference | 10 | | | |
| L03 Logical continuity between sentences | 25 | | | |
| L04 Link to the core proposition | 20 | | | |
| L05 Adequacy of explanation | 10 | | | |
| L06 Consistency of statements with evidence | 10 | | | |
| L07 Natural and efficient language | 10 | | | |

Record the full-text L score, coverage and exclusions, main-section scores and tasks, traceability to the core proposition, open P0/P1 issues, and fidelity and cross-document consistency. State the L gate (PASS / FAIL / UNKNOWN) with the worksheets, score calculation and any missing evidence.

Record the reader test gate (PASS / FAIL / UNKNOWN), score out of 12, and the critical questions and their scores. Give the Agent identity, run ID, date, tested manuscript SHA-256, verification of independence and manuscript-and-questions-only isolation, and where to find the run evidence. Include the six answers, manuscript locations and scoring reasons in `reader_test.csv`.

## 4A. Statement validity (Q; no weight; zero-defect gate)
| Item | Types | Confirmed | Sentence IDs and locations |
| --- | --- | --- | --- |
| confirmed incorrect academic statements | Q02; Q07 without EVI | | |
| confirmed meaningless sentences | Q01; Q06 | | |
| invalid logical inferences | Q03 | | |
| unexplained abstract statements | Q04 | | |
| redundant content with no necessary function | Q05; Q08 | | |
| distorted or fabricated empirical evidence | Q07 + EVI | | |

Q-T1–Q-T6 coverage: ; N/A reasons checked: ; open Q issues: ; Q gate: PASS / FAIL / UNKNOWN; text acceptance (L and Q together): PASS / FAIL / UNKNOWN. Failed sentences (original, type, failed test, action): sentences.csv and issues.csv.

## 5. Sentence and edge problems, by priority
| Issue ID / sentence or edge ID | Original | Meaning, function and premises | Defect | Revised sentence / action | Evidence / boundary | Re-check |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

Full worksheets: sentences.csv, links.csv, paragraphs.csv, claims.csv. Counter-evidence and limits stay in the text; language editing must not hide a substantive defect.

## 6. Revision plan
By P0–P3: exact location, action, expected improvement, acceptance evidence, and whether the author must approve. Record in issues.csv and revisions.csv. Re-check linked units after revising; stop once the gates pass.

## 7. Separate conclusions
Academic assessment: ; language acceptance (L): ; zero-defect acceptance (Q): ; manuscript state: ; actual submission state, version and evidence: .

## 8. Change and re-review record
Previous review ID and rules: ; revised manuscript hash: ; old-to-new ID map: ; closed and re-check issues: ; new issues and reasons: .
