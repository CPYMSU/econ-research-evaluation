# 架構與設計理由

[English](ARCHITECTURE.md) · [項目首頁](README.zh-Hant.md)

一份評審應當讓作者能從每一項判斷走回支持它的那段原文，並且首先說明論文有沒有讓人更明白經濟怎樣運行。本頁解釋插件的各個部分怎樣為這兩個目的服務。

## 兩層結構

| 層 | 內容 | 位置 |
| --- | --- | --- |
| **Research Kingdom** | 適用於所有學科的規則、程式和記錄，包括系統標準、基準、三院、分數、委員會、回覆審稿人和修訂 | [`research-kingdom/`](skills/econ-paper-review/research-kingdom/ENTRY.md)，完整副本 |
| **經濟學** | 經濟學者還要多問的問題，包括核心論點的七步、主張類型表、每個角色的經濟學要求、專業校準，以及本框架的舊版 | [`references/`](skills/econ-paper-review/references/three-institutes.md) |

經濟學這一層可以要求得更多，不能要求得更少。兩層放在同一個資料夾裡，所以評審不需要另外安裝，也不需要連網。

**副本不會走樣。** [`research-kingdom.json`](skills/econ-paper-review/research-kingdom.json) 記錄版本、提交編號和每個文件的 SHA-256。[`shared_skill.py`](skills/econ-paper-review/scripts/shared_skill.py) 只從已提交的版本取副本，不會取走還沒完成的改動，有一個文件不同就會停下來。同一支程式把 Research Kingdom 的每個角色與它的[經濟學要求](skills/econ-paper-review/references/economics-roles.md)合在一起，寫成 Agent 文件，所以沒有任何角色需要在兩個地方維護。副本的入口頁叫做 `ENTRY.md`，因為一個 Skill 文件夾只能有一個 `SKILL.md`，否則 Codex 會把 Research Kingdom 列出兩次。

## 完整評估怎樣進行

```mermaid
flowchart TD
    L["鎖定稿件、範圍和主張類型"]
    L --> K{"品味院初審<br/>值不值得看下去？"}
    K -->|兩位編輯都退稿| Z["品味 0 分，不再評審<br/>指出論證斷在哪裡"]
    K -->|送審| B{"有沒有適合這個領域的基準？"}
    B -->|有| P["鎖進計畫"]
    B -->|沒有| N["兩位建立者各自查找<br/>第三位逐條反駁"]
    N --> P
    P --> F["三位院長各自只讀稿件"]
    F --> S["專家各自回答一個問題"]
    S --> D["每位院長引用原文，判斷二十個陳述"]
    D --> R["另一位讀者獨立判斷同一批陳述"]
    R --> E["封存的判斷一起打開"]
    E --> V{"論文有沒有證明系統？"}
    V -->|有| G["報告給出分數、影響力和等級"]
    V -->|沒有| H["報告第一句寫明 PHENOMENON<br/>品味總和除以二，不給正式等級"]
```

| 設計 | 它防止什麼錯誤 |
| --- | --- |
| **評審之前先由編輯初審，退稿須兩位編輯同意。** | 評審一篇沒有想法的論文很費力，最後只剩細節上的意見。只有一位編輯時，又可能錯過新的想法。 |
| **先問有沒有證明系統，而且單獨設一道門檻。** | 聯立方程、許多變量，再加上題目裡的「機理」，看上去很像深刻的研究。與其他項目加在一起時，就看不出一件事：假如研究對象單獨存在，整篇論證照樣站得住。 |
| **第一次閱讀之前就鎖定基準。** | 沒有固定基準的評審，會拿論文與平時常見的稿件比較，然後覺得不錯。 |
| **缺少基準時由 Agent 建立，而且不讓它們知道是哪篇論文。** | 看著論文定出來的標準，往往正好適合這篇論文。 |
| **第一次閱讀只看稿件。** | 已經看過結論的人，會去找同意它的理由。 |
| **分數由需要引用原文的陳述加總得出。** | 隨意選的分數會往中間靠，寫得工整但沒有思想的論文也能拿到 80 分。 |
| **另一位讀者獨立作答。** | 一位讀者的習慣會被當成論文的特點。 |
| **三個分數分開，科學狀態單獨列出。** | 精彩的想法會掩蓋薄弱的證據，仔細的證據也會掩蓋缺少的想法。 |
| **評估和寫作分別授權。** | 為了讓審稿人滿意而作的修改，可能刪掉沒有通過的檢驗，也可能改變作者的論點。 |

## Agent 分工

```mermaid
flowchart TD
    A["科學評估院<br/>Prof. Dr. Edmund Lu · research-council"]
    A --> A1["core-proposition-reviewer · research-question<br/>research-methods · research-evidence<br/>novelty-comparator · figure-reviewer<br/>statement-auditor · independent-reader<br/>research-publication · research-discipline"]
    T["經濟思想與學術品味院<br/>Prof. Dr. Alexander Gu · creative-chair"]
    T --> T1["creative-core · creative-abstract<br/>creative-introduction · creative-theory<br/>creative-model · creative-data<br/>creative-conclusion"]
    R["科研成果院<br/>Prof. Dr. Benjamin Meng · research-quality-lead"]
    R --> R1["research-quality-index<br/>research-quality-findings<br/>research-quality-literature<br/>research-quality-concepts<br/>research-quality-synthesis"]
```

