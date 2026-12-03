# 經濟學研究評估體系

本項目把經濟學論文和學位論文的評估寫成有版本的標準，並做成 Claude Code 插件。插件包含 `econ-paper-review` 技能、稿件評審與學科校準角色、審查模板與驗證程式。

全文評估預設採用 Research Kingdom 的三院唯讀流程。評審從鎖定稿件與證據重建核心論點，可登記為已核准、候選或缺失。局部評審交付附有證據定位的定性報告。創作另依作者已核准的核心論點進行。獲作者授權後，委員會把採納的修訂意見逐項連到新稿的位置與核對結果。作者因此能追查哪一個推論改變了，以及依據是什麼。 [架構圖、執行順序與設計理由](ARCHITECTURE.zh-Hant.md) · [English](ARCHITECTURE.md)

品味院從人的處境出發，解釋資訊、預期與可行選擇如何形成不同決策，以及決策如何影響其他人的成本、利益與風險。各專家以原技術角色提交獨立解讀、證據位置與分歧。三位院長獨立初讀，聽取各自院內意見，對照最接近的原始研究和相關領域的優秀原作後各自給分。報告分別列出三個分數、評估範圍、執行情況和科學狀態。三個同範圍、有據的數字可計等權平均，包括明示的暫評。實質科學問題未通過、待查或評價暫定時不授正式品級。 [人事名冊](skills/econ-paper-review/references/personnel-registry.json) · [三院流程](skills/econ-paper-review/references/three-institutes.md)

