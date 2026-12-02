# Instructions for AI agents

This repository holds a standard for evaluating economics manuscripts.

- To review, grade, pre-submission check or audit an economics paper, thesis, abstract or set of defence slides, read `skills/econ-paper-review/SKILL.md` and follow it.
- The rules are in `skills/econ-paper-review/references/`:
  - `framework.md`;
  - `language-audit-L.md`;
  - `statement-validity-Q.md`;
  - `final-review.md` for the mandatory last check on full manuscript reviews;
  - `discipline-calibration.md` for discipline and venue-specific work;
  - the Chinese original in `zh-Hant/`.
  Read the parts you apply in full. They are longer than many tools load by default.
- The files in `agents/` describe independent review passes. Run them separately so that their judgements stay independent.
- Do not modify the manuscript under review. Write only to the review folder.
- The scorer is `python skills/econ-paper-review/scripts/score_review.py REVIEW_DIR`. It checks arithmetic and structure, not meaning.
- For discipline profiles use `python skills/econ-paper-review/scripts/discipline_profile.py check PROFILE.json`. A frozen profile requires its separately recorded `--approval APPROVAL.json`.

When you change the rules in this repository:
- change the Chinese original and the English text together;
- keep `rubric.json`, the templates and the scripts in step;
- run `python skills/econ-paper-review/scripts/self_test.py`;
- run `python skills/econ-paper-review/scripts/test_discipline_profile.py` after changes to discipline calibration;
- record the change in `CHANGELOG.md`.
