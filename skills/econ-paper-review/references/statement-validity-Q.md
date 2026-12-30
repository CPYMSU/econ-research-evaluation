# 15 | Statement validity audit (Q-V1.0)

> Historical method edition 1.3 reference. Apply its gates for locked reviews under that edition. Use the [current diagnostic guide](language-diagnostics.md) and the [seven-expert committee workflow](../research-kingdom/references/creative-committee.md) in present work.

Version 2.4 (2026-12-02) introduced Q for the same material covered by L. This includes A-type journal and conference papers, D-type dissertations and their formal abstracts, defence scripts and necessary appendices. The L audit already covers empty statements, invalid reasoning, compressed meaning, redundant text and departures from the core proposition. Its scoring can still leave a meaningless sentence in a high-scoring manuscript as a P2 defect. The Q gate requires every confirmed defect to be resolved. [Language and argument quality audit, §14](language-audit-L.md)

Every sentence must convey a valid meaning, have a reason to be there and contribute to the reader's understanding of the paper.

Q carries zero weight in the A, D, N, V and L scores and the nine-grade academic rank. L assesses the quality of expression and argument. Q determines whether each sentence can stay. Use the sentence inventory and worksheets shared with L under §14.2 for both judgements. A final manuscript requires both gates to pass. A confirmed, unresolved Q defect blocks text acceptance even when L scores 98. Base review and revision decisions on what the text says and the evidence that supports it. Authorship and AI detection fall outside the audit's scope.

## 15.1 | Eight types of invalid academic statements (Q01–Q08)

| Code | Defect type | What to look for |
| --- | --- | --- |
| Q01 | Empty verbiage | The text appears to make an argument yet conveys no substantive information. |
| Q02 | Nonsense against common sense | The statement violates a basic economic principle, mathematical relationship or real-world constraint. |
| Q03 | False logical connection | A connective such as “therefore”, “thus” or “consequently” signals an inference that the preceding text cannot support. |
| Q04 | Over-abstract statement | The text combines abstract concepts without identifying a concrete economic meaning. |
| Q05 | Circular argument | The text restates the same conclusion in different words and adds no explanation. Also record Q03 if the proposed conclusion is itself used as a premise to prove it. |
| Q06 | Pseudo-profundity | The text adopts a counterintuitive, philosophical or theoretical form without developing a substantive idea. |
| Q07 | Wrong or fabricated statement | The data or concepts are wrong, a citation misrepresents its source, or the conclusion misstates the evidence. Add `EVI` for distorted or fabricated empirical evidence. |
| Q08 | Content with no function | The text serves no supporting proposition, research task or purpose for the reader's understanding. |

## 15.2 | Six mandatory tests for every sentence (Q-T1–Q-T6)

| Test | Question to answer | Typical codes when the test fails |
| --- | --- | --- |
| Q-T1 Truth | Is the sentence correct and consistent with the data, mathematics and economic principles? | Q02, Q07 |
| Q-T2 Meaning | Can you state exactly what the sentence means in plain language? | Q01, Q04, Q06 |
| Q-T3 Information increment | What information or necessary function does this sentence add to the preceding text? | Q05, Q01 |
| Q-T4 Logic | Does the sentence reasonably follow from the evidence or premises it cites? | Q03, Q07 |
| Q-T5 Economic meaning | What concrete economic relationship, method or research condition does it describe? | Q04, Q06, Q01 |
| Q-T6 Necessity | What would the reader lose if you deleted the sentence? | Q08, Q05 |

Record `PASS`, `FAIL`, `N/A` or `NE` for each test. Q-T2, Q-T3 and Q-T6 apply to every sentence. The reviewer must document and verify the reason for each `N/A`. Use `NE` for a test that still needs to be reviewed.

| Test | When `N/A` is permitted |
| --- | --- |
| Q-T1 | The sentence makes no assertion, such as a research question phrased as a question. |
| Q-T4 | The sentence makes no inference from premises. Examples include definitions, descriptions of data or methods and structural signposts. |
| Q-T5 | The sentence has a purely structural role, such as a transition or a signpost to a section, figure or table. |

Apply Q-T6 last. Determine whether deleting the sentence would impair the presentation of the research idea, reasoning or empirical evidence, the completeness of the method or the reader's understanding. If none would suffer, the sentence has no reason to remain. Necessary definitions, transitions, summaries, counter-evidence and research limitations pass Q-T3 and Q-T6 through the function they serve. Record that function in `plain_meaning` or `trace_path`. Abstracts, conclusions and recaps may restate earlier points when doing so helps the reader understand the paper. Any restatement must preserve the conclusions already established.

Check the Claims & Boundaries Ledger during the Q-T3 and Q-T6 deletion tests. Retain every necessary claim, condition, counterevidence item, explanation, and item needed for reproducibility or figure interpretation. Move or combine material where the revision preserves its necessary function. [W-V1.0](narrative-preservation-W.md)

## 15.3 | Decisions and revisions