`author-requirements-liaison` 和 `narrative-writer` 用於獲授權的寫作，`research-journal-strategy` 用於已選定的期刊，`discipline-calibration-council` 核查評分表並反駁新建的基準，`economic-judgment-committee` 和 `final-manuscript-reviewer` 只用於歷史評審。圖中的姓名是虛構的 AI 身份。

每個 Agent 都帶有自己角色的全文、經濟學要求和通往規則的最短路徑。它們看不到使用者的個人筆記，因為每個文件都設定了 `omitClaudeMd: true`。除了 `narrative-writer` 和 `statement-auditor`，其他 Agent 都只負責報告，`independent-reader` 不能上網。[角色與名稱](skills/econ-paper-review/references/three-institutes.md#the-agents) · [在 Claude Code 裡怎樣運行](skills/econ-paper-review/research-kingdom/references/claude-code.md)

## 解讀與修訂

```mermaid
flowchart TD
    M["鎖定的稿件"]
    M --> C["creative-chair 獨自閱讀"]
    M --> S["七位專家各自閱讀"]
    C --> J["同一位主席讀過各方意見後繼續"]
    S --> J
    J --> I["交給作者的定論，只讀不改"]
    I --> A{"作者是否核准<br/>論點和改動？"}
    A -->|是| W["narrative-writer 另寫一份新稿"]
    W --> K["沒有參與修改的人核對最終稿"]
```

核心論點屬於作者。委員會可以提出更有力的論點，但必須拿出證據。修訂之前，主席寫下每一項決定、理由、位置和核對方法。批評意見要當作一份論證來讀：核實有錯，或者有相反的證據，才改主張，不能因為審稿人施壓就改。[委員會](skills/econ-paper-review/references/zh-Hant/creative-committee.zh-Hant.md) · [修訂前的決定](skills/econ-paper-review/research-kingdom/references/revision-opinions.md) · [核心論點](skills/econ-paper-review/references/core-proposition.md)

## 任務入口

| 研究者的要求 | 怎樣處理 |
| --- | --- |
| 「我的設計能支持這個因果主張嗎？」 | [局部評審](skills/econ-paper-review/SKILL.md#scoped-review)交回這項主張、它的位置，以及設計能支持的最強說法。 |
| 「評估整篇論文。」 | [三院](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md)以經濟學基準評估。 |
| 「我的論文研究醫院法。」 | 先由 Agent 為那個領域建立基準。 |
| 「幫我們把機制說清楚。」 | 委員會解讀論文，作者核准後另寫新稿。 |
| 「按我的學位委員會評審這篇論文。」 | [學科校準](skills/econ-paper-review/references/zh-Hant/discipline-calibration.zh-Hant.md)把學科規則和機構要求與科學判斷分開。 |

**虛構的例子。** 一篇論文比較得到招工補貼和沒有得到補貼的企業，並建議擴大補貼。方法專家發現，得到補貼的企業本來就增長得更快。理論專家問，新員工是從哪裡來的。創新專家找到一篇追蹤工人換工作的研究。主席先假設得到補貼的企業單獨存在，發現問題、結果和建議照樣站得住，再把補貼和國家從最後一句裡拿掉，剩下的話讓人學不到任何東西。報告第一句寫明 `PHENOMENON`，並告訴作者，缺少的是其他企業的應對，而作者自己的登記資料裡已經有每位工人的前一個雇主。

## 運行與核驗

| 入口 | 作用 |
| --- | --- |
| [`SKILL.md`](skills/econ-paper-review/SKILL.md) | 選擇模式，並引到任務需要的規則 |
| [`institute_review.py`](skills/econ-paper-review/research-kingdom/scripts/institute_review.py) | 寫計畫、封存閱讀、執行系統門檻並核對聯合記錄 |
| [`taste_desk.py`](skills/econ-paper-review/research-kingdom/scripts/taste_desk.py) | 列出核心觀點，為初審鎖定稿件，並核對退稿引用的每一段原文 |
| [`benchmark.py`](skills/econ-paper-review/research-kingdom/scripts/benchmark.py) | 列出基準、為建立者寫任務說明並指出缺項 |
| [`shared_skill.py`](skills/econ-paper-review/scripts/shared_skill.py) | 取副本、寫 Agent 文件並核對兩者 |
| [`discipline_profile.py`](skills/econ-paper-review/scripts/discipline_profile.py) | 核對學科評分表和核准記錄 |
| [`score_review.py`](skills/econ-paper-review/scripts/score_review.py) | 重現舊版的加權工作表 |

程式只能檢查記錄是否完整、有沒有被改動。它看不出 Agent 是不是真的讀過論文，也看不出一個想法是不是偉大。協調者如實記錄實際運行的情況，讀者打開引用的原文核對。完整評估需要多次閱讀，只想弄清一個小問題時，請用局部評審。