分數須附上專業領域、研究設計、主張及證據要求。只有評審規則、範圍和研究要求實質相當的作品，才適合比較數字。主張不可缺少的證據尚未核驗時，完整分數留空。想另外評一篇同類論文，可主動提出要求。 [分數的適用範圍](skills/econ-paper-review/references/zh-Hant/evaluation-framework.zh-Hant.md#現行三院分數的適用範圍)

## 機構與 Agent

```mermaid
flowchart TD
    A["作者<br/>確認核心論點與授權修訂"]
    A --> P["經濟學插件"]
    A --> R["Research Kingdom<br/>共用的全文評分流程"]
    P --> Q["定性評審與學科校準"]
    P --> T["學術品味委員會<br/>主席與七位專家<br/>作者聯絡官協助授權創作"]
    R --> S["學術評估院<br/>Prof. Dr. Edmund Lu"]
    R --> U["學術品味院<br/>Prof. Dr. Alexander Gu"]
    R --> K["科研成果院<br/>Prof. Dr. Benjamin Meng"]
```

定性評審和稿件解讀可使用插件的 Claude Code 角色。完整評分由 Research Kingdom 三位院長各自出具一項整體分數。圖中姓名為虛擬 AI 角色。 [詳細 Agent 分工圖及權限](ARCHITECTURE.zh-Hant.md#機構與-agent-分工)

它對每一篇稿件提出五個問題：

- **核心論點是甚麼？** 用一段完整的論述說清楚：經濟學思想、方法、證據、機制、邊界和現實意義。
- **研究有沒有價值？有沒有新意？**
  - 從具體證據推導論文增加了什麼知識、在哪些條件下成立，以及它改變哪個判斷。
  - 院長對照最接近的原始文獻及相關領域的優秀研究。適合的諾獎相關原作可供比較思想深度及論證方式。
  - 圖表要實際看過才評。
- **研究是否可靠？**
  - 有五道硬性門檻：誠信與資料、理論正確、證據匹配、合規與獨立貢獻、可核驗。任何高分都不能抵銷門檻缺陷。
  - 須寫明實際達到的查核深度。
- **讀者能否看懂？** 按需求進行整體、抽樣或逐句診斷，可另行安排獨立讀者。
- **讀者能否從文字掌握可靠的主張？** 記錄誤導、語意障礙、證據越界和有據內容的遺漏。

評估模式唯讀，交付有據學術評價。品味委員會由七位專家協作解讀全文，再由獨立主席統整。獲授權時才將主席的整合成果寫入新版本。L、Q、W 用於診斷，科學要求依 G 和實際證據判斷。 [語言診斷](skills/econ-paper-review/references/language-diagnostics.md) · [品味委員會](skills/econ-paper-review/references/zh-Hant/creative-committee.zh-Hant.md)

主席先在全新工作階段只讀鎖定稿件。協調者原樣保存初讀後，才在同一次執行中提交七方意見。主席先帶領聯合解讀，再開始撰寫。摘要就是核心論點面向讀者的表達，交代證據改變了甚麼經濟判斷以及為甚麼。六項指標的每個肯定判定都須附確切稿件版本、段落或句子位置及逐字核對的原文。重新立論保留凍結協議、檢驗規格及原確認性或事後探索性標籤。 [主席定論](skills/econ-paper-review/references/zh-Hant/creative-committee.zh-Hant.md#主席的完整定論)

創作由作者需求對接 Agent 整理並核對版本化指導文件，主席在第二輪讀取並記錄如何處理各項要求。唯讀學術解讀可在獨立閱讀後使用適用的作者背景。未形成寫作指導文件時，仍可完成獨立評估。 [作者指導文件](skills/econ-paper-review/references/zh-Hant/creative-committee.zh-Hant.md#作者指導文件)

每篇論文由獨立核心論點文件保存作者核准的確切版本。全文評估先獨立重建稿件的主張，然後比較核准版本。唯讀解讀可以交付證據支持的新觀點。要將它採為論文的正式核心論點，須提出確切文字和證據並取得作者核准。 [核心論點流程](skills/econ-paper-review/references/core-proposition.md)

已授權改稿時，主席先建立具版本的評審修訂意見，逐項記錄採納決定、改法及核對方式。撰稿者依該版本修改，並在新稿逐項記錄落點和核對結果。 [評審修訂意見流程](skills/econ-paper-review/references/revision-opinions.md)

摘要、核心論點與引言專家各自形成學術見解，選擇適合的語氣與論述方式。獨立初讀和學術抽象後，正式撰寫核心論點時讀一份完整、獲授權的 MK 範例，以及一份完整、適用的諾獎相關論點。無獲授權的 MK 範例時，用公開虛構的完整範例。評估意見可供參考。 [各自的學術判斷與文字風格](skills/econ-paper-review/references/zh-Hant/creative-committee.zh-Hant.md#各自的學術判斷與文字風格)

## 三層評估

| 層級 | 報告內容 |
| --- | --- |
| 通用科研評估 | 三院獨立定論及實質科學門檻 |
| 學科專項尺度 | 經外部案例校準並由議會與用戶核准的 0–5 分學科契合度 |
| 機構及評審場景 | 按學位委員會、期刊等具體要求逐項核查準備度 |

首個草案涵蓋俄羅斯 5.2.5 世界經濟學的國際貿易研究，另附 RUDN 評審場景資料。每一層的依據和結果獨立記錄。[學科校準指引](skills/econ-paper-review/references/zh-Hant/discipline-calibration.zh-Hant.md) · [5.2.5 草案](skills/econ-paper-review/references/profiles/world-economy-5.2.5.md)

## 審查內容

| 部分 | 內容 | 尺度 |
| --- | --- | --- |
| CP01–CP06 | 核心論點：立論、方法、證據、機制、邊界、價值 | 充分／部分／缺失 |
| A/N/V、D/E/C | 學術品質、知識增量、圖表及學位論文評估 | 現行作為定性參照，原權重供歷史評審復現 |
| G1–G5 | 硬性門檻 | PASS／FAIL／UNKNOWN |
| R0–R3 | 實際查核深度 | — |
| L02–L06 | 獨立語言與論證品質診斷 | 定性診斷。L04 按段落或論證單元評估。 |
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

公開方法版 1.6 採用現行 MK V2.5 語言診斷。MK V2.6 的創作流程由七位專家協作，再由獨立主席決定學術表達。鎖定的診斷分數按原版本重現。

中文原文見 `skills/econ-paper-review/references/zh-Hant/evaluation-framework.zh-Hant.md`；英文與中文不一致時，以中文為準。

授權：
- 程式、模板及 JSON 檔案採用 MIT 授權；
- 規則文字及說明文件採用 CC BY 4.0，引用時請註明「CPYMSU, Economics Research Evaluation Framework」。
