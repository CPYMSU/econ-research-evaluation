---
name: econ-paper-review
description: Evaluate economics research in read-only mode or coordinate a creative committee using an approved proposition and versioned author guidance for interpretation and authorized writing.
license: MIT for scripts and templates; CC BY 4.0 for the rule text
metadata:
  version: "1.11.0"
  author: "Peiyuan Cai (CPYMSU)"
  based-on: "MK V2.6 creative committee and Research Kingdom three-institute review"
---

# Economics paper review

Use the [Three-Institute workflow](references/three-institutes.md) for current full numerical assessment. Establish the field, research design, claimed contribution and required evidence before assigning scores. Present scores within that comparison scope and add a separately scored benchmark only when the user requests one. For a locked historical review, use its recorded rule edition and source, including method edition 1.6 where applicable.

Assign the technical Agents in the [V1.1 personnel registry](references/personnel-registry.json). Native and portable role instructions incorporate the applicable fictional AI persona, expertise and central question. Give each running Agent its permitted task mode and the exact locked sources. Each role links to a [worked example](references/role-examples.md) for use after its independent first-reading or interpretation requirement. The calibration council's Claude alias serves discipline calibration. Reserve historical specialists for explicitly pinned reviews.

| Request | Mode |
| --- | --- |
| Evaluate, track readiness, review a revised version, or extract the core proposition | Read-only qualitative evaluation (default) |
| Ask the committee to interpret or jointly review the manuscript | Creative Committee, joint interpretation |
| Ask to draft, revise, or write the integrated result to a new version | Creative Committee, authorized new-version writing |
| Establish or apply a subfield or venue profile | Read-only evaluation with discipline calibration |
| Score a current full work or request all three institutes | [Three-Institute Review](references/three-institutes.md) |
| Request a scored comparison with a comparable paper | [Optional scored benchmark](references/three-institutes.md#optional-scored-benchmark) |
| Reproduce a locked review | Its original rubric, record and [historical replay](#historical-replay) |

A request to evaluate a revised version applies to the named version and confers evaluation authority. A request to edit or write applies to the creative workflow. Start each mode only when the task calls for it. Stop after its requested deliverable.

For a current full evaluation or manuscript-writing task, start with the work's standalone [approved core proposition file](references/core-proposition.md). Retrieve its exact confirmed version or obtain the author's approval of a proposed version before proceeding. Use provisional claims for research and interpretation while evidence is developing. Keep any revised proposition proposed until the author explicitly confirms it, and retain each approved version. Every manuscript sentence advances, supports or delimits the agreed claim. Follow the pinned records when reproducing a historical review.

Use the [seven-sentence argument](references/core-proposition.md#seven-sentence-argument) to develop new or revised propositions for papers, dissertations and syntheses. Review each sentence for its economic value, completeness, support and connection to the next step. Trace the mechanism in step 5, the deeper inference it supports in step 6, and the new judgment the reader gains in step 7.

Defensive prose is permanently prohibited in manuscript writing, revision and evaluation reports. State each finding and its economic implication directly. Describe model implications with the assumptions that produce them and empirical findings within the scope of the evidence. In an abstract, core-proposition synthesis, chapter synthesis or conclusion, remove detached generic caveats. Give an essential qualification at the specific claim, method or evidence it changes. In reviews, identify consequential missing evidence and the inference it leaves unresolved. [Direct expression and evidence limits](references/creative-committee.md#direct-expression-and-evidence-limits)

## Read-only evaluation

1. Lock the manuscript and necessary appendices, permitted evidence and confirmed proposition. Record the source SHA-256 and scope. Follow a concrete result through its mechanism, its supported general meaning and the economic judgment it changes.
2. Specialists read independently before sharing interpretations. Give the core proposition reviewer the evidence and argument, the novelty comparator the closest original research and the figure reviewer the actual displays. Use the [diagnostic guide](references/language-diagnostics.md) for located L/Q/W findings. Obtain a fresh manuscript-only reading when an independent view of the argument's intelligibility is needed. Preserve failed hypotheses, evidence boundaries and actual R0–R3 verification depth.
3. Each specialist delivers a reasoned interpretation with source locations, alternatives or gaps and their consequences. Use CP, A, N, V, E and G/R as evidence references. Identify methods or checks irrelevant to the claim and evidence indispensable to it. A gap in indispensable evidence leaves full scoring open. The specialists' current deliverables are qualitative. Current full scoring follows the [Three-Institute workflow](references/three-institutes.md) and the three leads alone assign holistic scores. A specifically requested scoped lead judgment retains its assessed scope and leaves the composite open.
4. Report findings in [the evaluation report](templates/report.md) under read-only authority. Keep [discipline calibration](references/discipline-calibration.md), venue requirements and governance eligibility separate. Reproduce pinned weighted scores with their original rubric and record.

## Creative Committee

On each run, invoke `author-requirements-liaison` to prepare or verify the private [versioned author brief](references/author-brief.md). The liaison discusses new or materially changed guidance with affected specialists after their first readings and with the chair in Turn 2. Bring material feedback to the author and record explicit confirmation of the exact version before adoption for authorized writing. Reuse unchanged confirmed guidance after checking scope. Record the file, version, SHA-256, confirmation locator and liaison run. The chair records each applicable item's disposition in the committee report. The liaison checks the dispositions against the brief. Resolve applicable REQUIRED items before the affected writing.

Before seeking author feedback, the liaison explains the committee's actual reasoning, proposed changes and consequential choices in plain language. Convert the feedback into scoped actions with owners and checks, preserve its exact source, and read back consequential interpretations before adopting the brief.

For an existing draft, start the separate `creative-chair` in a fresh context with conversation inheritance disabled. Supply only the locked manuscript and the neutral first-reading task. Save the chair's exact first-reading response, run identity, and time before continuing. Give `creative-core`, `creative-abstract`, `creative-introduction`, `creative-theory`, `creative-model`, `creative-data`, and `creative-conclusion` the same draft, relevant evidence, and their roles. In Claude Code use the `econ-research-evaluation:` prefix. Have each specialist form and save their own reading before the core specialist shares the provisional common proposition. Record the actual contributions and run identities of the chair and seven specialists. For a new paper without a draft, interpret the underlying evidence and confirm the proposition before drafting. Record the actual inputs in place of a manuscript first reading. [Committee workflow](references/creative-committee.md) · [Traditional Chinese guide](references/zh-Hant/creative-committee.zh-Hant.md) · [Portable role guides](agents/)

After each specialist records an independent reading, offer pertinent assessments and writing examples as optional references. Specialists decide which arguments are sound and how best to express them. Keep their qualitative judgments independent of scores. Verify substantive objections against data, math, sources, protocol and ethics. When reframing a contradicted proposition, preserve negative results and keep the frozen protocol, recorded test specifications, and Confirmatory or Post-hoc status intact. Record unknown classifications as unknown. Any proposed new confirmatory work requires separate authorization and registration before execution. [Independent editorial judgment and example libraries](references/creative-committee.md#independent-editorial-judgment)

In a second turn, continue the same chair run and provide the exact approved proposition or candidate, seven contributions, verified author brief, evidence ledger, and material disagreements. The chair leads the joint economic interpretation before specialists propose prose. Share the chair's synthesis with all seven. The specialists can offer different ways to express the same approved argument. Where evidence warrants a new or changed proposition, use the standalone file workflow and wait for author confirmation of the exact version. The abstract is the approved proposition in reader-ready form. Settle its claim, strongest evidence and scope before developing the body or conclusion. While the author is reviewing the abstract or after the author rejects it, resolve its wording first. Update the abstract first after a changed proposition receives approval. [Committee workflow](references/creative-committee.md)

Ask the core specialist and Chair to build their own interpretation before revising prose. After the sealed handoff, capture in the existing joint report the strongest further inference or competing account they tested, the evidence that bears on it, and the judgment it changes. A comparison that confirms the original framing can show why that framing holds. Where evidence leaves a consequential distinction open, identify the smallest relevant check. Any proposal to change the approved proposition's scientific meaning follows its separate author-confirmation process.

In the [joint economic interpretation](references/economic-reasoning.md), explain the decisions between the research conditions and the observed outcomes. Compare relevant differences in information, expectations and feasible alternatives. Trace how one person's choice alters another's costs, options or risks. Show which mechanisms the available evidence can distinguish and give conditional deductions their model assumptions.

Carry the approved proposition's seven-part reasoning into the abstract. By default, express the findings and applicable conditions in words and give exact numbers in the body, tables or appendix. Explain the mechanism at the strength the evidence permits and close with the economic judgment the argument supports.

When the Turn 2 interpretation synthesizes findings or studies, use the [chair's editorial check](references/chair/AGENTS.md#check-a-synthesis-across-findings-or-studies) before drafting manuscript prose and record the result in the committee report.

If the source-only first context or the two-turn handoff cannot be established, label the result provisional and state the limitation. For every T01–T06 YES, require the manuscript identifier and version, paragraph or sentence location, verbatim excerpt checked against the manuscript, and a reason. On reviewed text, an unsupported YES becomes NO and goes to the chair for targeted-revision triage. Reserve unassessed for material outside the reviewed scope or genuinely unavailable. Deliver the chair's eight-part conclusion, integrated manuscript result, and recommendation. The chair decides the academic response. [Chair's instructions](references/chair/AGENTS.md) · [Committee report](templates/committee-consensus.md)

When the user authorizes writing, the chair's integrated result can be written into a separate version using `narrative-writer` or a composing specialist on a host using the portable role guides. Before revising an existing manuscript, save the chair's evidence-linked decisions in a standalone, versioned [reviewer revision-opinions file](references/revision-opinions.md). Give the writer its exact version and hash, implement adopted and adapted items within scope, and verify each item in the new version. Check the output against the original evidence. Use authorial **we** in English drafts and revisions, including single-author abstracts, main text and appendices. Preserve quoted wording and attribution. Preserve original artifacts and actual authorship. Record the source and output versions. A later evaluation, submission, or research redesign is a separate task.

## Historical replay

Method edition 1.6 and other pinned weighted records retain their original outputs, including version-specific L/Q/W, FR and reader checks where applicable. The [v1.4.0 release](https://github.com/CPYMSU/econ-research-evaluation/tree/v1.4.0) preserves earlier instructions. The `economic-judgment-committee` role and J-V1.1 guide are available for applicable historical work. Use the current committee and separate chair for new joint interpretation.

For a pinned worksheet of the corresponding edition, run `python scripts/score_review.py REVIEW_DIR` from this skill folder. Add `--unit-diagnostics` for applicable detailed records. Current three-institute scores use the companion verifier.
