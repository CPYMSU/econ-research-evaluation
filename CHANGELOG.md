# Changelog

## 4.8.1, 2026-12-31

- Correct the page on joins between chapters. It said that great works rarely derive them. Koopmans, Mirrlees, Ostrom and Arrow derive most of the joins that were read, while North and Nash derive few.
- Quote three more joins, two by Mirrlees and one by Kuznets.
- Take Research Kingdom 4.8.1 into `skills/econ-paper-review/research-kingdom`. Rules, programs and the score policy have not changed.

## 4.8.0, 2026-12-31

**Readers forget the cases and keep the understanding**

- Cover all places, firms, years and figures and read what is left. When a paper, thesis or book then teaches nothing, or only what its readers expected, two editors can reject it on the new ground `REMAINS`.
- Carry out seven audits in every reading of the Taste desk: the theory without its cases, the task of each case, the system, the feedback, the joins between chapters, the gain in knowledge, and the openings and endings. The report shows them in one table.
- Name the claim that the work puts first before any question is answered.
- Let the theory lead and the example serve. A new page shows how, and `read_theory.py` shows any text without its cases or by its openings and endings alone.

**The Taste desk reads a thesis or a book as one work**

- Ask what each chapter carries, whether the joins are derived and what only the whole proves. A stack of separate studies is rejected on the ground `COLLECTION`. Each study may still go to the desk alone.
- Compare long works with an atlas of dissertations and books by laureates, and with joins quoted in the words of laureates and their students.

**Copy**

- Take Research Kingdom 4.8.0 into `skills/econ-paper-review/research-kingdom` and write all agents again. Records of the Taste desk from 4.5.0 count as papers without the audits. The score policy has not changed.

## 4.5.0, 2026-12-31

**Several studies become one thesis or one book**

- Draw the system before the chapters and put every study on the arrow that it carries. An arrow without a study is research that is still missing.
- Derive every join from two explanations that the earlier finding leaves open, the question that tells them apart and the passage of the next study that decides.
- Look in four places for a proposition that only the whole can prove, and try to break it in five ways.
- Keep exploratory findings and failed predictions out of the premises. Count two studies of the same event as one witness.
- Let two fresh readers test the joins and the order.
- `long_form.py` compares every quotation with its source and writes a report in English or in Traditional Chinese. The report names the step to close first and the sentences of the manuscript that have to change.

**Copy**

- Take Research Kingdom 4.5.0 into `skills/econ-paper-review/research-kingdom` and write all agents again. A review of a collection of papers now also checks every join and the proposition of the whole. The rules for a single paper and the score policy have not changed, and earlier records stay valid.

## 4.4.0, 2026-12-31

**Every reader gives an opinion and advice**

- End every reading of the Taste desk in a complete report, whether the paper goes on or is rejected. It says what stands, where the thinking stopped, which question comes next, what would answer it, and what the author would learn if the explanation turned out to be wrong.
- Ask one question about this very paper for every level that is still missing.
- Let each editor and each institute give an opinion and one to five pieces of advice of its own, before it sees the others. The three opinions stand side by side in one file and are never merged.
- Write the reports in English or in Traditional Chinese.
- Make the rules for the questions 05 and 08 and for level VI clearer. The score policy has not changed.

**Copy**

- Take Research Kingdom 4.4.0 into `skills/econ-paper-review/research-kingdom` and write all agents again. Records of the Taste desk from 4.3.0 have to be filled in again. Review plans made before this version are checked as before.

## 4.3.0, 2026-12-31

**How far does the paper go, and why does it stop there?**

- Let the editor read with five questions, from why the world is as it is to the futures that are being closed today.
- Find out which of twelve levels a paper contains, whether each grows out of the one before, where the chain ends and for which reason. A paper that ends before anybody judges or chooses is rejected. The record of the desk checks the chain.
- Find the force that moves a system, the force that holds it and the point of no return. A page on system dynamics follows the collapse of the northern cod through its records, and `tipping.py` shows a well-known model in which the yield still rises after the limit has been passed.
- Separate five forces that often lie in different hands, let the force end at different dates in the analysis, and ask whether those who wanted to prevent the outcome pushed it.
- Date the day on which a choice was gone and the day on which people noticed, and explain the distance.
- Use all of this as a standard of taste and as a way of writing. The levels and forces are questions and no form to be filled in, and their names stay out of the paper.
- Treat a system that always returns as a discovery of equal rank when the work shows which force protects it.
- Ask for this proof in the third statement on the system, under the new score policy `earned-score/4`. Scores under earlier policies keep their scale and cannot be compared with new ones.

