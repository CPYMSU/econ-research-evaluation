# Instructions for AI agents

This repository implements the final MK V2.5 separation of academic evaluation and creative authority. Start with `skills/econ-paper-review/SKILL.md` and read the applicable rules in full.

- **Evaluate** when asked to assess, score, check readiness, extract the central claim, or review a new version. Evaluation is read-only for manuscripts and research artifacts. Deliver findings with evidence and scope. Keep scores, diagnoses and governance records separate. Assessment cannot initiate writing or a revision loop.
- **Convene the Creative Committee** when jointly interpreting, integrating, drafting or revising a manuscript is requested. The core proposition chair and six specialists read the same complete version and consult the applicable evidence. Their integrated judgment governs the proposed manuscript content. Scores and evaluation suggestions are optional input. Evidence, mathematical truth, research integrity and ethical obligations remain binding.
- **Write a separate new version** only with user authorization, using the integrated result of the seven specialists. Keep the original manuscript and evidence intact. Record the source and output versions. Use authorial **we** in English drafting and revision, including single-author abstracts, main text and appendices. Preserve quotations and actual authorship.
- **Use current or historical evaluation rules by recorded method edition.** Method edition 1.4 uses the existing academic weights and substantive G requirements. L/Q/W and reader checks are diagnostics. Replay earlier locked reviews and earlier scientific and governance records from their pinned source and rule versions.

The scorer is `python skills/econ-paper-review/scripts/score_review.py REVIEW_DIR`. Its current output covers academic arithmetic, optional language scores and recorded scientific status. Use `--unit-diagnostics` for optional sentence records. The scorer supplies no authority to modify a manuscript or submit it. For an approved discipline profile, use `discipline_profile.py check PROFILE.json --approval APPROVAL.json`.

When changing rules, keep the Chinese and English text, role guides, templates and rubric consistent. Run `python skills/econ-paper-review/scripts/self_test.py` and record the change in `CHANGELOG.md`. Run the discipline tests when changing discipline calibration.
