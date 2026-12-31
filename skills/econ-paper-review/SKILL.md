---
name: econ-paper-review
description: Evaluate economics papers, theses and proposals against the greatest works of economics, filter out work that proves no system, and trace every claim to its evidence. Also interpret a manuscript with a committee, reconstruct its core proposition, calibrate a specialty or venue, and draft or revise with the author's authority. Use for 經濟學論文評估、審稿、打分、核心論點、學術品味、學科校準、論文修訂.
license: MIT for scripts and templates; CC BY 4.0 for the rule text
metadata:
  version: "4.8.1"
  author: "Peiyuan Cai (CPYMSU)"
  based-on: "Research Kingdom 4.8.1"
---

# Economics paper review

This is the economics edition of [Research Kingdom](https://github.com/CPYMSU/research-kingdom). The folder `research-kingdom` holds an exact copy of that Skill, and [research-kingdom.json](research-kingdom.json) names its version. **Read [its entry page](research-kingdom/ENTRY.md) first and follow its order of work.** The pages in `references` add what economics asks for, and never ask for less than the general rules.

## What economics asks first

**What does this work teach about how an economy runs?** It may begin with one shop, product or rule, with data and mathematics as particular as they need to be. It has to prove the [system](research-kingdom/references/system-thinking.md) behind the case, in its analysis and in every step of its argument. The proof shows what separate decisions do to a whole on which many people depend, and how prices, expectations, habits or rules then change the next decisions. [Real papers](research-kingdom/references/system-papers.md) show how it is done.

A careful estimate with policy advice is the commonest work that stops short of this. Its verdict is `PHENOMENON`, its Taste sum is divided by two, and it receives no formal grade. A table or a last sentence that touches the system changes nothing. A small topic is no fault. Akerlof wrote about used cars. **Readers forget the cases.** What [remains](research-kingdom/references/taste-desk.md#the-seven-audits) must teach how an economy runs.

**Taste comes first.** Economics asks why sensible decisions end in something that nobody expected. A list of companies, plants and percentages is a market survey. A fact earns its place when it decides between two explanations. [How to tell them apart](research-kingdom/references/taste-first.md)

**Facts and judgments drive each other.** Prices, quantities and rules are facts. What buyers, firms and governments took to be true is a judgment, and it needs evidence of its own. [Phenomena and judgment](research-kingdom/references/phenomena-and-judgment.md) leads from one to the other. [System dynamics](research-kingdom/references/system-dynamics.md) finds the force that moves an economy and the point from which it no longer returns. Never supply what the author did not study.

**The bar is the best that economics has done.** The benchmark [economics](research-kingdom/references/benchmarks/economics.json) holds these works and the proof that the strictest economists ask for. A work from a field that this list does not cover first gets a [benchmark that agents build](research-kingdom/references/benchmark.md#build-one-when-none-fits) and that is just as high.

## Choose the mode

| Request | What to do |
| --- | --- |
| Evaluate or score a paper, a thesis or a revised version | First the [Taste desk](references/three-institutes.md#first-the-taste-desk), where two editors can reject a work with 0. Then the [three institutes](references/three-institutes.md), read-only. Every editor and institute gives an [opinion and its own advice](research-kingdom/references/independent-opinions.md). This is the default. |
| Look at one section, claim or figure, or give no scores | [Scoped review](#scoped-review), read-only |
| Find or write the core proposition | [Seven moves for economics](references/core-proposition.md) |
| Interpret a manuscript together | [Chair and seven specialists](research-kingdom/references/creative-committee.md), read-only |
| Join several studies into a thesis or a book | [The long form](research-kingdom/references/long-form.md). [Theory leads](research-kingdom/references/theory-leads.md), every join is derived |
| Draft or revise | [Writing work](research-kingdom/references/writing-work.md), with the author's authority and an approved proposition |
| Calibrate a specialty, a degree or a venue | [Discipline calibration](references/discipline-calibration.md) |
| Anything else, such as a reply to reviewers, readiness, a journal or a mind map | The matching route of the [entry page](research-kingdom/ENTRY.md#choose-the-mode) |
| Repeat a locked older review | [Historical replay](#historical-replay) |

A request to evaluate gives no right to edit. A request to write starts the writing route and no other. Stop when the requested result is delivered.

## Agents

The plugin brings an agent for every role. In Claude Code its name begins with `econ-research-evaluation:`. See [how to run them](research-kingdom/references/claude-code.md) and [who takes which role](references/three-institutes.md#the-agents). Each agent follows the full text of its role and the [economics part](references/economics-roles.md).

With this Skill installed alone, write the agents after every update.

```sh
python scripts/shared_skill.py agents ~/.claude/agents/econ-paper-review
```

Give each agent only the sources that its step allows. Say first how many agents you will start.

## Scoped review

1. **Lock** the version, its SHA-256, the scope and the evidence that may be used. Record the core proposition as approved, candidate or absent. None of these states changes a judgment.
2. **Read first, share later.** Each specialist reads alone. `core-proposition-reviewer` reconstructs the argument and says whether it proves a system, `novelty-comparator` finds the closest work, `figure-reviewer` looks at the rendered displays, and `statement-auditor` checks sentences with the [language diagnostics](references/language-diagnostics.md).
3. **Every finding has a place, a reason and a consequence.** Name the evidence that the claim cannot do without. A method that the claim does not need earns nothing. Missing evidence for the central claim leaves a full score open.
4. **Report** with the [template](templates/report.md). The first line says whether the work proves a system or explains its object only. Specialists give no scores.

## Economics in every mode

- **Say what kind of claim it is:** theory, description, association, identified effect or unverified. The [table of claims](references/three-institutes.md#set-the-basis-for-comparison) shows what each kind needs.
- **Trace the mechanism through people.** Who decides, what do they know and expect, what can they really choose, and how does their choice change what others can do? [Economic reasoning](research-kingdom/references/economic-reasoning.md)
- **Follow the convention on numbers.** For an abstract without numbers, give the direction, comparison and scope in words and keep the quantities for the body.
- **Never defend, always explain.** State a condition once beside the claim that it changes, and say what follows from it. Keep results that went the other way.

## Historical replay

Method edition 1.6 and earlier locked reviews keep their rules, weights and results. The [framework](references/framework.md) and the pages on [language](references/language-audit-L.md), [statements](references/statement-validity-Q.md) and [narrative](references/narrative-preservation-W.md) hold them, and the [v1.4.0 release](https://github.com/CPYMSU/econ-research-evaluation/tree/v1.4.0) preserves earlier instructions. `economic-judgment-committee` and `final-manuscript-reviewer` serve such reviews only.

```sh
python scripts/score_review.py REVIEW_DIR --historical
```

Add `--unit-diagnostics` for the detailed language worksheets. Never compare such a score with a current one.