**Phenomena and judgment**

- Let the Taste desk ask eight questions in four links: fact, judgment, system and evidence. A work in which one link has no answer is rejected. The ground is `ORIGIN` when nobody judged or chose, and `EVIDENCE` when the mechanism that the work puts first appears only in its model.
- Never answer for the author. Every yes needs a passage, and what the author did not study earns nothing.
- Reject only after reading the whole manuscript.

**Copy**

- Take Research Kingdom 4.3.0 into `skills/econ-paper-review/research-kingdom` and write all agents again. Records of the Taste desk from 3.9.1 have to be filled in again.

## 3.9.1, 2026-12-31

**Is this worth reading?**

- Let an editor read the title, the abstract, the introduction and the conclusion before any review. The editor writes the idea without its names, follows the argument and compares it with fifty core ideas of economics and complex systems.
- Let the Institute of Scholarly Taste reject a work that only reports a phenomenon or whose steps do not fit. Its Taste score is 0, no review follows, and it receives no grade. A rejection takes two editors who read alone and quotes the exact place of the fault.
- Require the record of the desk for every new review plan (`institute_review.py plan --desk`).

**Taste comes first**

- Tell economics from a market survey. A fact earns its place when it decides between two explanations, and an undecided result calls for better reasoning and never for a longer list of cases.
- Point to sentences crowded with figures in `sentence_check.py scan`.

**Copy**

- Take Research Kingdom 3.9.1 into `skills/econ-paper-review/research-kingdom` and write all agents again. The twenty statements of each institute and their points are those of 3.7.0.

## 3.8.0, 2026-12-31

**No result is left at its verdict**

- Analyse every failed or undecided test: why the result came out this way, where the effect should appear and what follows. A sentence that only gives the verdict is not finished.
- Let the abstract state the theoretical finding, what is new, the contribution and the wider inference. It never reports a failed or open test. A claim that a test limits is narrowed until it is true, and the body gives the numbers.
- Refuse a review that asks for a sentence announcing a verdict. `sentence_check.py gate` stops a text that contains one.

**Copy**

- Take Research Kingdom 3.8.0 into `skills/econ-paper-review/research-kingdom` and write all agents again. The scoring rules are those of 3.7.0.

## 3.7.0, 2026-12-31

**The system has to be proven**

- Give the verdict `SYSTEM` only to a work whose analysis proves the system and whose question, main result, explanation and conclusion all rest on this proof. A result that touches a system on the way and a wise last sentence count for nothing.
- Ask what separate decisions do to a whole on which many people depend or in which they live. The work shows this whole with the interaction and without it, gives the rule behind the difference, and proves how the whole changes what people do next.
- Decide with two tests. Let the object stand alone, and the argument has to fall. Take the object out of the widest claim, and a stranger still has to learn from it.
- Divide the Taste sum of a `PHENOMENON` by two. In 3.6.0 it was capped at 48, so Taste scores of the two versions cannot be compared.
- Tell the author which proof is missing, how the argument would have to be rebuilt and which real paper gives such a proof on which page. Never offer a closing sentence as the way out.

**Real papers as examples**

- Replace the invented positive examples. The core proposition now follows *Why Do People Stay Poor?* by Balboni and others (2022) through the seven moves, with the pages on which each step is proven. Weak examples stay invented and say so.
- Carry `system-papers.md` of Research Kingdom. It follows seven subjects through real papers, names the place of every link and shows how to find such a paper in another field.

**Copy**

- Take Research Kingdom 3.7.0 into `skills/econ-paper-review/research-kingdom` and write all agents again.

## 3.6.0, 2026-12-31

The plugin takes the number of the Research Kingdom version that it carries.

