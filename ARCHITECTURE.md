# Architecture and design rationale

[繁體中文](ARCHITECTURE.zh-Hant.md) · [Project overview](README.md)

An economics review should let the author retrace the path from an observation or a model result to the judgment it supports. The skill records the exact materials, asks specialists to examine that path, and gives the author distinct decisions about claims, evidence and revision. [Skill entry point](skills/econ-paper-review/SKILL.md)

## Where economics specialization belongs

**The economics plugin supplies domain reasoning.** Its reviewers identify who acts, what they know, what choices they can make, and whose options change as a result. They distinguish an implication of a formal model from a descriptive result, a statistical association and an identified effect. A specialty profile can calibrate what counts as a significant contribution in a field. A venue profile records the applicable journal or defense requirements separately. [Economic reasoning](skills/econ-paper-review/references/economic-reasoning.md) · [Discipline calibration](skills/econ-paper-review/references/discipline-calibration.md)

**Research Kingdom supplies the shared full-scoring workflow.** The scientific assessment, scholarly taste and research advancement leads each make a whole-work judgment. The economics plugin retains its own qualitative review, calibration and creative committee workflows. A scoped review can finish when the question and its supporting evidence have been addressed. [Three-Institute Review for economics](skills/econ-paper-review/references/three-institutes.md) · [Research Kingdom architecture](https://github.com/CPYMSU/research-kingdom/blob/main/ARCHITECTURE.md)

## Institution and Agent structure

### Shared institutes for whole-work scoring

```mermaid
flowchart TD
    C["One locked manuscript, requested scope and common evidence<br/>Proposition approved, candidate or absent"]
    C --> A["Scientific Assessment<br/>Prof. Dr. Edmund Lu · research_council"]
    C --> T["Scholarly Taste<br/>Prof. Dr. Alexander Gu · research_creative_chair"]
    C --> O["Research Advancement<br/>Prof. Dr. Benjamin Meng · research_quality_lead"]
    A -->|"Sealed judgment"| R["Joint report<br/>Three judgments and scientific status"]
    T -->|"Sealed judgment"| R
    O -->|"Sealed judgment"| R
```

The arrows trace inputs and reports. Complete manuscript evaluations default to the three institutes. The coordinator sends the same source-only manuscript input to each lead in a fresh native context, retains the original reading, then sends the sealed handoff to that same lead. The full plan, author proposition and supporting evidence are later inputs. Each lead scores within their own remit. The names denote fictional AI role identities. [Personnel registry](skills/econ-paper-review/references/personnel-registry.json) · [Scoring and dispatch rules](skills/econ-paper-review/references/three-institutes.md)

### Native Claude Code review and calibration roles

```mermaid
flowchart TD
    R["econ-paper-review"]
    R --> Q["Scoped read-only review"]
    Q --> E["Evidence and novelty<br/>Prof. Dr. Richard He · core-proposition-reviewer<br/>Prof. Dr. Julian Zhou · novelty-comparator"]
    Q --> F["Displays and statements<br/>Dr. Clara Lin · figure-reviewer<br/>Dr. Eleanor Ye · statement-auditor"]
    Q --> G["Optional fresh reader<br/>Dr. Sophie Tang · independent-reader"]
    R --> D["Discipline calibration"]
    D --> P["Prof. Dr. Felix Han · research-discipline<br/>Proposes a field profile"]
    P --> V["Prof. Dr. Edmund Lu · discipline-calibration-council<br/>Independently reviews the profile"]
    V --> A["Owner decides whether to adopt the profile"]
    R --> H["Pinned historical review"]
    H --> J["Prof. Dr. Martin Wen · economic-judgment-committee<br/>Dr. Peter Cheng · final-manuscript-reviewer"]
```

Select the reviewers appropriate to the evidence and scope. The calibration council's Claude alias serves the field-profile workflow. The separate `research_council` mandate serves full three-institute scoring. [Native Agent files](agents/) · [Role aliases and authority](skills/econ-paper-review/references/personnel-registry.json)

### Native Creative Committee and revision roles

```mermaid
flowchart TD
    M["Locked manuscript"]
    M --> C["Prof. Dr. Alexander Gu · creative-chair<br/>Turn 1 with the manuscript alone"]
    M --> S["Seven specialists read independently"]
    S --> P["Proposition and exposition<br/>Prof. Dr. Theodore Xie · creative-core<br/>Prof. Dr. Elizabeth Song · creative-abstract<br/>Prof. Dr. Nicholas Xiao · creative-introduction"]
    S --> E["Mechanism and evidence<br/>Prof. Dr. Leonard Liang · creative-theory<br/>Prof. Dr. Felix He · creative-model<br/>Dr. Daniel Fang · creative-data"]
    S --> B["Implications<br/>Prof. Dr. Samuel Zhang · creative-conclusion"]
    A["Author"] --> L["Dr. Vivian Bai · author-requirements-liaison<br/>Applicable composition brief"]
    C --> H["Prof. Dr. Alexander Gu · same creative-chair<br/>Turn 2 and integrated interpretation"]
    P --> H
    E --> H
    B --> H
    L --> H
    A -->|"Separate writing authorization"| V["Authorized revision"]
    H --> J["Read-only scholarly judgment"]
    H -->|"Approved proposition, brief and revision opinions"| V
    V --> W["Dr. Arthur Liu · narrative-writer or composing specialist<br/>Separate new draft"]
```

The Chair reads the specialists’ original replies after the independent first read and renders a read-only judgment. For composition, the liaison carries the applicable brief and the Chair records which authorized revisions to pursue. The author decides the exact core proposition and whether to authorize the writing. [Committee roles and handoffs](skills/econ-paper-review/references/creative-committee.md) · [Revision records](skills/econ-paper-review/references/revision-opinions.md)

## Workflow and handoffs

```mermaid
flowchart TD
    A["Define the task and lock the manuscript"]
    B["Record evidence and proposition status"]
    C["Read independently and retain source locations"]
    D["Complete the scoped qualitative report"]
    E["Compare primary studies and seal institute judgments"]
    F["Report scores, eligible mean, assessed scope, execution and science"]
    G["Chair integrates the scholarly argument"]
    H["Record revision decisions under author authority"]
    I["Write and verify a separate draft"]
    A --> B --> C
    C --> D
    C --> E --> F
    C --> G --> J["Read-only interpretation"]
    G -->|Approved proposition and applicable author brief| H --> I
```

| Stage | Who acts | Inputs and recorded output | When it advances |
| --- | --- | --- | --- |
| 1. Lock scope and intent | Coordinator and author | Identify the exact manuscript, scope and proposition status. Register relevant figures, appendices and available evidence. | A read-only assessment proceeds with an approved, candidate or absent proposition. The exact approved wording becomes necessary for writing. |
| 2. Reconstruct independently | Specialists and the lead or chair | Specialists keep their source-linked readings, alternative explanations and effects on the reader’s judgment. A lead's or chair's first read starts with the locked manuscript alone in a fresh session, with its response and run identity retained. | Share specialist interpretations after the first reads. Where the context or review coverage is incomplete, record the limitation. |
| 3. Establish economics and evidence | Relevant economics reviewers | Distinguish a theorem under stated assumptions, an observed pattern, an estimated association and a causally identified effect. Link each substantial claim to a paragraph, proposition, table or result and the relevant design or model conditions. | A scoped review ends at the evidence-linked report. For full scoring or revision, hand off material disagreements and gaps. |
| 4. Judge the whole work | Three institute leads | Compare the closest primary research and an exemplary relevant original study, give a holistic score or NE, and record reasons, dissent and actual verification depth. Scientific Assessment records its scientific check. | Verify and seal each report before exchange. Report the eligible mean when three justified numeric assessments share the same scope. A temporary assessment or execution yields a provisional mean. A scientific HOLD or FAIL makes an eligible mean diagnostic. Either leaves the grade open. |
| 5. Integrate an editorial judgment | Chair, seven specialists and the author liaison | In the second turn use the retained first read, original specialist contributions and evidence ledger. For composition, include the applicable author brief. Record how material guidance was handled and what changes in the economics. | Deliver the independent scholarly interpretation. Keep any new proposition as a candidate until the author approves the exact version for adoption. |
| 6. Authorize, edit and verify | Author, chair and authorized writer | Under explicit writing authority, the chair records material review findings, decisions, actions and checks in the versioned revision-opinions file. The writer applies the adopted items to a separate manuscript version, linking changes and checks to their new locations. | Recheck the new draft against the approved argument, original evidence and frozen Confirmatory or Post-hoc classifications. |

The common record lets the same finding travel from review to an editorial decision without losing the claim it concerns. The three-institute path and the committee path can start from the same source. An assessment supplies advice, while the author retains the decision to approve a proposition or authorize writing. [Review template](skills/econ-paper-review/templates/report.md) · [Committee report](skills/econ-paper-review/templates/committee-consensus.md)

## Why these design decisions matter

| Design decision | Research problem it addresses | Practical benefit |
| --- | --- | --- |
| Lock the manuscript and record proposition status | Results, claims and drafts can drift across a dissertation, abstract and defense presentation. | Later review can identify a change in the claim and check it against the evidence available at that version. A proposed replacement remains identifiable until the author confirms it. |
| Save independent readings before discussion | A shared preliminary verdict can steer every reviewer toward the same interpretation. | The report can show what a reader actually understood and where specialists reached different conclusions. |
| Preserve primary comparisons and scientific status alongside three holistic scores | A single aggregate hides whether the issue is the strength of evidence, the reader’s understanding or the knowledge added. | Authors can act on the specific finding. Each lead’s score remains visible. A material scientific failure or hold prevents formal grading. |
| Give review and drafting distinct permissions | An edit made to satisfy feedback can alter inference, erase a failed hypothesis or change the agreed argument. | Review stays read-only. For authorized revision, the chair records the decisions and the writer traces adopted changes to the new draft and its verification. |
| Record author requirements with their sources | Compressed feedback can be interpreted differently by different specialists. | The author can check how the committee understood each applicable requirement and see its disposition. |

[Core proposition record](skills/econ-paper-review/references/core-proposition.md) · [Creative Committee](skills/econ-paper-review/references/creative-committee.md) · [Author brief](skills/econ-paper-review/references/author-brief.md) · [Reviewer revision opinions](skills/econ-paper-review/references/revision-opinions.md)

## Route a request

| Researcher asks for | Workflow and output |
| --- | --- |
| “Can my design support this causal claim?” | Use the [economics skill](skills/econ-paper-review/SKILL.md) for a scoped read-only assessment. Return the claim, source locations and the strongest inference the design supports. |
| “Evaluate the entire paper.” | Use the [three-institute procedure](skills/econ-paper-review/references/three-institutes.md) with the installed Research Kingdom verifier or a verified v1.10.0 checkout. Return the three judgments, execution and scientific status, and the mean when three supported numeric assessments share one scope. |
| “Help us express the mechanism more clearly.” | Use the [Creative Committee](skills/econ-paper-review/references/creative-committee.md) to obtain an integrated interpretation. With author authorization and versioned decisions, issue a separate revised draft. |
| “Review this thesis for a particular field or committee.” | Use [discipline calibration](skills/econ-paper-review/references/discipline-calibration.md) for field fit and separately record the venue requirements and readiness findings. |

For a fictional example, suppose Table 2 shows higher employment among businesses that received a subsidy and the Results section says that the subsidy increased employment. The methods reviewer examines who qualified and whether selection alone can explain the gap. The theory specialist asks why a recipient might hire in response, given financing constraints and expected demand. The originality reviewer traces the nearest prior result. Together these readings can establish a descriptive difference, motivate a conditional mechanism and point to the evidence needed for a policy effect. If the author requests a revision, the chair can record an adopted change for the Results sentence, retain Table 2 and put the hypothetical channel in the discussion. The writer verifies the exact sentence and evidence in the new draft. [Public review example](README.md#a-short-review-example)

In a separate fictional scoring example, three assessed scores of 88, 94 and 83 yield 88.33 for the registered research design and claim scope. If evidence indispensable to the central claim is missing, Scientific Assessment can give a supported narrower provisional judgment or report NE. The full composite stays open with a narrower academic score. Three supported numbers on the same assessed scope can still yield a provisional mean. A material scientific HOLD leaves an eligible mean diagnostic and the formal grade open. [Scoring and record states](skills/econ-paper-review/references/three-institutes.md)

Each report states which papers its scores can meaningfully be compared with. A proof of an equilibrium property and a policy-effect estimate call for different evidence, even when both address the same market. The ordinary review uses primary papers to understand what the current paper adds. A second complete review for direct numerical comparison is a separate, optional task and requires materially matched studies and compatible verified records. [Comparison basis and optional benchmark](skills/econ-paper-review/references/three-institutes.md#set-the-basis-for-comparison)

## Runtime and verification

A host needs separate fresh agent contexts to record genuinely independent readings. In Claude Code, use the plugin’s role definitions and the Research Kingdom portable assignments where required for full scoring. Keep reviewed materials and private evidence in the authorized workspace. The verifier checks the recorded inputs, hashes, participant records, handoffs and eligibility for the reported score. Reviewers still establish scientific support by reading the evidence. The coordinator must establish that the independent sessions actually ran.

| Entry point | Who uses it and what happens |
| --- | --- |
| [`econ-paper-review/SKILL.md`](skills/econ-paper-review/SKILL.md) and [`agents/`](agents/) | The host loads the skill and actually dispatches the applicable review, committee or calibration roles. |
| [Research Kingdom `institute_review.py`](https://github.com/CPYMSU/research-kingdom/blob/v1.10.0/skills/research-kingdom/scripts/institute_review.py) | The coordinator plans, seals and checks the full assessment records and prepares an exchange when the participant records support it. [Example commands](https://github.com/CPYMSU/research-kingdom/blob/v1.10.0/skills/research-kingdom/references/three-institutes.md#record-and-verify-a-run) |
| [`discipline_profile.py`](skills/econ-paper-review/scripts/discipline_profile.py) | The coordinator checks a discipline profile and its approval, or compares the profile used in two reviews. |
| [`score_review.py`](skills/econ-paper-review/scripts/score_review.py) | The coordinator reproduces a pinned historical weighted worksheet from its original rubric and recorded input. |

Full scoring takes multiple readings and costs more time and context. Ask for a scoped qualitative review for a local question or when the necessary roles and evidence are unavailable. Keep unavailable scores and verification evidence open and report the work actually completed. [Runtime requirements](skills/econ-paper-review/references/three-institutes.md) · [Report template](skills/econ-paper-review/templates/report.md)
