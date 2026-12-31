# Architecture and design rationale

[繁體中文](ARCHITECTURE.zh-Hant.md) · [Project overview](README.md)

A review should let the author walk back from every judgment to the passage that carries it. It should also say, before anything else, whether the work teaches how an economy runs. This page explains how the parts of the plugin serve these two aims.

## Two layers

| Layer | What it holds | Where |
| --- | --- | --- |
| **Research Kingdom** | The rules, programs and records that serve every field. These are the standard on the system, the benchmarks, the three institutes, the scores, the committee, the replies to reviewers and the revision. | [`research-kingdom/`](skills/econ-paper-review/research-kingdom/ENTRY.md), an exact copy |
| **Economics** | What an economist has to ask in addition. This is the seven moves of the core proposition, the table of claims, an economics part for every role, the calibration of a specialty and the earlier editions of this framework. | [`references/`](skills/econ-paper-review/references/three-institutes.md) |

The economics layer may ask for more than the general one and never for less. Both layers travel in one folder, so a review needs no second installation and no network.

**The copy cannot drift.** [`research-kingdom.json`](skills/econ-paper-review/research-kingdom.json) records the version, the commit and the SHA-256 of all its files. [`shared_skill.py`](skills/econ-paper-review/scripts/shared_skill.py) takes a new copy only from a commit, never from unfinished work, and its check stops as soon as one file differs. The same program joins each role of Research Kingdom with its [economics part](skills/econ-paper-review/references/economics-roles.md) and writes the agents, so nobody maintains a role in two places. The entry page of the copy is called `ENTRY.md`. A Skill folder may hold only one `SKILL.md`, and Codex would otherwise list Research Kingdom twice.

## How a full assessment runs

```mermaid
flowchart TD
    L["Lock the manuscript, the scope and the kind of claim"]
    L --> K{"Taste desk<br/>Is this worth reading?"}
    K -->|two editors reject| Z["Taste 0, no review<br/>the exact place of the fault"]
    K -->|send| B{"Does a benchmark cover the field?"}
    B -->|yes| P["Lock it into the plan"]
    B -->|no| N["Two builders search alone<br/>a challenger attacks every entry"]
    N --> P
    P --> F["Three leads read the manuscript alone"]
    F --> S["Specialists report, each on one question"]
    S --> D["Each lead decides twenty statements with quoted passages"]
    D --> R["A second reader decides the same statements"]
    R --> E["Sealed judgments are opened together"]
    E --> V{"Does the work prove a system?"}
    V -->|yes| G["Report with scores, influence and grade"]
    V -->|no| H["Report opens with PHENOMENON<br/>Taste divided by two, no formal grade"]
```

| Decision | The mistake that it prevents |
| --- | --- |
| **An editor reads before the reviewers, and a rejection takes two.** | A review of a work without an idea costs much and ends in advice on details. One editor alone may miss a new idea. |
| **The question about the system comes first and has a gate of its own.** | Coupled equations, many variables and a title with the word mechanism look like deep research. Added up with everything else, they hid that the whole argument of a paper would stand if its object were alone in the world. |
| **The benchmark is locked before the first reading.** | A reviewer without a fixed bar compares a paper with what usually crosses the desk and finds it good. |
| **Agents build the missing benchmark without knowing the paper.** | A bar that is chosen beside the paper tends to fit the paper. |
| **The first reading sees nothing but the manuscript.** | Whoever has read a verdict looks for reasons to share it. |
| **Scores are counted from statements that need a quotation.** | A number that is chosen freely drifts to the middle, and neat papers without a thought receive 80. |
| **A second reader answers alone.** | One reader's habit passes for a property of the paper. |
| **Three numbers stay apart, and science has its own status.** | A brilliant thought can cover weak evidence, and careful evidence can cover the missing thought. |
| **Evaluation and writing need separate permission.** | An edit that pleases a reviewer can remove a failed test or change the author's argument. |

## The agents

```mermaid
flowchart TD
    A["Scientific Assessment<br/>Prof. Dr. Edmund Lu · research-council"]
    A --> A1["core-proposition-reviewer · research-question<br/>research-methods · research-evidence<br/>novelty-comparator · figure-reviewer<br/>statement-auditor · independent-reader<br/>research-publication · research-discipline"]
    T["Economic Thought and Scholarly Taste<br/>Prof. Dr. Alexander Gu · creative-chair"]
    T --> T1["creative-core · creative-abstract<br/>creative-introduction · creative-theory<br/>creative-model · creative-data<br/>creative-conclusion"]
    R["Research Advancement<br/>Prof. Dr. Benjamin Meng · research-quality-lead"]
    R --> R1["research-quality-index<br/>research-quality-findings<br/>research-quality-literature<br/>research-quality-concepts<br/>research-quality-synthesis"]
```