**A higher bar**

- Ask of every work whether it ends at how an economy runs or at its own object. A work that describes a phenomenon and a remedy receives the verdict `PHENOMENON`, a Taste score below 50 and no formal grade, and the report opens with this finding.
- Lock a benchmark of the greatest works of the field and of the strictest proof into every plan. When no preset fits, two agents build one alone and a third tries to bring every entry down. Until then every score stays provisional.
- Count each score from twenty statements that need a quoted passage, let a second reader decide the same statements, and estimate the expected influence beside the score.
- End the seven moves of the core proposition with what people now understand about how such markets run. Advice can stand beside this sentence and never in its place.

**One source for every rule**

- Carry an exact copy of the Research Kingdom Skill in `skills/econ-paper-review/research-kingdom`. The record `research-kingdom.json` holds its version, its commit and the SHA-256 of every file. A review needs no second installation. The entry page of the copy is called `ENTRY.md`, so the folder remains one Skill for every tool.
- Write 27 agents from the roles of that copy and from `references/economics-roles.md`, and add the four roles that exist only here. Twelve of them are new to this plugin, among them the leads of Scientific Assessment and Research Advancement. `scripts/shared_skill.py` takes the copy, writes the agents and checks both, and `self_test.py` runs the check.
- Leave the user's notes out of every agent with `omitClaudeMd: true`.
- Read the committee workflow, the instructions of the Chair, the author brief, economic reasoning, the Nobel cases, the personnel registry, the revision decisions and their four templates in the copy. The older pages of this repository on these subjects are gone. Release v2.0.2 keeps them.

**Pages**

- Rewrite the entry page, the assessment page, the core proposition, the role examples, the report template, both front pages and both architecture pages. Add a Chinese page on the standard, the benchmark and the scores.
- Install with one line, `/plugin install econ-research-evaluation --marketplace CPYMSU/econ-research-evaluation`.

## 2.0.2, 2026-12-04

- Require a zero-tolerance paragraph check before authorized writing handoff and again after the chair integrates the draft.
- Convert material qualifications into evidence-linked conditions and implications, and remove empty defensive wording from writing and review reports.
- Pin current whole-manuscript review to Research Kingdom v2.0.2.

## 2.0.1, 2026-12-04

- Use the shared Research Kingdom v2.0.1 route for current whole-manuscript reviews.
- Preserve seven ordered proposition moves with one sentence per move by default and follow explicit author and venue format requirements.
- Align the complete worked-example handoff and check whether the evidence supports each inference about outcomes and feasible alternatives.

## 2.0.0, 2026-12-04

- Align the Skill and Claude plugin release with Research Kingdom v2.0.0, including the three-institute verifier and core-proposition references.

## 1.12.1, 2026-12-04

- Use Research Kingdom v1.10.1. Keep standalone proposition approval out of read-only scoring decisions.
- Align the bilingual formal-writing handoff with complete authorized examples and the seven-sentence composition workflow.

## 1.12.0, 2026-12-04

- Route whole-manuscript evaluation by default through Research Kingdom v1.10.0 and the current Three-Institute protocol. Read-only assessment works with an approved, candidate or absent core proposition.
- Give scholarly interpretation its own read-only authority. Reserve confirmed proposition, applicable author guidance and revision authorization for composition.
- Use manuscript-only lead dispatch, retained native Agent replies and sealed handoffs. Show execution, scientific status and assessed scope separately, with a provisional mean for three supported and equally scoped numeric readings.
- Require `--historical` and the original rubric markers on the weighted scorer CLI. Preserve the previous arithmetic and retained data.

## 1.11.0, 2026-12-04

- Use Research Kingdom v1.9.0 for current full scoring. Bind scores to a comparison scope and require explicit findings on indispensable evidence.
- Separate out-of-scope checks from missing evidence. Use matched primary comparators for full scoring and offer a separately scored peer benchmark only on request and with verified comparable reviews.
- Use the canonical English names and academic titles of fictional AI personas in the institutional and Agent charts. Link each native and portable Agent to a task-specific worked example for use after any independent first reading.

## 1.10.2, 2026-12-04

