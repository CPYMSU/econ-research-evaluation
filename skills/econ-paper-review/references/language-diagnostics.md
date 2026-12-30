# Language and economic argument diagnostics

For current reviews, use L/Q/W to support independent qualitative judgments with source locations. The numerical worksheets below reproduce pinned method editions. Current full numerical decisions use the [Three-Institute Review](three-institutes.md).

Method edition 1.6 treats L as an optional independent language score, Q as a record of problematic statements, and W as an examination of claim boundaries and preservation. Judge how passages advance the approved core proposition. Record the actual method and scope. Edition 1.5 keeps its six dimensions and earlier scoring units. Edition 1.4 keeps its seven dimensions. Earlier locked L/Q/W/FR gates and historical reader thresholds use their recorded editions.

| L dimension | Relative weight |
| --- | ---: |
| L02 Terminology and references | 10 |
| L03 Logic and progression | 25 |
| L04 Contribution of a paragraph or argument unit to the approved core proposition | 20 |
| L05 Explanatory adequacy | 10 |
| L06 Fidelity to evidence | 10 |

Use source-linked 0–100 scores in `language_scores.csv` and identify the method and sample in `review.json`. Leave unknown scores as NE. With all five scores recorded, divide their weighted sum by 75. Express coverage as a percentage of the same weight base. For L04, assess what the paragraph or argument unit contributes to the approved proposition. A unit may establish a premise, explain a mechanism, secure evidence, present counterevidence, delimit a claim, or guide the reader through the argument. In an optional `--unit-diagnostics` worksheet, record each examined unit and its location in `paragraphs.csv`, with its 0–4 score in `L04`. A missing paragraph score remains NE. Sentence-level L04 entries apply to their recorded historical editions.

Use Q to document a specific false, hollow, contradictory, unsupported, unnecessary or unclear statement and its effect on understanding. Use Q-T2 when an ambiguity remains after reading the context and materially changes what the reader takes the claim to mean. Use W to record evidence overreach, omitted findings, missing context or an indispensable qualification. Useful definitions, transitions, examples, negative evidence and meaningful reiteration can help the reader. Material numerical, logical or inferential issues belong under G. Leave genuinely unknown science explicit. Report the finding and its location, scope and consequence.

Record a style issue as an advisory observation when it materially increases reader effort or obscures meaning. Give the location and actual effect on reading. In the reviewed text, locate each identified instance of defensive prose and explain its effect on the claim or argument. Identify the evidence and explain the inference whenever the wording conceals a material boundary or competing explanation. Use the [paragraph check](../research-kingdom/references/creative-committee.md#write-the-claim-at-the-strength-of-its-evidence) for separately authorized editing. L01 and L07 carry scores only under the earlier editions where those dimensions apply.

## 語言及經濟論證診斷

現行評審用 L/Q/W 提供有原文定位的獨立定性解讀。以下計分工作表供復現鎖定的歷史方法版。現行全文計分用[三院評估](three-institutes.md)。

方法版 1.6 的 L 採可選診斷。將有定位和理由的 L02–L06 各維 0–100 分填入 `language_scores.csv`。五項俱全時，以加權和除以 75 得出總分，覆蓋率按同一基數換算。L04 按段落或論證單元評估它對已確認核心論點的貢獻，包括建立前提、闡明機制、提供證據與反證、界定主張或引導閱讀。使用可選的 `--unit-diagnostics` 時，在 `paragraphs.csv` 記錄單元、位置與 L04 的 0–4 分。無段落分數記為 NE。鎖定的 1.5、1.4 及更早評估依各自的維度、計分單元及權重重現。

Q 記錄無效或誤導表述。讀過上下文後仍有足以影響理解的歧義時，才用 Q-T2 定位並交代後果。W 記錄證據越界、必要主張流失或缺少不可省略的限定。保留有用的定義、自然承接、經濟直覺和反證。實質數學、數值或推論錯誤依 G 診斷。L/Q/W、清冊和讀者測試為診斷材料，投稿準備以實際科學問題、合規和適用的機構要求判斷。

文風若實際妨礙閱讀或理解，提出具體位置與影響，作為建議供作者參考。L01 與 L07 的獨立計分適用於納入該維度的舊版。
