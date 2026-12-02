# 經濟學研究評估體系

本項目把經濟學論文和學位論文的評估寫成有版本的標準，並做成 Claude Code 插件。插件包含 `econ-paper-review` 技能、稿件評審與學科校準角色、審查模板與驗證程式。

它對每一篇稿件提出五個問題：

- **核心論點是甚麼？** 用一段完整的論述說清楚：經濟學思想、方法、證據、機制、邊界和現實意義。
- **研究有沒有價值？有沒有新意？**
  - 用六個維度評分。
  - 創新程度以審查者實際讀過的最接近文獻為比較基準。
  - 圖表要實際看過才評。
- **研究是否可靠？**
  - 有五道硬性門檻：誠信與資料、理論正確、證據匹配、合規與獨立貢獻、可核驗。任何高分都不能抵銷門檻缺陷。
  - 須寫明實際達到的查核深度。
- **讀者能否看懂？** 逐句審查語言與論證。由獨立 Agent 閱讀稿件並回答六道事先固定的問題，另一位審閱者按原文評分。總分須達 11／12，每道關鍵題須得 2／2。
- **每一句話都有存在的理由嗎？** 學術表述有效性審查：錯誤、無意義、循環、過度抽象或沒有作用的句子，都不能留到定稿。

全文評估最後由經濟學學術品味終審委員會先獨立讀稿，再核對證據和舊評。質性裁決交代讀者獲得甚麼認知、哪些修改確有必要，以及何時停止。W-V1.0 檢查必要主張與限定是否保留。文本驗收要求 L、Q、W 三項通過。[敘事與主張保全](skills/econ-paper-review/references/zh-Hant/narrative-preservation-W.zh-Hant.md) · [學術品味終審](skills/econ-paper-review/references/zh-Hant/economic-judgment.zh-Hant.md)

委員會 V1.1 在首次獨立讀稿後，以 2007–2026 年經濟學獎案例校準學術判斷，對照稿件如何提出問題、解釋機制或檢驗命題。2006 年研究另作補充。 [案例索引](skills/econ-paper-review/references/nobel-calibration.md)

## 三層評估

| 層級 | 報告內容 |
| --- | --- |
| 通用科研評分 | 學術質量及原有權重與硬性門檻 |
| 學科專項尺度 | 經外部案例校準並由議會與用戶核准的 0–5 分學科契合度 |
| 機構及評審場景 | 按學位委員會、期刊等具體要求逐項核查準備度 |

首個草案涵蓋俄羅斯 5.2.5 世界經濟學的國際貿易研究，另附 RUDN 評審場景資料。每一層的依據和結果獨立記錄。[學科校準指引](skills/econ-paper-review/references/zh-Hant/discipline-calibration.zh-Hant.md) · [5.2.5 草案](skills/econ-paper-review/references/profiles/world-economy-5.2.5.md)

## 審查內容

| 部分 | 內容 | 尺度 |
| --- | --- | --- |
| CP01–CP06 | 核心論點：立論、方法、證據、機制、邊界、價值 | 充分／部分／缺失 |
| A01–A06 | 期刊論文：核心思想 25、創新 20、現實意義 20、實證證據 15、方法 10、可視化 10 | 0–100 |
| N01–N05 | 相對最接近文獻的創新程度 | 0–100 |
| V01–V05 | 圖表：經濟現象、經濟機制、統計結果、證據完整性、視覺品質 | 0–100 |
| E01–E16、C1–C3 | 學位論文：全篇及按功能劃分的三章 | 0–5 |
| G1–G5 | 硬性門檻 | PASS／FAIL／UNKNOWN |
| R0–R3 | 實際查核深度 | — |
| L01–L07 | 逐單元的語言與論證品質 | 每單元 0–4，每維度 0–100 |
| Q01–Q08、Q-T1–Q-T6 | 學術表述有效性：每句六項測試 | 已確認缺陷清零 |
| FR-V1.0 | 全文終審：核心論點、現實意義、可理解性及表達銜接 | PASS／FAIL／UNKNOWN |
| J1–J7 | 經濟價值、證據與讀者所得 | 質性裁決 |
| W01–W06 | 敘事與主張保全，反查必要主張、條件與證據的落點 | PASS／FAIL／UNKNOWN |

每一項主張都標明證據類型：
- T：理論；
- D：描述；
- A：統計關聯；
- I：已識別的因果效應；
- U：尚未驗證。

## 安裝與使用

在 Claude Code 對話中輸入：

```
/plugin marketplace add CPYMSU/econ-research-evaluation
/plugin install econ-research-evaluation@econ-research-evaluation
```

之後可以直接說：
- 「按期刊論文審查 paper.docx」；
- 「thesis.pdf 的核心論點是甚麼？」；
- 「逐句審查 draft.md 的引言」。
- 「為國際貿易博士論文建立學科專項評分草案，並單獨列出答辯委員會的正式要求」。

也可以直接調用技能：`/econ-research-evaluation:econ-paper-review 路徑`。

其他工具（例如 OpenAI Codex）的用法：
- 把 `skills/econ-paper-review` 複製到 `.agents/skills/`；
- 或讓代理先讀根目錄的 `AGENTS.md`。

## 現況與限制

- 權重和門檻是作者自己的內部標準，尚未經大量稿件校準。
- 這套體系不是任何大學、學位委員會或期刊的官方制度。
- AI 審查會出錯。每一項評分都是附理由的審查判斷，使用者須核對理由。
- 學位論文類最初為世界經濟專業的博士論文制定，用於其他學科或院校時須另行校準。

## 來源與授權

公開方法版 1.3 採用作者的「MK 研究評估體系」V2.5，包含 W-V1.0 敘事與主張保全、FR-V1.0 全文審查及委員會質性裁決。學科及機構校準與 L-V1.1 獨立 Agent 讀者測試亦適用。發布版 1.4.0 為新的委員會審查加入 J-V1.1 案例參照。

中文原文見 `skills/econ-paper-review/references/zh-Hant/evaluation-framework.zh-Hant.md`；英文與中文不一致時，以中文為準。

授權：
- 程式、模板及 JSON 檔案採用 MIT 授權；
- 規則文字及說明文件採用 CC BY 4.0，引用時請註明「CPYMSU, Economics Research Evaluation Framework」。