- Add bilingual institutional and Agent organization diagrams. Show the three shared scoring leads, the native Claude Code review and calibration roles, and how the Creative Committee hands an authorized revision to the writer.

## 1.10.1, 2026-12-04

- Add an architecture diagram to the project overview and publish detailed English and Traditional Chinese architecture guides. Document the economics roles, Research Kingdom integration, evidence and score handoffs, author authority, and the requirements for real independent Agent sessions.

## 1.10.0, 2026-12-04

- Route current full scoring through Research Kingdom v1.8.0. Specialists submit independent evidence-linked interpretations. Institute leads issue separate holistic judgments after comparing the manuscript with relevant primary research.
- Report the equal-weight composite for three assessed scores. A failed or unresolved material scientific gate holds the grade. Retain prior method editions and worksheets for pinned replay.

## 1.9.1, 2026-12-04

- Have the core proposition specialist and Chair test independent scholarly interpretations against the evidence and document the judgment those interpretations change.

## 1.9.0, 2026-12-04

- Record the chair's review decisions in a standalone, versioned reviewer revision-opinions file before editing an existing manuscript. Bind the exact plan to the writing handoff and verify adopted and adapted items at their locations in the new draft.

## 1.8.0, 2026-12-04

- Align native and portable Agent assignments with the Research Kingdom V1.1 personnel registry while preserving technical names and historical replay.
- Deepen joint economic interpretation through differences in beliefs, choices and outcomes, including feedback and indirect effects. Keep T01–T06 independent of the Chair's holistic taste score.
- Route requested three-institute assessments through Research Kingdom v1.6.0. The plugin's academic scorer continues to use method edition 1.6.

## 1.7.5, 2026-12-03

- Require a connected seven-sentence argument for new or revised core propositions in papers, dissertations and research syntheses. Review the economic substance, evidence and reasoning sentence by sentence, including the move from mechanism to deeper theory and from theory to practical judgment.
- Apply the structure through the committee and reviewer roles. Preserve author approval, the number-free abstract convention and method edition 1.6.

## 1.7.4, 2026-12-03

- Check cross-finding and cross-study syntheses in the chair's second turn. Trace how findings support a linked economic explanation and use a fresh passage-only reading when available to catch material gaps before drafting.
- Pin the English and Traditional Chinese committee guides to Research Kingdom v1.0.3.

## 1.7.3, 2026-12-03

- In the chair's joint interpretation, compare what sustains an observed outcome, how actors might respond when a relevant condition changes, and what broader economic judgment the evidence supports. Use the result to guide chapter emphasis.
- Pin the English and Traditional Chinese committee guides to Research Kingdom v1.0.2.

## 1.7.2, 2026-12-03

- Apply the permanent prohibition of defensive prose to evaluation reports and manuscript writing. Address detached caveats in high-level syntheses and link essential qualifications to the claims they affect.
- Pin the English and Traditional Chinese committee guides to Research Kingdom v1.0.1.

## 1.7.1, 2026-12-03

- Point the English and Traditional Chinese committee guides to Research Kingdom v1.0.0.

## 1.7.0, 2026-12-03

- Add an author requirements liaison and a versioned author guidance record for each creative committee run.
- Discuss new or materially changed guidance after independent readings. Retain the author's confirmation and the committee's disposition of each applicable item.

## 1.6.9, 2026-12-03

- Retire L07 from current language scoring and record consequential style observations as advice. The five remaining weights use a basis of 75 in method edition 1.6.
- Assess L04 by paragraph or argument unit, with paragraph scores in the optional detailed worksheet. Pinned earlier editions use their original scoring units and weights.

## 1.6.8, 2026-12-03

- Retire L01 from current language scoring in method edition 1.5. The remaining six criteria keep their relative weights and use a weight basis of 85. Use Q-T2 for material ambiguities that remain in context.
- Preserve edition 1.4 diagnostic replay and earlier historical L/Q/W gates.

## 1.6.7, 2026-12-03

- Begin each current full evaluation and manuscript draft with the exact author-approved core proposition in its own versioned file. Preserve prior versions, present any proposed change for explicit author confirmation, and develop the approved proposition throughout the paper.

