---
name: econ-paper-review
description: Evaluate economics research and evidence in read-only mode, or coordinate seven independent specialists to interpret a manuscript and prepare a separately authorized new version.
license: MIT for scripts and templates; CC BY 4.0 for the rule text
metadata:
  version: "1.5"
  author: "Peiyuan Cai (CPYMSU)"
  based-on: "MK V2.5 final integrated edition (2026-12-03)"
---

# Economics paper review

Use method edition 1.4 for current work. Use the version and source recorded in a locked historical review to reproduce it. Read the appropriate framework in full, including sections hidden by tool truncation.

| Request | Mode |
| --- | --- |
| Evaluate, score, track readiness, review a revised version, or extract the core proposition | Read-only evaluation (default) |
| Ask the committee to interpret or jointly review the manuscript | Creative Committee, joint interpretation |
| Ask to draft, revise, or write the integrated result to a new version | Creative Committee, authorized new-version writing |
| Establish or apply a subfield or venue profile | Read-only evaluation with discipline calibration |

A request to evaluate a revised version applies to the named version and confers evaluation authority. A request to edit or write applies to the creative workflow. Start each mode only when the task calls for it. Stop after its requested deliverable.

## Read-only evaluation

1. Identify the work, version, scope and actual evidence read. Record the manuscript path and SHA-256. Read the whole manuscript and necessary appendices for a full review. Render relevant figures, tables and formulas before judging them. Record unexamined evidence as NE or UNKNOWN. Keep the actual verification depth R0–R3.
2. Extract the core proposition with the evidence, mechanism, actual scope of inference, and economic takeaway. Distinguish the reviewer's extraction from what the manuscript states. If the user requests only the core proposition, return it and any supported omissions. Give scores only in a scoring task.
3. Delegate on the [academic framework](references/framework.md). The core proposition reviewer assesses A, D, G and R. The novelty comparator examines the closest literature. The figure reviewer assesses the actual figures. For L/Q/W use the [diagnostic guide](references/language-diagnostics.md) and statement auditor if useful for the requested scope. A detailed sentence audit or independent reader is optional. Give a reader a fresh context and retain the actual evidence if the user requests an independent reader.
4. Report scores and evidence in [the evaluation report](templates/report.md). Identify where a claim, number or inference fails and its practical consequence. Separate established problems, open questions, and matters of judgment. Do not draft replacement passages, issue a fixed revision queue, launch the creative committee, or edit any manuscript or research artifact under evaluation authority.
5. If a machine-readable review is useful, copy the relevant templates to a versioned review folder. The normal scorer uses `review.json`, `academic_scores.csv`, and optional `language_scores.csv`. Use `python scripts/score_review.py REVIEW_DIR` from the skill folder. Add `--unit-diagnostics` to examine optional detailed records. The tool reports scores and recorded scientific decisions. L/Q/W, older reader targets, and FR checks are diagnostic material and do not decide current manuscript readiness. Preserve substantive G1–G5 findings and unknowns.

The discipline calibration procedure is in [discipline calibration](references/discipline-calibration.md). Record any approved discipline profile or verified venue requirement separately. Governance and submission records use their own evidence. A score does not grant publication or revision authority.

## Creative Committee

Use the [committee workflow](references/creative-committee.md), its [Traditional Chinese version](references/zh-Hant/creative-committee.zh-Hant.md), and the [portable role guides](agents/). Start with the whole locked manuscript. Have `creative-core` establish a provisional common proposition and start `creative-abstract`, `creative-introduction`, `creative-theory`, `creative-model`, `creative-data`, and `creative-conclusion` with the same complete draft, relevant evidence and their own role instructions. In Claude Code use the `econ-research-evaluation:` prefix. Record the specialists' actual contributions and run identities, or disclose a same-session role-based workflow.

After each specialist records an independent reading, share any pertinent assessment as reference material. Each specialist may adopt, decline, or disregard any diagnostic rule, score or recommendation by academic judgment. Verify substantive objections against data, math, sources, protocol and ethics. Reframe a contradicted proposition and preserve valid negative results. The [Nobel case library](references/nobel-calibration.md) supplies optional qualitative comparisons after the initial reading and proposition.

Have the core expert integrate all seven contributions. Align abstract and conclusion, theory and model, model and evidence, figures and text, and the claims with their evidence boundaries. Record material disagreements and residual gaps. A [committee report](templates/committee-consensus.md) is optional. A provisional or incomplete result stays a proposal. An integrated result can also recommend preserving the manuscript as it stands.

When the user authorizes writing, the integrated committee result can be written once into a separate version using the `narrative-writer` role. Check the output against the authorized scope and the original evidence. Use authorial **we** in English drafts and revisions, including single-author abstracts, main text and appendices. Preserve quoted wording and attribution. Preserve original artifacts and actual authorship. Record the source and output versions. A later evaluation, submission, or research redesign is a separate task.

## Historical replay

Method edition 1.3 and earlier recorded worksheets retain their original outputs, including version-specific L/Q/W, FR and reader checks where applicable. The [previous release](https://github.com/CPYMSU/econ-research-evaluation/tree/v1.4.0) preserves its instructions. The `economic-judgment-committee` role and J-V1.1 guide are available for applicable historical work. Use the current seven-expert committee for new joint interpretation.
