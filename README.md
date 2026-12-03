# Economics Research Evaluation Framework

**What does your paper establish about the economy?**

An agent skill for peer review and scholarly editing of economics papers and doctoral theses. It traces each result to the model assumptions or empirical design that support it, then asks how actors’ choices, constraints and interactions produce the outcome.

[Architecture and design rationale](ARCHITECTURE.md) · [Institutes and Agents](#institutes-and-agents) · [Install](#install-in-claude-code) · [Traditional Chinese](README.zh-Hant.md)

Developed by Peiyuan Cai, an economics researcher at RUDN University. [Author and research](#author-and-research)

## How the parts work together

```mermaid
flowchart TD
    A["Locked manuscript, scope and proposition status"]
    A --> B["Economics specialists examine evidence and reasoning"]
    B --> C["Scoped read-only review with source locations"]
    B --> D["Default whole-paper review by Research Kingdom"]
    D --> F["Separate scores, eligible mean, execution and scientific status"]
    A --> E["Scholarly Interpretation by Chair and seven specialists"]
    E --> I["Read-only scholarly judgment"]
    E --> G["Scholarly Composition with approved proposition and author guidance"]
    G --> H["Author-authorized new draft"]
```

Requests to evaluate an entire manuscript use the [Research Kingdom Three-Institute workflow](skills/econ-paper-review/references/three-institutes.md) by default. The work can be assessed with an approved core proposition, a candidate or neither. A scoped review can end with located findings. Scholarly Interpretation delivers a judgment about the evidence and reasoning. Scholarly Composition applies the approved proposition and the author's requirements. Authorized revisions link the chair’s decisions to passages and checks in a separate draft. This lets an author see which inference changed and which evidence led to the change. [Architecture](ARCHITECTURE.md)

Read a score with its field, research design, claims and evidence requirements. Numerical comparisons require equivalent claims, review coverage and protocols. A theoretical proof can answer a mathematical proposition. A causal assertion requires evidence that identifies the effect. A separately scored peer benchmark is available by request when the required comparison records can be verified. [Score scope and optional benchmark](skills/econ-paper-review/references/three-institutes.md)

## Institutes and Agents

```mermaid
flowchart TD
    A["Author<br/>Approves the proposition and authorizes revisions"]
    A --> P["Economics plugin"]
    A --> R["Research Kingdom<br/>Shared full-work scoring"]
    P --> Q["Qualitative review and field calibration"]
    P --> T["Creative Committee<br/>Chair and seven specialists<br/>Liaison for composition"]
    R --> S["Scientific Assessment<br/>Prof. Dr. Edmund Lu"]
    R --> U["Scholarly Taste<br/>Prof. Dr. Alexander Gu"]
    R --> K["Research Advancement<br/>Prof. Dr. Benjamin Meng"]
```

The economics plugin provides the Claude Code roles for qualitative work and manuscript development. Each of the three Research Kingdom leads owns one holistic score in a full-work assessment. The names in the chart are fictional AI role identities. [Detailed Agent charts and permissions](ARCHITECTURE.md#institution-and-agent-structure)

| When to use it | What you receive |
| --- | --- |
| Check a causal claim in an empirical economics paper | The claim, its evidence type and the inference the design supports |
| Compare your contribution with the closest literature | The closest work examined, what your paper adds, and the limits of the comparison |
| Review a journal submission or doctoral thesis | The reconstructed proposition, any approved/candidate/absent record, source-linked findings and three lead judgments under the current shared workflow. |
| Calibrate for a specialty or defence | A source-backed 0–5 discipline rubric and a separate checklist for the institution or venue |
| Ask for a joint interpretation or authorize a revision | The chair's synthesis of specialist readings and a new draft when authorized |

## A short review example

> Review the Results section of `paper.pdf`. Which claims imply causality, and what can the study design actually establish?

In this fictional example, the Results section says “The subsidy increased employment.” Table 2 gives a simple comparison between recipients and nonrecipients. The report cites the sentence and table, classifies the result as an association, and explains the evidence boundary.

[Install in Claude Code](#install-in-claude-code) · [Use with Codex](#other-ai-tools) · [View the report template](skills/econ-paper-review/templates/report.md)

## Review workflow

The framework includes the `econ-paper-review` skill, manuscript review and calibration roles, review templates, and Python checks. The same versioned criteria apply when reviewing a revised manuscript.

It asks five questions of every manuscript:

- **What is the core proposition?** One paragraph that runs from the idea through the method, evidence, mechanism and boundary to its value for the real economy.
- **Is it valuable and new?**
  - Specialists explain the supported intellectual increment and its practical significance.
  - The leads compare the work with its closest prior research and an exemplary original work from the field. Relevant Nobel research can illustrate how a high-quality contribution is developed and supported.
  - Figures are judged by looking at them.
- **Is it sound?**
  - Five hard gates that no score can offset: integrity, theory, evidence match, compliance and verifiability.
  - A declared verification depth.
- **Can a reader follow it?** Diagnose language and argument using the appropriate scope. Sentence-level inventories and independent reader evidence are optional.
- **Does the wording carry the supported argument?** Diagnose misleading statements, evidence overreach and supported ideas lost from the text.

A review is read-only. Request the Creative Committee separately for joint interpretation or drafting. The chair first reads only the locked manuscript in a fresh run. The coordinator saves the first reading before continuing the same run with the seven specialists' findings. The chair leads the joint interpretation before drafting begins. The abstract expresses the supported core proposition in reader-ready form, showing which economic judgment the evidence changes and why. Each YES among the six qualitative indicators cites the exact version and a verified passage. A separately authorized new version can use the integrated result. [Committee workflow](skills/econ-paper-review/references/creative-committee.md)

Each paper has a standalone versioned core proposition confirmed by the author. Current read-only evaluations reconstruct the submitted argument first and compare an approved version when available. Manuscript drafting uses the exact applicable approved version. To adopt a new proposition, put the proposed wording and supporting evidence before the author for confirmation. [Core proposition workflow](skills/econ-paper-review/references/core-proposition.md)

A reframed proposition preserves the frozen protocol, test specifications and each original Confirmatory or Post-hoc label. A proposed new confirmatory test needs separate registration and authorization before execution. [Chair's instructions](skills/econ-paper-review/references/chair/AGENTS.md)

The abstract, core proposition and introduction specialists develop their own academic judgment and prose. After independent interpretation, the formal writing handoff supplies a selected complete worked argument. It uses a permitted MK example when available and adds a relevant Nobel-related example to study how a theorem or finding supports a broader economic insight. Assessments provide advice. [Independent editorial judgment and example libraries](skills/econ-paper-review/references/creative-committee.md#independent-editorial-judgment)

For a review tailored to a discipline or venue, the report presents three independent conclusions.

| Layer | What the report shows |
| --- | --- |
| Universal research quality | Evidence-linked institute judgments and retained scientific gates |
| Discipline-specific rubric | Fit against a versioned 0–5 scale calibrated on external work and approved by the council and owner |
| Institution and venue profile | Readiness against the documented requirements of the thesis committee, journal or other venue |

Start with the calibration guide or inspect the World Economy pilot. The pilot includes a draft for Russian specialty 5.2.5 and separate RUDN context. [Calibration guide](skills/econ-paper-review/references/discipline-calibration.md) · [World Economy 5.2.5 draft](skills/econ-paper-review/references/profiles/world-economy-5.2.5.md)

## What it checks

| Part | What | Scale |
| --- | --- | --- |
| CP01–CP06 | Core proposition: proposition, method, evidence, mechanism, boundary, value | sufficient / partial / missing |
| A/N/V, D/E/C | Academic quality, novelty, displays and thesis review | Current qualitative references, weighted rubrics for pinned replay |
| G1–G5 | Hard gates: integrity and data, theory, evidence match, compliance and independent contribution, verifiability | PASS / FAIL / UNKNOWN |
| R0–R3 | Verification depth actually reached | — |
| L02–L06 | Independent language and argument diagnosis | Qualitative diagnosis. L04 assesses paragraphs or argument units. |
| Q01–Q08, Q-T1–Q-T6 | Statement validity where assessed | Source-linked diagnosis |
| FR-V1.0 and J1–J7 | Earlier final and qualitative review protocols | Replay by recorded edition |
| Creative Committee | Whole-work interpretation and authorized writing | Seven specialists' findings and the chair's final qualitative judgment |
| W | Claim boundaries and preservation | Source-linked diagnosis |

Every claim is labelled with its evidence type:
- T: theory;
- D: descriptive;
- A: statistical association;
- I: identified causal effect;
- U: unverified.

## Principles

- An association is never written up as a cause.
- What a reviewer has not seen or verified is NE or UNKNOWN: never zero, never a pass.
- Novelty is measured against the closest literature, not by how surprising an idea sounds.
- Substantive scientific and compliance issues retain their G decisions at any score.
- When an independent reader helps the review, start a fresh context with the locked manuscript and questions. Record what the reader actually received and observed.
- Review results never enter the manuscript's own text.

## Install in Claude Code

In a Claude Code session:

```
/plugin marketplace add CPYMSU/econ-research-evaluation
/plugin install econ-research-evaluation@econ-research-evaluation
```

or from a shell:

```
claude plugin marketplace add CPYMSU/econ-research-evaluation
claude plugin install econ-research-evaluation@econ-research-evaluation
```

## Use

Ask in plain words, for example:

- "Evaluate paper.docx and report the evidence and scores."
- "Convene the seven-expert committee for a joint interpretation."
- "Write the completed committee result to a separately named new draft."
- "What is the core proposition of thesis.pdf?"
- "Audit the introduction of draft.md sentence by sentence for language and statement validity."
- "Propose a discipline rubric for a doctoral thesis in international trade economics and record the committee requirements separately."

You can also call the skill directly: `/econ-research-evaluation:econ-paper-review path/to/paper.pdf`.

A full review returns the read-only reconstruction, proposition status, evidence, three original lead judgments, actual scope, execution and scientific status. Use [Research Kingdom v1.10.1](skills/econ-paper-review/references/three-institutes.md) for current full scoring. A creative committee run records the seven specialist contributions and the separate chair's decision. For an authorized revision, the chair records the review decisions in a standalone file. The writer follows the adopted and adapted items in a new manuscript version, with a verification result linked to each item's new location. [Reviewer revision opinions](skills/econ-paper-review/references/revision-opinions.md)

## Other AI tools

For Codex, install the skill into your current project with GitHub CLI.

```sh
gh skill install CPYMSU/econ-research-evaluation econ-paper-review --agent codex
```

You can also copy `skills/econ-paper-review` into the project’s `.agents/skills/` directory. With a full checkout, use `agents/` for separate manuscript review and calibration runs. The root `AGENTS.md` points to the rules.

## Historical scorer and discipline calibration

```
python skills/econ-paper-review/scripts/score_review.py REVIEW_DIR --historical --output score.json
python skills/econ-paper-review/scripts/self_test.py
python skills/econ-paper-review/scripts/discipline_profile.py check PROFILE.json --approval APPROVAL.json
```

The worksheet scorer reproduces pinned weighted calculations and records scientific status. Add `--unit-diagnostics` for the applicable detailed language worksheets. The discipline checker verifies the profile and approval record and can compare the exact rubric used for two reviews. The [three-institute verifier](skills/econ-paper-review/references/three-institutes.md) handles current full numerical assessments.

## Repository layout

```
.claude-plugin/            plugin and marketplace manifests
agents/                    manuscript review and discipline calibration agents
skills/econ-paper-review/
  SKILL.md                 the procedure
  references/              the rules (English) and zh-Hant/ (Chinese original)
  templates/               review worksheets (CSV, JSON) and the report template
  scripts/                 universal scorer, discipline checker and their tests
  rubric.json              weights, scales and gates read by the scorer
AGENTS.md                  pointer for other AI agents
```

## Status and limits

- The weights and thresholds are the author's own standard. They have not yet been calibrated across many manuscripts or validated against editorial decisions.
- The framework is not the official standard of any university, degree committee or journal.
- AI reviewers make mistakes. Treat every score as a reviewer's judgement with a stated reason, and check the reasons.
- The thesis class was first written for a doctoral thesis in world economy. Recalibrate it to your discipline and institution.

## Author and research

**Peiyuan Cai** is the author and maintainer. His academic affiliation is the Department of Economic and Mathematical Modeling, Faculty of Economics, RUDN University. [RUDN department information](https://eng.rudn.ru/science/conferences/international-competition-of-student-project-management-quotskyrocket-projectquot) · [RUDN affiliation in the journal record](https://1economic.ru/lib/127434)

His research goal is to build a **mathematical bridge from micro to macro**. How do firms’ decisions about prices, production, and trading partners add up to changes in inflation, industry output, and trade? Which of those mechanisms can we infer from aggregate data, and which require observations at the level of firms or products?

- **Production and trade diversion.** A two-market model explains how a supplier can fill an additional export order by expanding output or redirecting existing sales. Spare capacity, supply elasticity, and the demand of other buyers determine the balance. [Market size and industrial significance](https://1economic.ru/lib/127433)
- **Shock size and duration.** In a co-authored preprint, an event-window approach and a volatility model distinguish the size of market shocks from how long they last. [Differentiated crisis transmission in sanctioned markets](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5943490)

Method edition 1.6 supplies the preserved MK V2.5 weighted worksheet and language diagnostics. The MK V2.6 creative workflow adds an independent chair to the seven specialists. Replay pinned diagnostic scores using their recorded editions.

The Chinese original is `skills/econ-paper-review/references/zh-Hant/evaluation-framework.zh-Hant.md`. Where the English and the Chinese differ, the Chinese text governs.

## Licence

- **Code** (scripts, templates, JSON files): MIT. See [LICENSE](LICENSE).
- **Rule text and documentation** (Markdown files): CC BY 4.0. See [LICENSE-docs.md](LICENSE-docs.md). Credit: "CPYMSU, Economics Research Evaluation Framework".

## Citation

Cai, Peiyuan (CPYMSU). (2026). *Economics Research Evaluation Framework*, method edition 1.6.

https://github.com/CPYMSU/econ-research-evaluation

[Traditional Chinese documentation](README.zh-Hant.md)