## 1.6.6, 2026-12-03

- Prohibit defensive prose in the creative workflow. State supported findings and implications directly. Keep essential qualifications at the claims they change and discuss other limits in the methods or discussion.

## 1.6.5, 2026-12-03

- Draft abstracts as economic arguments. Describe findings and limits in words by default, with exact numerical evidence in the body, tables or appendix. Close with the economic judgment the study changes.

## 1.6.4, 2026-12-03

- Pin the public Core Proposition Writing Library V1.1 in the English and Traditional Chinese committee guides. The 20 existing studies now have rewritten bilingual examples with matching reasoning and evidence. Each case retains its source record and original verification scope.

## 1.6.3, 2026-12-03

- Give each specialist an independent first reading and qualitative editorial judgment. The abstract, core proposition and introduction roles each write in their own voice before the chair integrates their findings.
- Point the creative workflow to optional writing examples and explain how theory and empirical evidence support different contributions. The seven reasoning functions can be used in any order. Method edition 1.4 and author authorization continue to apply.

## 1.6.2, 2026-12-03

- Make the abstract the reader-facing expression of the supported core proposition. Settle the claim, strongest evidence and scope in the abstract before extending the argument through the body and conclusion.
- Have the chair lead the joint economic interpretation before specialists draft prose. Use the same proposition throughout the paper. Method edition 1.4 and writing authorization continue to apply.

## 1.6.1, 2026-12-03

- Start the chair's first reading in a fresh context using the locked manuscript alone. Save the exact reading and timestamp before the same chair receives specialist contributions and other evidence. Mark the conclusion provisional if the two-turn handoff cannot be established.
- Require a manuscript identifier, version, exact location and verified verbatim excerpt for each T01–T06 YES. Route unsupported YES judgments in reviewed text to the chair as NO for targeted-revision triage.
- Preserve frozen protocols, specifications and original Confirmatory and Post-hoc classifications when reframing. Require separate prospective registration and authorization for new confirmatory work. Continue using method edition 1.4.

## 1.6.0, 2026-12-03

- Adopt the MK V2.6 creative workflow with a separate eighth role, the Chairman of Economic Judgment & Scholarly Taste. The core specialist convenes the seven specialists. The chair reads the work independently, hears their findings and decides the final academic expression.
- Deliver the chair's eight-part conclusion and record six independent evidence-based judgments covering the core claim, economic mechanism, language, reader insight, social actors and audience fit. Leave unsupported judgments unassessed. Continue to use method edition 1.4 and the existing scientific and writing authority rules.

## 1.5.0, 2026-12-03

- Adopt the final MK V2.5 separation of academic evaluation and creative authority. Evaluation is read-only. Seven autonomous specialists jointly interpret the whole locked manuscript before any separately authorized new version.
- Method edition 1.4 records substantive G decisions, preserves the original weighted scores, and offers optional L, Q and W diagnosis. Earlier locked reviews retain their original calculations and outcomes.

## 1.4.0, 2026-12-02

- Update the Economic Judgment & Scholarly Taste Committee to J-V1.1 with the 2007–2026 Economics Prize cases, the supplemental 2006 case and eight qualitative research directions.
- Use relevant cases after the Committee records its independent first reading and core proposition. Document the shared economic mechanism, the evidence boundary and the smallest useful recommendation. Use the closest studies to judge originality.

## 1.3.0, 2026-12-02

- Require FR-V1.0 before recommending readiness on a complete manuscript review. It evaluates the explicit core claim, real-world significance, whole-manuscript comprehension and material compression or logic jumps.
- Implement MK V2.5 W-V1.0. Check six narrative requirements and trace each required claim to its manuscript placements. Apply the same severity for equally consequential underclaiming and overclaiming.
- Add separate Auditor, authorized Writer, and Council stages, a versioned Claims & Boundaries Ledger and two-direction verification records. Formal V2.5 text acceptance requires L, Q and W PASS with independent reader evidence. Academic weights and historical replay use the existing rules.
- Add the independent Economic Judgment & Scholarly Taste Committee and its J1–J7 qualitative report. Require authorial we in authorized English manuscript drafting and revision.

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
