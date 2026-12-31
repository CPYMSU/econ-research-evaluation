# 經濟學研究評估體系

**您的論文讓人對經濟怎樣運行多懂了什麼？**

這個 Claude Code 插件評估經濟學論文、學位論文和研究計劃。它把每一篇作品與經濟學最偉大的作品放在一起，過濾掉沒有證明系統的論文，並把每一項主張追查到證據。它也可以召集委員會解讀稿件，幫助作者修改。

它是 [Research Kingdom](https://github.com/CPYMSU/research-kingdom) 4.8.1 的經濟學版，自帶那套 Skill 的完整副本，所以只需要安裝一次。

[安裝](#安裝) · [架構說明](ARCHITECTURE.zh-Hant.md) · [English](README.md) · [更新記錄](CHANGELOG.md)

作者是俄羅斯人民友誼大學（RUDN）的經濟學研究者 Peiyuan Cai。[作者與研究](#作者與研究)

## 從現象到系統

研究可以從一家商店、一種產品或一條規則開始，數據和數學也可以很具體。它必須證明背後的系統：分析要顯示，許多人各自的決定怎樣改變一個大家都依賴的整體，例如一個市場、一個國家，或他們長期所處的狀態，價格、預期、習慣或規則又怎樣反過來改變他們接下來的決定。問題、主要結果、解釋和建議都要建立在這個證明上。某個結果碰到了系統不算，結尾補一句漂亮話也不算。

檢驗有兩個。先假設研究對象單獨存在，論證應當站不住。再把研究對象從最寬的那句主張裡拿掉，剩下的話仍要讓外行人學到東西。

| 論文說 | 假設研究對象單獨存在 | 拿掉研究對象之後 | 判定 |
| --- | --- | --- | --- |
| 「補貼使就業增加了百分之二，應當繼續實行。」 | 問題、結果和建議照樣站得住，因為沒有人問其他企業做了什麼。 | 某項措施提高了某個數字，應當繼續。 | `PHENOMENON` |
| 「把人困在貧窮裡的不是他們自身的特質，而是他們的處境。」 | 如果擁有什麼並不影響能做什麼工作，就沒有陷阱可找，也沒有理由一次給足。 | 把人留在原地的，是周圍的條件，不是人本身。 | `SYSTEM` |

第一句是常見的寫法，不屬於任何一篇具體的論文。第二句譯自 Balboni、Bandiera、Burgess、Ghatak 和 Heil 的 [*Why Do People Stay Poor?*](https://doi.org/10.1093/qje/qjab045)，這項研究從送出一頭牛開始。這種證明怎樣做，見[真實的論文](skills/econ-paper-review/research-kingdom/references/system-papers.md)。

判為 `PHENOMENON` 的論文可以做得很仔細，也可以有用，值得發表。它仍然會被過濾掉：學術品味的總和除以二，不給正式等級，報告第一句就說明這一點。作者會知道缺少哪一項證明、論證要怎樣重建，以及哪一篇真實的論文示範了做法。[標準、基準與分數](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md)

## 評審之前，先問值不值得看

編輯先把論文的想法寫成一句不帶國名、公司名和數字的話，逐步檢查論證，再與經濟學和複雜系統的[五十多個核心觀點](skills/econ-paper-review/research-kingdom/references/core-ideas.json)對照。只說現象、前後步驟接不上、從不追問誰作了判斷和選擇，或者忘記案例之後什麼也沒教會讀者的論文，品味院直接給 0 分，不再評審。退稿須由兩位編輯各自獨立得出同一理由，並引用原文指出論證斷在哪裡。[初審規則](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md#評審之前先問值不值得看)

編輯要回答八個問題：有沒有真實的現象，它從哪裡來；是誰作的決定，他們當時知道什麼，為什麼這樣選擇；這些選擇怎樣改變系統，結果又怎樣影響後來的判斷；有沒有真實數據支持，能不能得出一般規律。**作者沒有研究的內容，即使評審能夠輕易想像出來，也不給分。**

## 忘記案例之後，還留下什麼

**一部好的經濟學著作，應當讓讀者在忘記作者使用了哪些案例之後，仍然記得作者教會了他怎樣理解這個世界。** 論文、學位論文和著作都必須做到。編輯會遮住所有國名、企業、年份和數字，只讀剩下的文字。如果什麼也沒有留下，或者只剩受過訓練的經濟學者早已料到的道理，作者就需要重新構建立論。

這是[七項審查](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md#七項審查)中的第一項。其餘六項會問：每個案例為什麼而來，各自的選擇怎樣形成整體，整體又怎樣改變後來的選擇，每一章是否支撐後面的推論，整部作品教會了讀者什麼單項研究沒有的東西，以及單讀開頭和結尾能不能重建理論。寫作時應當[理論帶路，例子服務](skills/econ-paper-review/research-kingdom/references/theory-leads.md)。

## 論文走到了哪一層，又為什麼停在那裡

> 研究已經發生的歷史，是為了理解那些沒有發生的歷史為什麼失去了發生的可能，並由此認識今天仍然可以被改變的未來。

編輯帶著五個問題去讀：

1. **世界為什麼是今天這個樣子？**
2. **世界原本還可以是什麼樣子？**
3. **是誰在什麼認知與約束下，通過哪些選擇，使世界走向了今天？**
4. **在什麼時刻，其他可能性被消滅了？當時的人們是否知道自己正在消滅這些可能性？**
5. **今天的我們，正在通過哪些看似合理的選擇，消滅哪些尚未被自己意識到的未來？**

接著確定論文包含[十二個研究層次](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md#十二個研究層次)中的哪幾層，各層是不是一層一層地遞進，最後停在哪一層，原因是什麼，然後才作出決定。還沒有走到人的判斷與選擇就停下來的論文，不再評審。

這些是評判品味的標準，也是寫作的思路，相關名稱不必出現在論文裡。如果系統始終能夠恢復，說清楚是哪種力量保護了這種能力，同樣可以是非常深刻的發現。

## 每位評審都給出意見和建議

只有結論或分數，作者什麼也學不到。因此不論送審還是退稿，編輯都要寫出[完整的報告](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md#完整的編輯報告)：哪些部分站得住，思考停在哪裡，下一個問題是什麼，用什麼來回答，以及如果解釋是錯的，作者能從中學到什麼。每一個還沒有到達的層次，都有一個專門問這篇論文的問題。

每位編輯和三個學院還要給出自己的審閱意見和獨立的修改建議，並且在看到別人的意見之前就寫好。每條建議都指明原文位置、理由、怎樣修改，以及做到什麼程度才算完成。各份意見並排交給作者，不合併。被編輯退稿的論文不進入學院，作者收到的是報告和兩位編輯的建議。

## 怎樣把幾篇論文寫成一部作品

幾篇論文一篇接一篇放在一起，仍然只是幾篇論文。[學位論文與著作模式](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md#學位論文與學術著作)從它們共同描述的經濟開始：先畫出整個系統，再把每項研究放到它所支撐的箭頭上，還缺哪些研究就一目了然。

接著逐一推導每次連接。前一項發現留下兩種都說得通的解釋，用一個問題把它們分開，再由後一項研究作出判斷；它的答案又改變讀者對前一項發現的理解。最後要得到一個任何單篇都沒有證明的命題。**讀過每一篇論文的人，也必須從學位論文裡學到新的東西。** Keynes 的《通論》示範了一本書怎樣交代自己的連接。

編輯會把學位論文或著作當成一部作品來讀：每一章支撐什麼，章與章之間是不是推導出來的，哪些認識只有整體才能證明。把幾項獨立研究放在一起，還不是一部學位論文，雖然其中每一項都可能是好論文。諾貝爾獎得主和他們的學生怎樣寫，可以看[學位論文與著作的敘事基準庫](skills/econ-paper-review/research-kingdom/references/narrative-atlas.md)和[作者自己寫下的銜接句](skills/econ-paper-review/research-kingdom/references/author-joins.md)。

程式會把每段引文與原文核對，並寫出報告：最先要補哪一步，某項發現被推翻時哪些結論隨之失效，書稿裡哪些句子必須修改。每一步是否為真，程式判斷不了，仍由評審判斷。

## 評分之前，基準已經定好

[經濟學基準](skills/econ-paper-review/research-kingdom/references/benchmarks/economics.json)列出改變了經濟學認識或做法的作品，也列出最嚴格的經濟學者要求什麼證明。評審開始前，它就鎖進計畫，之後誰都不能改動。

**沒有合適的基準時，先由 Agent 建立一份。** 兩位建立者各自查找，互不知道對方的結果，也不知道要評的是哪一篇論文。每個來源都要打開核對，再由第三位 Agent 想辦法推翻每一條，經得起的才留下。基準完成之前，所有分數都只算暫評。[怎樣建立基準](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md#用什麼作基準)

## 三個院，三個問題

```mermaid
flowchart TD
    A["鎖定的稿件和鎖定的基準"]
    A --> S["科學評估院<br/>仔細的讀者有多大把握相信主張是真的？"]
    A --> T["經濟思想與學術品味院<br/>讀者是不是更明白世界怎樣運行？"]
    A --> R["科研成果院<br/>現在知道或做到了什麼以前沒有的？"]
    S --> J["報告，第一句說明論文有沒有證明系統"]
    T --> J
    R --> J
```

沒有人直接選一個分數。每位院長判斷二十個關於論文的陳述，成立就必須引用原文證明。幾乎每篇論文都做得到的值 2 分，很少作品做得到的值 8 分，所以分數可以從 0 分散到 100 分。另一位讀者獨立判斷同一批陳述。除了分數，每個院還要估計，十年後這篇論文會超過 100 篇同類論文中的幾篇。[分數怎樣得來](skills/econ-paper-review/references/zh-Hant/system-and-benchmark.zh-Hant.md#分數怎樣得來)

## 安裝

在 Claude Code 對話中輸入：

```text
/plugin install econ-research-evaluation --marketplace CPYMSU/econ-research-evaluation
```

或者在終端機執行：

```sh
claude plugin install econ-research-evaluation --marketplace CPYMSU/econ-research-evaluation
```

**只安裝 Skill。** 把 `skills/econ-paper-review` 複製到 `~/.claude/skills` 或專案的 `.claude/skills`，然後在複製好的 `econ-paper-review` 資料夾裡執行下面的命令，寫入一次 Agent。以後每次更新也要重寫。

```sh
python scripts/shared_skill.py agents ~/.claude/agents/econ-paper-review
```

**其他工具。** 使用 Codex 時，把同一個資料夾複製到專案的 `.agents/skills`，或者用 GitHub CLI 安裝。

```sh
gh skill install CPYMSU/econ-research-evaluation econ-paper-review --agent codex
```

## 使用

直接說要做什麼。

- 「評估 paper.docx，先告訴我它有沒有證明一個系統，還是只解釋了自己的對象。」
- 「結果一節裡哪些主張是因果主張？研究設計能證明什麼？」
- 「thesis.pdf 的核心論點是什麼？」
- 「請主席和七位專家一起解讀這篇稿件。」
- 「這篇論文研究灌溉法。先為這個領域建立基準，再評估它。」
- 「為國際貿易博士論文建立學科評分表，並單獨列出答辯委員會的要求。」

也可以直接調用技能：`/econ-research-evaluation:econ-paper-review 路徑`。

評估只讀不改，不會動稿件，也不會開始修訂。完整評估至少使用六個 Agent，開始之前會先告訴您數量。

## 您會收到什麼

| 要求 | 結果 |
| --- | --- |
| 評估一篇論文 | 完整的編輯報告、三個學院的意見和建議，以及[評審報告](skills/econ-paper-review/templates/report.md)：有沒有證明系統、各項主張和證據、三個分數和理由、預期影響力，以及最能提升這篇論文的改動 |
| 檢查一項主張或一節 | 有位置、有理由的意見，並說明它對主張意味著什麼 |
| 找出或撰寫核心論點 | [七步](skills/econ-paper-review/references/core-proposition.md)連成的一個論證，只有作者可以核准 |
| 解讀稿件 | 主席的定論和七位專家的解讀 |
| 修訂 | 作者核准論點和改動之後，另存一份新稿 |

## 檢查什麼

- **每項主張屬於哪一種。** T 是理論，D 是描述，A 是統計關聯，I 是已識別的因果效應，U 是尚未驗證。關聯不會因為說法改變就成為原因。
- **機制。** 誰在作決定，知道什麼，想要什麼，真正能選什麼，別人又怎樣應對？
- **證據。** 五道門檻檢查誠信與資料、理論、主張與證據是否相符、合規，以及別人能否核驗。門檻不通過，分數再高也不能抵消。報告會寫明實際查到多深，從 R0 到 R3。
- **最接近的前人研究。** 把最接近的結果墊在論文下面，剩下的才是新意。
- **文字。** 說得比證據多或少的句子，以及讓讀者看不懂的段落。

沒有看到或沒有驗證的，一律保持未定，不當作零分，也不當作通過。

## 目前的狀態與限制

- 這套標準是作者自己定的，比大多數期刊的實際做法更嚴，不是任何大學、學位委員會或期刊的官方標準。
- 兩個 Claude 模型各自讀了十九篇作品，過濾掉的七篇完全相同。它們對品味的陳述有 94% 判得一樣，對其他陳述有 92% 判得一樣。其他公司的模型還沒有測試過。
- AI 評審會出錯。接受一項判斷之前，請先看它引用的原文和理由。
- 舊版的加權分數留在自己的尺度上，可以[按原規則重現](skills/econ-paper-review/SKILL.md#historical-replay)，不能與現在的分數比較。舊版規則的中文正本是[評估框架](skills/econ-paper-review/references/zh-Hant/evaluation-framework.zh-Hant.md)，中英文不一致時以中文為準。

## 作者與研究

**Peiyuan Cai** 是本項目的作者和維護者，學術單位是俄羅斯人民友誼大學經濟系經濟與數學建模教研室。[RUDN 教研室資料](https://eng.rudn.ru/science/conferences/international-competition-of-student-project-management-quotskyrocket-projectquot) · [期刊記錄中的單位](https://1economic.ru/lib/127434)

作者的研究目標是建立**從微觀到宏觀的數學橋樑**：企業關於價格、生產和貿易夥伴的決定，怎樣加總成通脹、產業產出和貿易的變化？

## 授權

- 程式、模板和 JSON 檔案採用 MIT 授權，見 [LICENSE](LICENSE)。
- 規則文字和說明文件採用 CC BY 4.0，見 [LICENSE-docs.md](LICENSE-docs.md)。引用時請註明「CPYMSU, Economics Research Evaluation Framework」。
- Research Kingdom 副本採用 MIT 授權，見[它的授權文件](skills/econ-paper-review/research-kingdom/LICENSE)。