`author-requirements-liaison` and `narrative-writer` serve authorized writing, `research-journal-strategy` serves a chosen journal, `discipline-calibration-council` checks rubrics and attacks new benchmarks, and `economic-judgment-committee` and `final-manuscript-reviewer` serve historical reviews. The names are fictional AI identities.

Every agent carries the full text of its role, the economics part and the shortest path to the rules. None of them sees the user's notes, because each file sets `omitClaudeMd: true`. All but `narrative-writer` and `statement-auditor` are told to report only, and `independent-reader` has no access to the network. [Roles and their names](skills/econ-paper-review/references/three-institutes.md#the-agents) · [How Claude Code runs them](skills/econ-paper-review/research-kingdom/references/claude-code.md)

## Interpretation and revision

```mermaid
flowchart TD
    M["Locked manuscript"]
    M --> C["creative-chair reads it alone"]
    M --> S["Seven specialists read alone"]
    C --> J["The same Chair goes on with all readings"]
    S --> J
    J --> I["Judgment for the author, read-only"]
    I --> A{"Does the author approve<br/>the proposition and the changes?"}
    A -->|yes| W["narrative-writer writes a separate new version"]
    W --> K["Somebody who changed nothing checks the final text"]
```

A proposition belongs to the author. The committee can propose a stronger one and has to show the evidence for it. Before a revision the Chair writes down every decision, its reason, its place and its check. A critical report is read as an argument. A claim changes only for a verified fault or for contrary evidence, and never because a reviewer has pressed. [Committee](skills/econ-paper-review/research-kingdom/references/creative-committee.md) · [Decisions before editing](skills/econ-paper-review/research-kingdom/references/revision-opinions.md) · [Core proposition](skills/econ-paper-review/references/core-proposition.md)

## Route a request

| The researcher asks | What happens |
| --- | --- |
| "Can my design support this causal claim?" | A [scoped review](skills/econ-paper-review/SKILL.md#scoped-review) returns the claim, its place and the strongest statement that the design supports. |
| "Evaluate the entire paper." | The [three institutes](skills/econ-paper-review/references/three-institutes.md) assess it against the benchmark of economics. |
| "My paper is about hospital law." | Agents build a benchmark for that field first. |
| "Help us to express the mechanism." | The committee interprets the work. With the author's approval a new version follows. |
| "Review this thesis for my committee." | [Discipline calibration](skills/econ-paper-review/references/discipline-calibration.md) keeps the rules of the field and the requirements of the institution apart from the scientific judgment. |

**An invented case.** A paper compares firms that received a hiring subsidy with firms that did not, and it advises to extend the programme. The methods specialist finds that the supported firms had been growing faster before. The theory specialist asks where the new staff came from. The novelty specialist finds a study that followed workers from one employer to the next. The Chair lets the supported firm stand alone and finds that the question, the result and the advice still stand. Without the subsidy and the country nothing remains of the last sentence that a stranger could learn from. The report opens with `PHENOMENON`. It tells the author that the answer of the other firms is missing and that the register in their own data already contains the previous employer of every worker.

## Runtime and verification

| Entry point | What it does |
| --- | --- |
| [`SKILL.md`](skills/econ-paper-review/SKILL.md) | Chooses the mode and leads to the rules that the task needs |
| [`institute_review.py`](skills/econ-paper-review/research-kingdom/scripts/institute_review.py) | Writes the plan, seals the readings, applies the gate on the system and checks the joint record |
| [`taste_desk.py`](skills/econ-paper-review/research-kingdom/scripts/taste_desk.py) | Prints the core ideas, locks the manuscript for the desk and checks every quotation of a rejection |
| [`benchmark.py`](skills/econ-paper-review/research-kingdom/scripts/benchmark.py) | Lists the benchmarks, writes the briefs for the builders and names what is missing |
| [`shared_skill.py`](skills/econ-paper-review/scripts/shared_skill.py) | Takes the copy, writes the agents and checks both |
| [`discipline_profile.py`](skills/econ-paper-review/scripts/discipline_profile.py) | Checks a rubric and its approval |
| [`score_review.py`](skills/econ-paper-review/scripts/score_review.py) | Replays a weighted worksheet of an earlier edition |

A program checks that a record is complete and unchanged. It cannot tell whether an agent has really read a paper, and it cannot tell whether a thought is great. The coordinator records what really ran, and the reader opens the quoted passages. A full assessment takes many readings, so ask for a scoped review when the question is a small one.
