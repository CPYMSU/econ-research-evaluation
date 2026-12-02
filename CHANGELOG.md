# Changelog

## 1.2.0, 2026-12-02

- Add independent conclusions for universal research quality, discipline fit and institution or venue readiness. Preserve the universal scoring protocol and hard gates.
- Add discipline researcher and council reviewer roles, a D01–D09 calibration guide, and version and approval tracking for comparisons.
- Bundle a World Economy 5.2.5 draft profile with separately documented RUDN context. Add a standalone profile validator and focused tests.

## 1.1.0, 2026-12-02

- L-V1.1 uses a fresh independent reader Agent for the formal comprehension test. A separate reviewer grades its six answers against a key fixed before the run.
- Review records bind the Agent's run to the assessed manuscript hash and record the reader's independence and input scope.
- Bundled scoring supports historical L-V1.0 records under their original rules.
- The README introduces the author and his research program on linking microeconomic decisions to aggregate outcomes.

## 1.0.0, 2026-12-02

First public method edition, based on the MK Research Evaluation system V2.4 / L-V1.0 / Q-V1.0.

**Added:**
- The skill `econ-paper-review`, with three modes: core proposition, full review and sentence-level audit.
- Five review agents: `core-proposition-reviewer`, `novelty-comparator`, `figure-reviewer`, `statement-auditor` and `reader-prescreen`.
- The rules in English, with the Chinese original.
- Review templates.
- A standard-library scorer with 15 synthetic self-tests.
- The statement-validity audit (Q-V1.0): eight types of invalid statement, six tests applied to every sentence, and a zero-defect gate.

**Not included:** the private research-management rules, the author's list of works, and manuscript-specific review records.
