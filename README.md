# Economics Research Evaluation Framework

**Which claims can your evidence support?**

An agent skill for reviewing economics papers and theses before submission or defense. It checks whether the evidence supports the paper’s claims, compares its contribution with the closest literature, and shows where readers might lose the argument or miss its real-world significance.

Developed by Peiyuan Cai, an economics researcher at RUDN University. [Author and research](#author-and-research)

| When to use it | What the reviewer returns |
| --- | --- |
| Check a causal claim in an empirical economics paper | The claim, its evidence type, the inference the design supports, and a suggested revision |
| Compare your contribution with the closest literature | The closest work examined, what your paper adds, and the limits of the comparison |
| Review a journal submission or thesis | A core proposition, rubric scores, open checks, and prioritized revisions in `report.md` |
| Calibrate for a specialty or defence | A source-backed 0–5 discipline rubric and a separate checklist for the institution or venue |

> Review the Results section of `paper.pdf`. Which claims imply causality, and what can the study design actually establish?

In this fictional example, the Results section says “The subsidy increased employment.” Table 2 gives a simple comparison between recipients and nonrecipients. The report cites the sentence and table, classifies the result as an association, and suggests “Subsidy receipt was associated with higher employment.”

[Install in Claude Code](#install-in-claude-code) · [Use with Codex](#other-ai-tools) · [View the report template](skills/econ-paper-review/templates/report.md)

## Review workflow

The framework includes the `econ-paper-review` skill, manuscript review and calibration roles, review templates, and Python checks. The same versioned criteria apply when reviewing a revised manuscript.

It asks five questions of every manuscript:

- **What is the core proposition?** One paragraph that runs from the idea through the method, evidence, mechanism and boundary to its value for the real economy.
- **Is it valuable and new?**
  - Six academic scores.
  - Novelty is judged against the closest literature the reviewer actually read.
  - Figures are judged by looking at them.
- **Is it sound?**
  - Five hard gates that no score can offset: integrity, theory, evidence match, compliance and verifiability.
  - A declared verification depth.
- **Can a reader follow it?** A sentence-by-sentence language and argument audit, with an independent Agent reader test.
- **Does every sentence deserve its place?** A statement-validity audit: no wrong, meaningless, circular, over-abstract or functionless sentence survives to the final version.

A full review ends with an independent Economic Judgment & Scholarly Taste Committee. It reads the manuscript before seeing prior scores, then tests that first reading against the evidence. Its qualitative recommendation explains what a reader gains, which changes are necessary, and when to stop. W-V1.0 checks whether each required finding and qualification is preserved. Text acceptance requires L, Q, and W to pass. [Narrative and claim preservation](skills/econ-paper-review/references/narrative-preservation-W.md) · [Final Committee](skills/econ-paper-review/references/economic-judgment.md)

Committee V1.1 uses the 2007–2026 Economics Prize cases to calibrate scholarly judgment after an independent first reading. It looks for comparable ways of framing a question, explaining a mechanism or testing a claim. The 2006 case supplements the collection. [Case index](skills/econ-paper-review/references/nobel-calibration.md)

For a review tailored to a discipline or venue, the report presents three independent conclusions.

| Layer | What the report shows |
| --- | --- |
| Universal research rubric | Academic quality, with the existing weights and hard gates |
| Discipline-specific rubric | Fit against a versioned 0–5 scale calibrated on external work and approved by the council and owner |
| Institution and venue profile | Readiness against the documented requirements of the thesis committee, journal or other venue |

Start with the calibration guide or inspect the World Economy pilot. The pilot includes a draft for Russian specialty 5.2.5 and separate RUDN context. [Calibration guide](skills/econ-paper-review/references/discipline-calibration.md) · [World Economy 5.2.5 draft](skills/econ-paper-review/references/profiles/world-economy-5.2.5.md)

## What it checks

| Part | What | Scale |
| --- | --- | --- |
| CP01–CP06 | Core proposition: proposition, method, evidence, mechanism, boundary, value | sufficient / partial / missing |
| A01–A06 | Journal paper: core idea 25, novelty 20, real-economy significance 20, empirical evidence 15, methods 10, visualisation 10 | 0–100 |
| N01–N05 | Novelty against the closest literature | 0–100 |
| V01–V05 | Figures: phenomenon, mechanism, statistical results, completeness of evidence, visual quality | 0–100 |
| E01–E16, C1–C3 | Thesis: the whole work and three functional chapters | 0–5 |
| G1–G5 | Hard gates: integrity and data, theory, evidence match, compliance and independent contribution, verifiability | PASS / FAIL / UNKNOWN |
| R0–R3 | Verification depth actually reached | — |
| L01–L07 | Language and argument quality, unit by unit | 0–4 per unit, 0–100 per dimension |
| Q01–Q08, Q-T1–Q-T6 | Statement validity: six tests on every sentence | zero confirmed defects |
| FR-V1.0 | Final manuscript review: claim, significance, comprehension and expression | PASS / FAIL / UNKNOWN |
| J1–J7 | Independent judgement of economic value, evidence and reader takeaway | Qualitative recommendation |
| W01–W06 | Narrative and claim preservation, including supported content missing from the draft | PASS / FAIL / UNKNOWN |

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
- No high score offsets a failed gate, an open serious defect or an invalid sentence.
- A fresh reader Agent sees only the manuscript and six fixed questions. A separate reviewer scores its answers. The test requires at least 11/12 and full credit on each critical question.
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

- "Review paper.docx as a journal paper."
- "What is the core proposition of thesis.pdf?"
- "Audit the introduction of draft.md sentence by sentence for language and statement validity."
- "Propose a discipline rubric for a doctoral thesis in international trade economics and record the committee requirements separately."

You can also call the skill directly: `/econ-research-evaluation:econ-paper-review path/to/paper.pdf`.

For a full review, the skill:
1. creates a review folder from the templates;
2. hands independent judgements to five agents: `core-proposition-reviewer`, `novelty-comparator`, `figure-reviewer`, `statement-auditor` (one per section) and `independent-reader`;
3. merges their worksheets;
4. runs the scorer;
5. freezes the Auditor's ledger, runs the Writer separately when revisions are authorized, and verifies W and FR;
6. records the independent Committee's first reading, reconciliation with the reviewed evidence, and any relevant quality calibration;
7. writes `report.md`.

A full sentence-by-sentence audit of a long paper takes many agent runs. For a quick result, ask for the core proposition or audit one section.

## Other AI tools

For Codex, install the skill into your current project with GitHub CLI.

```sh
gh skill install CPYMSU/econ-research-evaluation econ-paper-review --agent codex
```

You can also copy `skills/econ-paper-review` into the project’s `.agents/skills/` directory. With a full checkout, use `agents/` for separate manuscript review and calibration runs. The root `AGENTS.md` points to the rules.

## The scorer

```
python skills/econ-paper-review/scripts/score_review.py REVIEW_DIR --output score.json
python skills/econ-paper-review/scripts/self_test.py
python skills/econ-paper-review/scripts/discipline_profile.py check PROFILE.json --approval APPROVAL.json
```

Both scripts use the Python standard library. The universal scorer checks arithmetic and worksheet structure. The discipline checker verifies the profile and approval record and can compare the exact rubric used for two reviews. Reviewers record the rationale and evidence for each judgement.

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

Method edition 1.3 implements the author's MK Research Evaluation V2.5. It includes W-V1.0 narrative and claim preservation, the FR-V1.0 manuscript synthesis, and the qualitative Committee recommendation. The L-V1.1 independent Agent reader test and discipline and institution calibration also apply. Release 1.4.0 adds the J-V1.1 reference cases for new Committee reviews.

The Chinese original is `skills/econ-paper-review/references/zh-Hant/evaluation-framework.zh-Hant.md`. Where the English and the Chinese differ, the Chinese text governs.

## Licence

- **Code** (scripts, templates, JSON files): MIT. See [LICENSE](LICENSE).
- **Rule text and documentation** (Markdown files): CC BY 4.0. See [LICENSE-docs.md](LICENSE-docs.md). Credit: "CPYMSU, Economics Research Evaluation Framework".

## Citation

Cai, Peiyuan (CPYMSU). (2026). *Economics Research Evaluation Framework*, method edition 1.3.

https://github.com/CPYMSU/econ-research-evaluation

[Traditional Chinese documentation](README.zh-Hant.md)
