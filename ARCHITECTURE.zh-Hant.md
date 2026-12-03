# 架構與設計理由

[English](ARCHITECTURE.md) · [專案首頁](README.zh-Hant.md)

一篇經濟學論文的評審需要說清楚，作者如何從觀察資料或模型推導得到一個經濟學判斷。這套技能讓每項評審意見附上稿件版本、證據位置及它影響的推論，並保留作者對核心論點和稿件的決定權。 [技能入口](skills/econ-paper-review/SKILL.md)

## 經濟學插件與 Research Kingdom 如何配合

**經濟學插件負責領域判斷。** 專家追查誰在做選擇、知道什麼、受到哪些約束，以及一方的選擇如何改變其他人的選項。理論命題需交代模型成立條件。觀察差異、統計關聯及識別出的因果影響使用各自的證據。學科校準處理特定專業重視的貢獻，機構或期刊的要求則用於判斷該次送審的準備程度。 [經濟學推理](skills/econ-paper-review/references/economic-reasoning.md) · [學科校準](skills/econ-paper-review/references/discipline-calibration.md)

**Research Kingdom 提供完整數值評估的共同流程。** 學術評估院、學術品味院和科研成果院分別判斷證據、思想及表達、對既有知識的貢獻。經濟學插件自身可以完成定性評估、學科校準及委員會工作。要評估摘要能否傳達主要機制，或確認某一項結果能否支持因果主張，可以使用相應的定向流程。 [經濟學三院流程](skills/econ-paper-review/references/three-institutes.md) · [Research Kingdom 完整架構](https://github.com/CPYMSU/research-kingdom/blob/main/ARCHITECTURE.zh-Hant.md)

完整分數綁定主張及研究設計。即使研究同一個市場，均衡命題的證明與政策效果的估計，也各有其必要證據。必要證據缺失時，保留有證據支撐的較窄判斷，完整分數留空。文獻通常用來核對已知結論及新貢獻。另找一篇同類論文做完整的數字對照，需使用者提出並確認兩篇的評審紀錄可比。 [分數的適用範圍](skills/econ-paper-review/references/zh-Hant/evaluation-framework.zh-Hant.md#現行三院分數的適用範圍)

## 機構與 Agent 分工

### 全文評分共用的三院

```mermaid
flowchart TD
    C["同一版鎖定稿件、範圍及證據<br/>核心論點可為已核准、候選或缺失"]
    C --> A["學術評估院<br/>Prof. Dr. Edmund Lu · research_council"]
    C --> T["學術品味院<br/>Prof. Dr. Alexander Gu · research_creative_chair"]
    C --> O["科研成果院<br/>Prof. Dr. Benjamin Meng · research_quality_lead"]
    A -->|"封存定論"| R["聯席報告<br/>三院判斷與科學狀態"]
    T -->|"封存定論"| R
    O -->|"封存定論"| R
```

箭頭表示材料和報告的交接。三院對同一鎖定版本獨立工作。協調員在院長首讀時暫不交付核心論點檔案及佐證材料，首讀完成後才記錄交接，再由院長在各自的職責範圍內評分。圖中姓名為虛擬 AI 角色。 [人事名冊](skills/econ-paper-review/references/personnel-registry.json) · [評分與分派規則](skills/econ-paper-review/references/three-institutes.md)

### Claude Code 原生評審與校準角色

```mermaid
flowchart TD
    R["econ-paper-review"]
    R --> Q["指定範圍的唯讀評審"]
    Q --> E["證據與原創性<br/>Prof. Dr. Richard He · core-proposition-reviewer<br/>Prof. Dr. Julian Zhou · novelty-comparator"]
    Q --> F["圖表與學術表述<br/>Dr. Clara Lin · figure-reviewer<br/>Dr. Eleanor Ye · statement-auditor"]
    Q --> G["按需安排獨立讀者<br/>Dr. Sophie Tang · independent-reader"]
    R --> D["學科校準"]
    D --> P["Prof. Dr. Felix Han · research-discipline<br/>起草學科尺度"]
    P --> V["Prof. Dr. Edmund Lu · discipline-calibration-council<br/>獨立核查學科尺度"]
    V --> A["擁有者決定是否採用"]
    R --> H["重現已鎖定的歷史評審"]
    H --> J["Prof. Dr. Martin Wen · economic-judgment-committee<br/>Dr. Peter Cheng · final-manuscript-reviewer"]
```

協調員按當前證據與範圍選擇適用角色。Claude 插件的校準議會別名用於審查學科尺度。完整三院評分使用另行分派的 `research_council` 院長職責。 [原生 Agent 定義](agents/) · [技術別名與權限](skills/econ-paper-review/references/personnel-registry.json)

### Claude Code 品味委員會與修訂角色

```mermaid
flowchart TD
    M["鎖定稿件"]
    M --> C["Prof. Dr. Alexander Gu · creative-chair<br/>第一輪只讀稿件"]
    M --> S["七位專家各自解讀"]
    S --> P["論點及表達<br/>Prof. Dr. Theodore Xie · creative-core<br/>Prof. Dr. Elizabeth Song · creative-abstract<br/>Prof. Dr. Nicholas Xiao · creative-introduction"]
    S --> E["機制與證據<br/>Prof. Dr. Leonard Liang · creative-theory<br/>Prof. Dr. Felix He · creative-model<br/>Dr. Daniel Fang · creative-data"]
    S --> B["推論與意義<br/>Prof. Dr. Samuel Zhang · creative-conclusion"]
    A["作者"] --> L["Dr. Vivian Bai · author-requirements-liaison<br/>版本化的作者指導文件"]
    C --> H["同一位 Prof. Dr. Alexander Gu · creative-chair<br/>第二輪統整學術解讀"]
    P --> H
    E --> H
    B --> H
    L --> H
    A -->|"另行授權寫作"| V["經授權的修訂"]
    H --> J["唯讀學術定論"]
    H -->|"核准論點、指導文件及修訂意見"| V
    V --> W["Dr. Arthur Liu · narrative-writer 或適用的撰稿專家<br/>另存新稿"]
```

主席完成獨立首讀後，接收各專家原始回覆並作出唯讀學術定論。進入創作時，再採用對應的作者指導文件及修訂意見。作者確認核心論點的確切版本，並決定是否授權寫作。 [委員會繁中規則](skills/econ-paper-review/references/zh-Hant/creative-committee.zh-Hant.md) · [修訂記錄](skills/econ-paper-review/references/revision-opinions.md)

## 執行順序與交接

```mermaid
flowchart TD
    A["鎖定稿件版本與評審範圍"]
    B["登記核心論點狀態與證據"]
    C["獨立初讀並保存證據位置"]
    D["交付定向的唯讀報告"]
    E["三院對照原始文獻並各自封存判斷"]
    F["交付分數、適用平均、範圍、執行與科學狀態"]
    G["主席獨立研判後綜合專家解讀"]
    H["按作者授權記錄修訂決策"]
    I["另存並核驗新稿"]
    A --> B --> C
    C --> D
    C --> E --> F
    C --> G --> J["交付唯讀學術解讀"]
    G -->|核准論點及適用作者指導| H --> I
```

| 階段 | 負責人 | 讀入、交付與進入下一步的條件 |
| --- | --- | --- |
| 1. 確認研究範圍 | 協調者、作者 | 登記稿件版本、範圍、核心論點狀態及可查證資料。唯讀全文評估容許已核准、候選或缺失。採用正式論點及寫作時須有作者確認的確切版本。 |
| 2. 獨立重建論證 | 各專家、當值院長或主席 | 專家保存考察的原句、表格、假設、替代解釋及判斷。院長或主席先在新上下文單獨讀稿，留下初讀和執行記錄，之後才接收同行意見。看不到的資料逐項標示。 |
| 3. 評估經濟推論 | 經濟學領域與方法專家 | 核對資料形成方式、比較組、識別條件、模型假設及替代行為。說清楚哪項證據讓原推論成立，或只能支持較窄的解釋。定向評審在此交付附有定位的報告。 |
| 4. 形成三院判斷 | 三位院長 | 各自以最接近的原始研究和相關優秀原作比較，保留判斷、分歧及核驗深度。只有院長給出整體分數或 NE。三院先分別封存報告，再交換。三個有據數字須評估同一範圍才能平均。暫評須明示且不授品級。科學暫緩或未通過時，適用平均只供診斷。 |
| 5. 形成編修決定 | 主席、七位專家、作者需求對接者 | 主席在第二輪讀取專家原始解讀與證據。唯讀時給學術定論，創作時另按適用作者指導記錄各項要求的處置。若結論涉及核心論點的實質改動，保留舊版，將新文字及證據交作者確認。委員會可在此交付聯合解讀。 |
| 6. 修訂與驗證 | 作者、主席、獲授權的撰稿者 | 主席用具版本的修訂意見檔記錄採納決策、改法及驗證條件。撰稿者將採納事項逐項連到新稿的位置，核對證據、協議及原確認性或事後探索性分類的使用。 |

[核心論點記錄](skills/econ-paper-review/references/core-proposition.md) · [委員會工作流](skills/econ-paper-review/references/creative-committee.md) · [作者指導](skills/econ-paper-review/references/author-brief.md) · [評審修訂意見](skills/econ-paper-review/references/revision-opinions.md)

## 設計理由與實際效果

**避免不同版本的稿件混用同一結論。** 報告保存當時讀到的版本、核准論點與證據。作者修改樣本、正文或摘要後，可以依原有證據重現舊判斷，判定這次修改是否處理了原因。

**讓分歧可以定位。** 獨立初讀反映讀者實際如何理解一個版本。後續討論可釐清分歧來自識別假設、對市場機制的不同解釋，還是文章沒有說清楚原有證據。院長的三個分數跟著三份理由保存。

**讓評估意見能被執行和核對。** 評估指出特定推論和它的證據，不論作者採納哪項建議，修訂記錄都能說明誰採納、改到何處及如何驗證。作者可以要求委員會先交付學術解讀，再決定是否授權寫作。

**控制投入的時間和上下文。** 完整三院流程需要多次獨立閱讀和文獻對照，適合全文評估。單一因果主張、圖表或摘要可由相關專家做定向深查，保存同樣的來源定位與證據界線。這使增添角色所增加的工作，對得上作者當前要做的決定。

## 兩個示範

**定向評審。** 假設論文表 2 顯示領取補貼的企業平均就業較高，正文把它寫成補貼增加了就業。方法專家查補貼資格及選入計畫的差異。理論專家解釋融資約束與預期需求如何改變雇用決定。原創性專家對照最近的文獻。讀者可以據此確認先報告觀察到的差異，並識別需要什麼資料及設計才能估計政策效果。進入修稿後，主席可指明應修改的結果句、維持的表 2 和適合說明假設性機制的討論段，撰稿者再核對新稿相應位置。 [公開虛構案例](README.md#a-short-review-example)

**三院評分。** 假設三院給出 88、94、83，等權平均為 88.33。如果有實質證據問題列為 HOLD，88.33 是診斷分，正式品級暫緩。如果缺少所需證據使其中一院為 NE，報告保留另外兩院定論，綜合分維持未評。 [三院評分與狀態](skills/econ-paper-review/references/three-institutes.md)

## 角色指令與可執行工具

| 入口 | 實際用途 |
| --- | --- |
| [技能入口](skills/econ-paper-review/SKILL.md)與[角色指令](agents/) | 由支援獨立工作階段的宿主依任務調度專家。Claude Code 可載入插件角色，完整評分需另使用 Research Kingdom 的可攜角色與驗證器。 |
| [Research Kingdom 三院驗證程式](https://github.com/CPYMSU/research-kingdom/blob/v1.10.1/skills/research-kingdom/scripts/institute_review.py) | 準備評估計畫、封存各院報告、檢查記錄，再準備交換。 [可執行命令](https://github.com/CPYMSU/research-kingdom/blob/v1.10.1/skills/research-kingdom/references/three-institutes.md#record-and-verify-a-run) |
| [學科校準核對程式](skills/econ-paper-review/scripts/discipline_profile.py) | 檢查學科專項尺度及核准記錄，也可以比對兩次評審使用的尺度是否相同。 |
| [歷史加權評分程式](skills/econ-paper-review/scripts/score_review.py) | 使用原評估記錄及原量表，重現指定版本的歷史加權結果。 |

驗證器檢查已登記的檔案雜湊、角色、交接與分數狀態。實際分派、獨立工作階段及資料存取範圍仍由協調者確認。研究結論由專家按材料判斷。缺少所需宿主、角色或證據時，交付實際完成的閱讀與核驗，詳細說明未完成的項目。 [評估報告模板](skills/econ-paper-review/templates/report.md)
