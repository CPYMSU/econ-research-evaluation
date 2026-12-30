# Discipline-adaptive economics review

The three review layers answer different questions. Report universal academic quality under the main framework, discipline fit under a frozen 0–5 profile and institutional or venue readiness against applicable requirements. Each finding keeps its own scale and evidence. Field-specific criteria can clarify which evidence demonstrates fit. Universal method, evidence, integrity, L and Q requirements apply throughout.

**A field needs a bar before it needs a rubric.** The [benchmark](../research-kingdom/references/benchmark.md) names the greatest works of the field and the proof that its strictest people demand, and it is locked before anybody scores. When neither `economics` nor another preset covers the work, [have agents build one](../research-kingdom/references/benchmark.md#build-one-when-none-fits). The profile on this page comes afterwards. It holds the rules of a degree, a school or a venue, and it can never lower the bar or lift the [standard on the system](../research-kingdom/references/system-thinking.md).

## Prepare the profile

Create or revise a profile when asked to calibrate for a new economics field or when the approved profile does not cover the requested contribution. Run the discipline researcher and the council reviewer in independent sessions. The Claude Code agents are `econ-research-evaluation:research-discipline` and `econ-research-evaluation:discipline-calibration-council`. On another host use the work instructions in this guide. Retain each actual run identity, source locations and original replies. Keep the target manuscript's grade, preferred outcome and current scores out of the calibration handoff.

| Step | Required work |
| --- | --- |
| D01 | Specify jurisdiction, discipline, subfield, degree level and relevant contribution types. Record uncertainty and alternatives. |
| D02 | Inspect the official classification or discipline passport. Where a jurisdiction uses another system, record applicable ministry, accreditor, society or degree sources and their authority. |
| D03 | Identify the field's research objects, questions and boundaries. Locate each official or disciplinary basis. |
| D04 | Identify suitable theories, methods and evidence, including alternatives. Map proof, descriptive work and causal designs to the claims each can support. |
| D05 | Inspect representative primary papers, theses and documented scholarly traditions. Record which exact sections, artifacts or results you saw and access limits. |
| D06 | Propose criteria that identify a distinct scientific contribution in the field. Track an institution's or individual's scholarly interests in the institutional profile. |
| D07 | Describe six observable anchors, from 0 through 5, for each criterion. Reserve `NE` for unverified or unavailable evidence and explain the missing item. Link each criterion to relevant A or E items for evidence traceability. |
| D08 | Apply the draft anchors to at least two distinct external works, including a contrast or boundary case. Record exact locations, scores or `NE`, interpretation and any change to the draft. Keep the target manuscript outside the benchmark set. |
| D09 | Give the council the sources and draft. Have it check scope, anchor clarity, calibration coverage, conflicts and leakage between layers. Save the recommendation. Obtain the owner's explicit approval of the exact profile before adopting it. |

The ordinary universal review can continue while discipline calibration is pending. Revisions to a profile get a new version. Compare manuscripts under the same profile ID, version and SHA-256. If the approved profile changes, repeat both evaluations on the same new profile before comparing the numbers. Keep the earlier records available under their original scales.

## Record and verify

Use the [profile template](profiles/profile-template.md). Store the discipline profile and recorded approvals in the authorised review workspace. After council and owner approval of the exact candidate bytes, keep the frozen JSON with its separately recorded approval evidence. The checker verifies structure, calibration coverage and recorded hashes. The reviewer verifies authorship, source interpretation and actual approvals.

```sh
python scripts/discipline_profile.py check profile.json
python scripts/discipline_profile.py check profile.json --approval profile-approval.json
python scripts/discipline_profile.py compare original-profile.json revision-profile.json --approval profile-approval.json
```

For each applied criterion record a 0–5 score or `NE`, a reason and a location in the exact manuscript. Report them alongside the profile pin. Apply only a discipline summary formula that was explicitly approved in advance, if the profile contains one. The universal scorer takes no discipline-fit or venue-readiness points as input.

The optional `discipline_profile` entry in `review.json` records `profile_id`, `version`, `profile_sha256`, `council_evidence_id` and `owner_evidence_id`. Record a separate `profile_id`, `version` and `profile_sha256` in `institution_venue_profile` when applying a documented readiness profile. Leave the corresponding entry null when no profile was applied and record the reason in `report.md`.

## Institution and venue

For the specific review event, record the institution, venue or committee, degree or article type, source and exact locator, version or effective date, verification date and applicability. Classify each item as a formal requirement or documented contextual preference. Check formal requirements individually as met, unmet, unknown or not applicable, with the supporting artifact or pending evidence. Use a scholar's verified publications for optional context. Attribute any inference about scholarly priorities to the material inspected.

The first pilot is scoped to international-trade contributions within Russian specialty 5.2.5. It includes a separate RUDN context and awaits approval for formal use. [World Economy 5.2.5 draft](profiles/world-economy-5.2.5.md) · [Draft JSON](profiles/world-economy-5.2.5.json)
