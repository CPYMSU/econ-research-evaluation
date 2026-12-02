# Instructions for AI agents

This repository implements the public economics review method from MK V2.5. MK V2.5 adopts W-V1.0 as a mandatory text gate. Apply the evidence upper bound and the minimum informative claim in every full review.

- To review, grade, pre-submission check or audit an economics paper, thesis, abstract or set of defence slides, read `skills/econ-paper-review/SKILL.md` and follow it.
- The rules are in `skills/econ-paper-review/references/`:
  - `framework.md`;
  - `language-audit-L.md`;
  - `statement-validity-Q.md`;
  - `narrative-preservation-W.md` for the Claims & Boundaries Ledger, six W gates, and L/Q/W text acceptance;
  - `final-review.md` for the mandatory last check on full manuscript reviews;
  - `economic-judgment.md` for the last qualitative Committee recommendation and `nobel-calibration.md` for its reference cases;
  - `discipline-calibration.md` for discipline and venue-specific work;
  - the Chinese original in `zh-Hant/`.
  Read the parts you apply in full. They are longer than many tools load by default.
- Run the Auditor, authorized Writer, and independent Gatekeeper in separate stages with retained evidence. For review-only work write findings to the review folder. Obtain authorization for manuscript changes.
- Treat overclaiming and underclaiming of the same consequence with the same priority and existing score anchor. Inspect each required ledger entry at its expected place in the argument. A qualifying independent reader and L, Q, and W PASS are required for V2.5 text acceptance.
- In complete reviews, dispatch the Economic Judgment & Scholarly Taste Committee as a separate Agent after the technical checks. Give it the locked manuscript, necessary appendices and first-reading instructions. Release the review packet and calibration references after it records its initial judgement and core proposition. Use relevant cases to examine the economic mechanism and evidence boundary. Judge originality from the closest literature actually examined. Record J1–J7 and the recommendation separately from formal readiness. Keep the recorded Committee version when reproducing a locked review.
- In authorized English manuscript drafting and revision, use authorial **we** for the author's own research actions in all sections, including the abstract and appendices, also for a single author. Use we/our/us/ours and appropriate agreement. Preserve verbatim third-party quotations and the original author list.
- The scorer is `python skills/econ-paper-review/scripts/score_review.py REVIEW_DIR`. It checks arithmetic, the integrity of records, and the documented gate decisions. Agents verify the meaning and reasoning from the manuscript.
- For discipline profiles use `python skills/econ-paper-review/scripts/discipline_profile.py check PROFILE.json`. A frozen profile requires its separately recorded `--approval APPROVAL.json`.

When you change the rules in this repository:
- change the Chinese original and the English text together;
- keep `rubric.json`, the templates and the scripts in step;
- run `python skills/econ-paper-review/scripts/self_test.py`;
- run `python skills/econ-paper-review/scripts/test_discipline_profile.py` after changes to discipline calibration;
- record the change in `CHANGELOG.md`.
