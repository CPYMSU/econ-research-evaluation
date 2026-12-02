# Language and economic argument diagnostics

Method edition 1.5 treats L as an optional independent language score, Q as a record of problematic statements, and W as an examination of claim boundaries and preservation. Judge how passages advance the approved core proposition. Use the level of detail needed to answer the evaluation request and record the actual approach and scope. Replay an edition 1.4 diagnostic score with its seven original dimensions. Earlier locked L/Q/W/FR gates and historical reader thresholds use their recorded editions.

| L dimension | Relative weight |
| --- | ---: |
| L02 Terminology and references | 10 |
| L03 Logic and progression | 25 |
| L04 Contribution to the central argument | 20 |
| L05 Explanatory adequacy | 10 |
| L06 Fidelity to evidence | 10 |
| L07 Naturalness and economy | 10 |

Use source-linked 0–100 scores in `language_scores.csv` and identify the method and sample in `review.json`. Leave unknown scores as NE. With all six scores recorded, the scorer divides their weighted sum by 85. Coverage is expressed as a percentage of the same weight base. L01 is retired for current scoring. The optional `--unit-diagnostics` command can inspect detailed worksheets using the applicable edition. Current diagnostics skip the L01 worksheet column and do not require Q-T2 entries on every sentence.

Use Q to document a specific false, hollow, contradictory, unsupported, unnecessary or unclear statement and its effect on understanding. Use Q-T2 when an ambiguity remains after reading the context and materially changes what the reader takes the claim to mean. Use W to record evidence overreach, omitted findings, missing context or an indispensable qualification. Useful definitions, transitions, examples, negative evidence and meaningful reiteration can help the reader. Material numerical, logical or inferential issues belong under G. Leave genuinely unknown science explicit. Report the finding and its location, scope and consequence.

## 語言及經濟論證診斷

現行方法版 1.5 的 L 採可選獨立診斷，取消 L01 計分。以段落如何推進已確認的核心論點為主，按任務選用全文閱讀、抽樣或詳細診斷，並交代方法與範圍。未知分數保留 NE。可將有定位和理由的 L02–L07 各維 0–100 分填入 `language_scores.csv`。六項俱全時，以加權和除以 85 得出總分，覆蓋率按同一權重基數換算。鎖定的 1.4 診斷可依原七維權重重現，更早的文字驗收沿用各自的方法版。

Q 記錄無效或誤導表述。讀過上下文後仍有足以影響理解的歧義時，才用 Q-T2 定位並交代後果。W 記錄證據越界、必要主張流失或缺少不可省略的限定。保留有用的定義、自然承接、經濟直覺和反證。實質數學、數值或推論錯誤依 G 診斷。L/Q/W、清冊和讀者測試為診斷材料，投稿準備以實際科學問題、合規和適用的機構要求判斷。