1. A `FAIL` on any test confirms a defect. Record the primary type in `Q_codes`, adding secondary types and `EVI` where applicable. In `issues.csv`, record `dimension` as `Q` and include the Q code, original text, problem and revision action.
2. Assign `FAIL` only when you can identify the exact wording and explain why it fails. For Q-T1 and Q-T4, identify the conflicting data, principle or source, or the missing premise. Record unresolved suspicions as `NE` and list them for verification. Verify them before changing the text or recording `PASS`.
3. Assign severity under §14.8. A Q07 defect that materially distorts a research conclusion is P0 and must also be referred to G2/G3. Refer misrepresented data sources or citations to G1 as well. Every confirmed Q defect from P0 through P3 must be resolved before finalisation, regardless of scores.
4. Choose `CLARIFY`, `SPLIT`, `MERGE`, `MOVE` or `ADD` to make the statement correct, concrete and functional. Use `DELETE` to remove it or `ESCALATE` to refer it for research. Use `KEEP` only when a reviewer withdraws the original `FAIL` after rechecking it, and record the reason and reviewer. Hedging, vague connectives and ambiguous wording do not resolve the underlying issue. A rewrite must introduce no substantive claim absent from the original. Follow any frozen research protocol under §14.9.
5. Reassess the revised manuscript against its new hash. Repeat all six tests on revised sentences. Carry over results for unchanged sentences using the mapping from old sentence IDs to new ones. Repeat Q-T3, Q-T4 and Q-T6 when the context changes, such as when the preceding sentence is deleted or the paragraph moves.

## 15.4 | Zero-defect gate for statement validity

| Acceptance criterion | Codes | Requirement |
| --- | --- | --- |
| Confirmed incorrect academic statements | Q02, or Q07 without `EVI` | 0 |
| Confirmed meaningless sentences | Q01 or Q06 | 0 |
| Invalid logical inferences | Q03 | 0 |
| Unexplained abstract statements | Q04 | 0 |
| Redundant content with no necessary function | Q05 or Q08 | 0 |
| Distorted or fabricated empirical evidence | Q07 with `EVI` | 0 |
| Test coverage | Q-T1–Q-T6 | All six tests for every sentence are `PASS` or justified `N/A`. |

| Q gate | Decision rule |
| --- | --- |
| `PASS` | A person has verified the completeness of the inventory for the review scope. All six tests for every sentence are complete with no `FAIL` and `issues.csv` has no open Q defects. |
| `FAIL` | At least one test still has a `FAIL` or a Q defect remains open in the manuscript under review. This takes precedence over `UNKNOWN`. |
| `UNKNOWN` | There is no confirmed defect, but a test remains `NE`, the inventory has yet to be verified or the worksheets contain a structural error. |

V2.5 text acceptance requires L, Q, and W PASS and the independent Agent reader evidence under §14.8. Check academic gates, verification depth, N/V, and submission status under their own rules. Resolve confirmed defects and keep unverified material pending.

## 15.5 | Illustrative examples

### Example 1 | Empty verbiage (Q01 and Q04, failing Q-T2 and Q-T5)

> The dynamic interaction of multidimensional economic factors constitutes a complex and evolving mechanism of structural transformation.

The sentence leaves readers unable to identify the factors, how they interact, which structure changes or what economic relationship they could test. A hypothetical mechanism can be stated in concrete terms.

> When payment restrictions increase transaction costs, smaller exporters may find it more difficult to maintain their sales than larger exporters.

### Example 2 | Invalid inference (Q03, failing Q-T4)

> Trade diversification increased, so trade resilience improved.

A wider product range alone cannot establish greater resilience. The claim would require analysis of shared economic constraints and dependence across risks. The following sentence states a condition under which the mechanism could hold.

> An increase in product variety may improve trade resilience if the additional product lines are not highly exposed to the same adverse economic conditions.

### Example 3 | Text with no information increment (Q01 and Q08, failing Q-T3 and Q-T6)

> These findings provide important insights into the complex nature of international trade and offer valuable implications for future research.

The sentence leaves the reader guessing what the findings establish. For example, if a study found the following relationship, the sentence could name it directly.

> The findings show that an increase in the number of traded products can coexist with stronger dependence among their adjustment states.

## 15.6 | Worksheet fields, scorer and report

In `sentences.csv`, record Q-T1–Q-T6 in `Q_T1` through `Q_T6`. Enter the applicable defect codes Q01–Q08 and the optional `EVI` flag in `Q_codes`, separated by semicolons. Document each `N/A` in `Q_na_reason`. In `issues.csv`, set `dimension` to `Q` and record the defect code under `code`, adding `EVI` when applicable. To close a Q issue in the worksheets, record `CLOSED` with the verification, reviewer and date.

The scorer checks test status and coverage, whether `N/A` is permitted for the test and whether a reason is recorded. It also checks whether each failed sentence has an applicable type and a Q issue record linked to the sentence. Reviewers verify that each reason is valid and that the reported codes and issues correspond to the findings. Keep the grounds for sentence-level `PASS` and `FAIL` decisions in the worksheets. The scorer reports the six counts from §15.4, the Q gate and combined text acceptance. [`scripts/score_review.py`](../scripts/score_review.py)

Report Q after L. Include the six defect counts, coverage, the Q decision and every failed sentence with its original text, codes, failed tests and proposed action.
