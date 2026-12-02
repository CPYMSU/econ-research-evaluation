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
- **讀者能否看懂？** 按需求進行整體、抽樣或逐句診斷，可另行安排獨立讀者。
- **讀者能否從文字掌握可靠的主張？** 記錄誤導、語意障礙、證據越界和有據內容的遺漏。

評估模式唯讀，交付有據學術評價。品味委員會由七位專家協作解讀全文，再由獨立主席統整。獲授權時才將主席的整合成果寫入新版本。L、Q、W 用於診斷，科學要求依 G 和實際證據判斷。 [語言診斷](skills/econ-paper-review/references/language-diagnostics.md) · [品味委員會](skills/econ-paper-review/references/zh-Hant/creative-committee.zh-Hant.md)

主席定論交代文章寫給誰、哪些社會主體的選擇形成了結果，以及讀者因此多懂了甚麼。六項二元指標獨立判斷核心論點、經濟機制、自然表達、讀者認知、社會主體和讀者適配。 [主席定論](skills/econ-paper-review/references/zh-Hant/creative-committee.zh-Hant.md#主席的完整定論)

七位專家可在初讀後按研究問題選讀 2007–2026 年經濟學獎案例及 2006 年 Phelps 補充案例。 [案例索引](skills/econ-paper-review/references/nobel-calibration.md)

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
| L01–L07 | 獨立語言與論證品質診斷 | 每維度 0–100，保留採用方法與範圍 |
| Q01–Q08、Q-T1–Q-T6 | 學術表述有效性 | 有據診斷 |
| FR-V1.0、J1–J7 | 歷史方法的全文及質性評審 | 依版本重現 |
| 品味委員會 | 七位專家聯合解讀，獨立主席統整 | 定性判斷 |
| W | 有據主張、適用條件和證據的保全 | 有據診斷 |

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
- 「按期刊論文評估 paper.docx，交付唯讀報告。」
- 「召集七位專家解讀 paper.docx，交付共同見解。」
- 「將已確認的委員會成果另存為授權的新稿。」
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

公開方法版 1.4 沿用 MK V2.5 評估規則。MK V2.6 的創作流程由七位專家協作，再由獨立主席決定學術表達。既有評分權重與歷史版本可繼續重現。

中文原文見 `skills/econ-paper-review/references/zh-Hant/evaluation-framework.zh-Hant.md`；英文與中文不一致時，以中文為準。

授權：
- 程式、模板及 JSON 檔案採用 MIT 授權；
- 規則文字及說明文件採用 CC BY 4.0，引用時請註明「CPYMSU, Economics Research Evaluation Framework」。
