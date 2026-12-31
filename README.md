# Economics Research Evaluation Framework

**What does your paper teach about how an economy runs?**

This plugin for Claude Code evaluates economics papers, theses and proposals. It holds each work against the greatest works of economics, filters out work that proves no system, and traces every claim to its evidence. It can also interpret a manuscript with a committee and help the author to revise it.

It is the economics edition of [Research Kingdom](https://github.com/CPYMSU/research-kingdom) 4.8.1 and carries an exact copy of that Skill, so one installation is enough.

[Install](#install) · [Architecture](ARCHITECTURE.md) · [繁體中文](README.zh-Hant.md) · [Changes](CHANGELOG.md)

Developed by Peiyuan Cai, an economics researcher at RUDN University. [Author and research](#author-and-research)

## From the phenomenon to the system

A study may begin with one shop, one product or one rule. Its data and its mathematics may be as particular as they need to be. It has to prove the system behind the case. The analysis shows what separate decisions do to a whole on which many people depend, such as a market, a country or the lasting state in which they live, and how prices, expectations, habits or rules then change the next decisions. The question, the main result, the explanation and the advice all rest on this proof. A result that touches a system on the way does not count, and neither does a wise last sentence.

Two tests decide. Let the object stand alone, and the argument has to fall. Take the object out of the widest claim, and the sentence still has to teach a stranger something.

| The paper says | When its object stands alone | Without its object | Verdict |
| --- | --- | --- | --- |
| "The subsidy raised employment by two percent and should be extended." | The question, the result and the advice still stand, because nobody asked what the other firms did. | A measure raised a number and should continue. | `PHENOMENON` |
| "It is not their intrinsic characteristics that trap people in poverty but their circumstances." | If what people own had no influence on the work that they can do, there would be no trap to find and no reason to give once and enough. | What holds people where they are lies in what surrounds them and not in what they are. | `SYSTEM` |

The first sentence is of a common kind and belongs to no particular paper. The second comes from [*Why Do People Stay Poor?*](https://doi.org/10.1093/qje/qjab045) by Balboni, Bandiera, Burgess, Ghatak and Heil, which begins with the gift of a cow. [Real papers](skills/econ-paper-review/research-kingdom/references/system-papers.md) show how such a proof is done.

A `PHENOMENON` can be careful, useful and worth publishing. It is filtered out all the same. The sum of its points for scholarly taste is divided by two, it receives no formal grade, and the first line of the report says so. The author learns which proof is missing, how the argument would have to be rebuilt and which real paper shows how it can be done. [The standard](skills/econ-paper-review/research-kingdom/references/system-thinking.md)

## First an editor asks whether it is worth reading

The editor writes the idea of the paper in one sentence without a country, a firm or a number, follows the argument step by step, and lays it beside [more than fifty core ideas](skills/econ-paper-review/research-kingdom/references/core-ideas.json) of economics and complex systems. A paper that only reports a phenomenon, whose steps do not fit, that never asks who judged and chose, or that teaches nothing once its cases are forgotten, has a Taste score of 0 and gets no review. A rejection takes two editors who read alone, and it quotes the exact place where the argument stops. [The Taste desk](skills/econ-paper-review/research-kingdom/references/taste-desk.md)

The editor answers [eight questions](skills/econ-paper-review/research-kingdom/references/taste-desk.md#the-eight-questions). Is there a real phenomenon, and where did it come from? Who decided, what did they know, and why did they choose as they did? How did their choices change the system, and how did the outcome change their next judgment? Do real data support this, and does it teach a general rule? **What the author did not study earns nothing, even when every reviewer can easily imagine it.**

## What remains when the cases are forgotten?

**A good work in economics lets its readers forget which cases it used and still remember how it taught them to understand the world.** Every paper, thesis and book has to do this. The editor covers all countries, firms, years and figures and reads what is left. When this is nothing, or only what a trained economist expected before, the author has to build the argument again.

This is the first of [seven audits](skills/econ-paper-review/research-kingdom/references/taste-desk.md#the-seven-audits). The others ask what each case is there for, how separate choices make the whole, how the whole changes the next choices, whether each chapter carries a later one, what only the whole work teaches, and whether the openings and endings alone tell the theory. In good writing [the theory leads and the example serves](skills/econ-paper-review/research-kingdom/references/theory-leads.md).

## How far does the paper go, and why does it stop there?

> We study the history that happened in order to understand why the histories that did not happen lost their chance, and to recognise the future that can still be changed today.

The editor reads with [five questions](skills/econ-paper-review/research-kingdom/references/research-levels.md#five-questions-to-read-with). Why is the world as it is today? How else could it have been? Who led it here, with what understanding and through which choices? At which moment were the other possibilities destroyed, and did people know it? Which futures are we destroying today through choices that seem sensible?

Then the editor finds out which of [twelve levels](skills/econ-paper-review/research-kingdom/references/research-levels.md) the paper contains, whether each grows out of the one before, where the chain ends and for which reason. The levels lead from what happened through causes and mechanisms to the people who judged and chose, from there to the order that nobody designed, and at last to the point of no return and the possibilities that were lost. A paper that ends before anybody judges or chooses goes no further.

[System dynamics](skills/econ-paper-review/research-kingdom/references/system-dynamics.md) shows how to find the force that moves an economy, the force that holds it, and the day on which a choice was gone. When a system always returns, the study shows which force protects this ability, and that can be just as deep a discovery. These pages are a standard of taste and a way of writing. Their terms stay out of the paper.

## Every reader gives an opinion and advice

A verdict or a number alone teaches the author nothing. The editor therefore always writes a [complete report](skills/econ-paper-review/research-kingdom/references/taste-desk.md#every-reading-ends-in-a-complete-report), whether the paper goes on or is rejected. It says what stands and where the thinking stopped. It names the next question, what would answer it, and what the author would learn if the explanation turned out to be wrong. Every level that is still missing gets a question of its own.

Each editor and each of the three institutes also gives an [opinion and advice of its own](skills/econ-paper-review/research-kingdom/references/independent-opinions.md), written before it sees the others. Every piece of advice names the passage, the reason, the change and the sign that it has been done. The opinions stand side by side and are never merged. A paper that the editors reject does not reach the institutes, and its author receives the report with the advice of both editors.

## From several papers to one thesis or book

Papers that are bound together one after another remain separate papers. The [long form](skills/econ-paper-review/research-kingdom/references/long-form.md) starts from the economy that they describe. It draws the whole system first and puts each study on the arrow that it carries, so that everybody sees which research is still missing.

Then every join is derived. The earlier finding leaves two explanations open, one question tells them apart, and the next study decides. Its answer changes how the earlier finding is read. At the end stands a proposition that no single study proves. **Someone who knows every paper must still learn something from the thesis.** Keynes's *General Theory* shows how a book states its own joins.

The Taste desk reads a thesis or a book as one work. It asks what each chapter carries, whether the joins are derived, and what only the whole proves. A stack of separate studies is no thesis, although each of them may be a good paper. Two pages show how laureates and their students did it: a [narrative atlas](skills/econ-paper-review/research-kingdom/references/narrative-atlas.md) of dissertations and books, and [joins in their authors' own words](skills/econ-paper-review/research-kingdom/references/author-joins.md).

A program compares every quotation with its source and writes a report. The report names the step to close first, what falls when a finding falls, and which sentences of the manuscript have to change. It cannot judge whether a step is true. That remains for the review.

## A bar that stands before anybody scores

The [benchmark of economics](skills/econ-paper-review/research-kingdom/references/benchmarks/economics.json) names works that changed what economists know or do, and the proof that the strictest of them demand. It is locked into the plan of a review, so nobody can move the bar afterwards.

**When no preset fits, agents build a benchmark first.** Two builders search alone and without knowing the paper. Every source is opened. A third agent then tries to bring every entry down, and only what survives becomes the bar. Until that is done every score stays provisional. [How a benchmark is built](skills/econ-paper-review/research-kingdom/references/benchmark.md)

## Three institutes, three questions

```mermaid
flowchart TD
    A["Locked manuscript and locked benchmark"]
    A --> S["Scientific Assessment<br/>How sure can a careful reader be that the claim is true?"]
    A --> T["Economic Thought and Scholarly Taste<br/>Does the reader understand better how the world runs?"]
    A --> R["Research Advancement<br/>What is known or possible now that was not before?"]
    S --> J["Report that opens with the verdict on the system"]
    T --> J
    R --> J
```

Nobody chooses a number. Each lead decides twenty statements about the paper with yes or no and quotes the passage that proves a yes. What nearly every paper can show earns two points, and what few works achieve earns eight, so scores spread from 0 to 100. A second reader answers the same statements alone. Beside the score each institute estimates how many of 100 comparable works this one will leave behind in ten years. [How the scores are counted](skills/econ-paper-review/research-kingdom/references/institute-scores.md) · [Economics in the assessment](skills/econ-paper-review/references/three-institutes.md)

## Install

In Claude Code:

```text
/plugin install econ-research-evaluation --marketplace CPYMSU/econ-research-evaluation
```

From a shell:

```sh
claude plugin install econ-research-evaluation --marketplace CPYMSU/econ-research-evaluation
```

**The Skill alone.** Copy `skills/econ-paper-review` into `~/.claude/skills` or a project's `.claude/skills`. Then run this command in the copied folder `econ-paper-review` to write its agents, once now and again after every update.

```sh
python scripts/shared_skill.py agents ~/.claude/agents/econ-paper-review
```

**Other tools.** For Codex, copy the same folder into the project's `.agents/skills`, or install it with the GitHub CLI.

```sh
gh skill install CPYMSU/econ-research-evaluation econ-paper-review --agent codex
```

## Use

Ask in plain words.

- "Evaluate paper.docx and tell me first whether it proves a system or explains its object only."
- "Which claims in the results section are causal, and what can the design establish?"
- "What is the core proposition of thesis.pdf?"
- "Let the Chair and the seven specialists interpret this manuscript."
- "This paper is about irrigation law. Build a benchmark for the field and then evaluate it."
- "Propose a rubric for a doctoral thesis in international trade and list the requirements of the committee separately."

You can also call the Skill directly with `/econ-research-evaluation:econ-paper-review path/to/paper.pdf`.

An evaluation is read-only. It changes nothing in the manuscript and starts no revision. A full assessment uses at least six agents, and the Skill says how many before it starts them.

## What you receive

| Request | Result |
| --- | --- |
| Evaluate a paper | The complete report of the editors, the opinions and advice of the three institutes, and a [report](skills/econ-paper-review/templates/report.md) with the verdict on the system, the claims with their evidence, three scores with their proof, the expected influence, and what would raise the work most |
| Check a claim or a section | Located findings, each with a reason and with what follows for the claim |
| Find or write the core proposition | One argument in [seven moves](skills/econ-paper-review/references/core-proposition.md), which only the author can approve |
| Interpret the manuscript | The judgment of the Chair with the readings of seven specialists |
| Revise | A separate new version, after the author has approved the proposition and the changes |

## What it checks

- **The kind of every claim.** Theory (T), description (D), association (A), identified effect (I) or unverified (U). An association never becomes a cause.
- **The mechanism.** Who decides, what do they know and want, what can they really choose, and how do others answer?
- **The evidence.** Five gates cover honesty and data, theory, the match of claim and evidence, compliance, and whether others can check the work. No score makes up for a gate that fails. The report states how deep the check really went, from R0 to R3.
- **The closest earlier work.** Novelty is what remains when the closest result has been put beneath the paper.
- **The words.** Sentences that say more or less than the evidence, and passages in which a reader gets lost.

What nobody has seen or verified stays open. It is never counted as zero and never as a pass.

## Repository

```text
.claude-plugin/              plugin and marketplace records
agents/                      31 agents, written by a program
skills/econ-paper-review/
  SKILL.md                   the entry page
  research-kingdom/          exact copy of the Research Kingdom Skill
  research-kingdom.json      its version, its commit and the SHA-256 of every file
  references/                what economics adds, and zh-Hant/ in Chinese
  agents/                    roles that exist only here
  templates/                 the report and the worksheets of earlier editions
  scripts/                   programs and their tests
  rubric.json                weights of earlier editions
```

`python skills/econ-paper-review/scripts/shared_skill.py check` compares the copy and the agents with their sources.

## Status and limits

- The standard is the author's own. It is stricter than the practice of most journals and is not the official standard of any university, committee or journal.
- Two Claude models read nineteen works alone and filtered out the same seven. They agreed on 94 percent of the statements on taste and on 92 percent of the others. Models of other companies have not been tested.
- AI reviewers make mistakes. Read the quoted passage and the reason before you accept a judgment.
- Weighted scores of earlier editions stay on their own scale and can be [replayed](skills/econ-paper-review/SKILL.md#historical-replay). They cannot be compared with current ones.

## Author and research

**Peiyuan Cai** is the author and maintainer. His academic affiliation is the Department of Economic and Mathematical Modeling, Faculty of Economics, RUDN University. [RUDN department information](https://eng.rudn.ru/science/conferences/international-competition-of-student-project-management-quotskyrocket-projectquot) · [RUDN affiliation in the journal record](https://1economic.ru/lib/127434)

His research goal is to build a **mathematical bridge from micro to macro**. How do firms' decisions about prices, production and trading partners add up to changes in inflation, industry output and trade? Which of those mechanisms can we infer from aggregate data, and which require observations at the level of firms or products?

- **Production and trade diversion.** A two-market model explains how a supplier can fill an additional export order by expanding output or redirecting existing sales. Spare capacity, supply elasticity and the demand of other buyers determine the balance. [Market size and industrial significance](https://1economic.ru/lib/127433)
- **Shock size and duration.** In a co-authored preprint, an event-window approach and a volatility model distinguish the size of market shocks from how long they last. [Differentiated crisis transmission in sanctioned markets](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5943490)

## Licence

- **Code** (scripts, templates, JSON files): MIT. See [LICENSE](LICENSE).
- **Rule text and documentation** (Markdown files): CC BY 4.0. See [LICENSE-docs.md](LICENSE-docs.md). Credit: "CPYMSU, Economics Research Evaluation Framework".
- **The copy of Research Kingdom**: MIT. See [its licence](skills/econ-paper-review/research-kingdom/LICENSE).

## Citation

Cai, Peiyuan (CPYMSU). (2026). *Economics Research Evaluation Framework*, version 4.8.1.

https://github.com/CPYMSU/econ-research-evaluation
