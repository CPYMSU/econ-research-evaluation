# Language and economic argument diagnostics

Under current MK V2.5, L is an independent language score, Q describes problematic statements, and W examines claim boundaries and preservation. Use the level of detail needed to answer the actual evaluation request. Whole-manuscript reading, sampled passages, sentence audits and independent readers yield different evidence. Record the actual approach and scope. Earlier locked L/Q/W/FR rules and historical reader thresholds apply when reproducing their recorded editions.

| L dimension | Weight |
| --- | ---: |
| L01 Sentence meaning | 15% |
| L02 Terminology and references | 10% |
| L03 Logic and progression | 25% |
| L04 Contribution to the central argument | 20% |
| L05 Explanatory adequacy | 10% |
| L06 Fidelity to evidence | 10% |
| L07 Naturalness and economy | 10% |

Use source-linked 0–100 scores in `language_scores.csv` and identify the method and sample in `review.json`. Leave unknown scores as NE. The normal scorer calculates a weighted L total when all seven scores are recorded with evidence. A sentence-level calculation must use an actual sentence-level audit. The optional `--unit-diagnostics` command can inspect old worksheet formats without applying them as current acceptance criteria.

Use Q to document a specific false, hollow, contradictory, unsupported, unnecessary or unclear statement and its effect on understanding. Use W to document evidence overreach, omitted findings, missing context or an indispensable qualification. Useful definitions, transitions, examples, negative evidence and meaningful reiteration can help the reader. Material numerical, logical or inferential issues belong under G. Leave genuinely unknown science explicit. Report the finding and its location, scope and consequence.

## 語言及經濟論證診斷

現行 MK V2.5 的 L 保留七維權重並獨立計分，Q 記錄無效或誤導表述，W 診斷證據越界與必要主張流失。可以按任務進行整體評價、抽樣、詳盡逐句或獨立讀者測試，交代採用的方法與範圍。未知分數保留 NE。具定位和理由的七維 0–100 分可填入 `language_scores.csv`，由計分程式按原權重計算。

對難懂、錯誤或流失的內容，指出實際位置、閱讀影響和證據。保留有用的定義、自然承接、經濟直覺、反證及必要限定。實質數學、數值或推論錯誤依 G 診斷。L/Q/W、清冊和讀者測試為診斷材料，投稿準備以實際科學問題、合規和適用的機構要求判斷。鎖定的歷史評估依原版本重現。
