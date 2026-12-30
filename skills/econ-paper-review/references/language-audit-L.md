# 14. Academic language and argument quality (L-V1.1)

> Historical method edition 1.3 reference. Apply its gates for locked reviews under that edition. Use the [current diagnostic guide](language-diagnostics.md) and the [seven-expert committee workflow](../research-kingdom/references/creative-committee.md) in present work.

This audit covers journal and conference papers (A), theses (D), and their formal abstracts, defence scripts and necessary appendices. It addresses ambiguous meaning, excessive compression, gaps in reasoning, misrepresented evidence and empty statements. Judge the quality of the text and its argument. Style alone cannot reliably establish whether an author used AI. Leave detection scores out of editing decisions. Check publication ethics and tool-use disclosure under G1, G4 and the venue's rules. Preserve factual accuracy, numbers, citations and precision when editing.

L is an independent quality score and an internal check for submission or defence. Keep it separate from A, D, N, V and the nine academic grades. For a thesis, evidence from the L audit may inform E15 and E16 on their existing 0–5 scale. Escalate substantive errors discovered through L06 under the relevant G gates, especially G2 and G3. V2.5 text acceptance requires L, Q, and W PASS. Record past submissions as historical facts. The weights and thresholds are internal and await calibration across manuscripts. [Narrative and claim preservation](narrative-preservation-W.md)

The Chinese edition governs if the versions differ. [Chinese original, section 14](zh-Hant/evaluation-framework.zh-Hant.md).

## 14.1 Five levels and seven scoring dimensions

| Level | Unit | What to check |
| --- | --- | --- |
| Sentence | Each complete sentence or propositional caption | Meaning, function, terms, wording and fidelity to the evidence |
| Sentence relationships | Adjacent sentences and necessary non-adjacent premises | The relationship, premises, inference, evidence and limitations |
| Paragraph | Each unit of argument or explanation | Local proposition, complete explanation, order and transitions |
| Section | Abstract, introduction, theory, methods, results, discussion, conclusion and other sections | The section's task, contribution to the core proposition and consistency with other sections |
| Whole work | The manuscript and its relevant supporting materials | Traceability to the core proposition, fidelity of core claims to evidence and reader understanding |

| ID | Dimension | Weight | Applicable unit and task |
| --- | --- | ---: | --- |
| L01 | Sentence clarity | 15% | Every sentence. Restate who or what is involved, what happens and under which relevant conditions. |
| L02 | Terms and reference | 10% | Every sentence using a term, variable, benchmark or referent. Locate its definition, unit or object as applicable. |
| L03 | Logical continuity between sentences | 25% | Every necessary sentence relationship, paragraph transition and section transition. Check premises, consequences and intermediate steps. |
| L04 | Link to the core proposition | 20% | Every sentence. Trace its role through a section task, local proposition or necessary boundary or method. |
| L05 | Adequacy of explanation | 10% | Every paragraph or independent unit of argument or explanation. Check that a reader with general economics training can understand its economic meaning. |
| L06 | Consistency of statements with evidence | 10% | Every checkable factual, numerical, theoretical, causal or policy claim. Preserve the evidence, conditions and uncertainty. |
| L07 | Natural and efficient language | 10% | Every sentence. Check grammar, idiom and economy of expression. Identify empty language, unhelpful compression and rhetoric. |

L03 and L04 together carry 45%. Distinguish a sentence's literal meaning (L01), its inference (L03), its purpose (L04), the completeness of its explanation (L05) and its faithfulness to evidence (L06). A defect may affect several dimensions. Count it once per unit within a dimension. Judge L07 from how the sentence reads in context. Sentence length, the number of connectives and vocabulary difficulty are insufficient on their own.

## 14.2 Lock the scope and inventory the units

1. Record the work ID, manuscript version, SHA-256, rule version, language, author, intended reader with general economics knowledge and no involvement in the research, and the materials available to review. Extract the evidence-supported core proposition (CP) using CP01–CP06. Assign local propositions B01, B02 and so on, and record T (theory), D (description), A (statistical association), I (identified causal effect) or U (unverified) evidence. Treat untested hypotheses as provisional. Record each section's task and the B-IDs it is expected to support. Definitions, literature, methods, limitations and counterevidence may support the CP indirectly. Escalate disconfirmation of the CP to the G review and the author. Preserve failed tests and the original experiments.
2. Inventory substantive titles, the abstract, main text, footnotes, figure and table titles and notes, and appendix prose that the main text relies on. Include fragments with a substantive proposition. Record exclusions and their reasons, such as bibliographic entries, bare equations, running headers without propositions and mechanical labels. Review definitions of formulas, explanations of derivations and the meaning of figures and tables. Record an unavailable appendix as missing coverage.
3. Give each unit a stable, unique ID such as `SEC02-P003-S004`, with a source prefix or `source` value for the manuscript, abstract, slides or appendix (`DOC`, `ABS`, `PPT`, `APP`). Preserve page and section locations, original wording and extraction order. Keep abbreviations, decimals, citations and mathematical notation intact. Count a sentence spanning two pages once. Where a compound sentence contains several claims, record those claims without splitting the sentence to improve its average. Preserve old-to-new ID mappings for splits, merges, moves and deletions. Keep earlier audit records. Review a long thesis in batches if needed and mark work in progress as a partial audit.
4. Freeze the sentence, paragraph, section, logic-edge and checkable-claim inventories and their applicable dimensions before scoring. Every unit needs a retrievable location or evidence item. Have a person independently check the inventories and counts against the manuscript. Coverage uses all applicable units in the checked inventories. The scorer can check recorded rows and arithmetic. A person must verify the completeness of extraction and the meaning of the text.

## 14.3 Sentence checks S01–S06 and diagnostic codes

| ID | Question | What to do |
| --- | --- | --- |
| S01 | Who or what is the subject? | Identify the economic actor or measure when needed. Resolve ambiguous pronouns. |
| S02 | What action, change or relationship is claimed? | Use precise verbs for the action or relationship involving purchases, supply, prices, quantities, costs or statistics. |
| S03 | What are the object, timing, conditions and scope? | State the necessary assumptions, sample and boundaries. Use information already clear in context. |
| S04 | What is the benchmark, denominator or unit? | Specify the comparison and distinguish currencies, real and nominal values, and percentages and percentage points as appropriate. |
| S05 | Is anything essential missing? | Supply a necessary explanation or split a clause that carries too many distinct propositions. |
| S06 | Can the sentence be faithfully restated in plain language? | Record `plain_meaning` first. Preserve the original claim and its evidence strength. |

Judge each sentence in context. A pronoun may refer unambiguously to a nearby antecedent, and necessary formulas, tables and clear cross-references belong in the explanation. Require the detail needed for the sentence's function. Use L07 for awkward wording when the meaning is clear.

| Code | Typical defect | Response |
| --- | --- | --- |
| SEM | Ambiguity, stacked abstractions or compressed meaning | Identify actors, actions and objects. Unpack necessary information. |
| REF | Ambiguous pronoun, term, symbol, time period or denominator | Define the item, use it consistently and name what it refers to. |
| LOG | Missing premise, unwarranted causal claim or illogical transition | Identify the gap. Add existing evidence, qualify the claim or remove the faulty inference. |
| REL | Unclear function, digression or circular restatement | Trace the sentence to a B-ID, move it or remove content with no function. |
| EXP | Mathematics or data left without economic interpretation | Explain the variables, comparisons, mechanism and magnitude. Use an example if it helps. |
| EVI | Wrong figures, conditions, evidence strength or citation | Check the original result and escalate to G1–G5 as appropriate. |
| STY | Awkward grammar or usage, formulaic language, redundancy or imbalance | Use direct, natural academic language. |

## 14.4 Logic edges R01–R12

R01–R12 identify relationships. Verification depth uses R0–R3. Within each continuous source, record exactly one adjacency edge from the preceding sentence to each sentence after the first. Use `sentence`, `paragraph` or `section` as the `kind`, marking each paragraph or section boundary once at the highest applicable level. Parallel list items can use coordination. Use `dependency` for a necessary premise in an earlier sentence, formula, figure, table or external proposition. Cross-document links are dependencies where needed to check agreement with the abstract, slides or conclusion. Register evidence or claims before referring to them. Record each distinct semantic dependency once with a stable `edge_id`. Check all necessary premises individually or document them as a group.

| Code | Relationship | What makes it valid |
| --- | --- | --- |
| R01 | Definition | The term has a clear definition, notation and scale. A synonym alone can leave the definition circular. |
| R02 | Elaboration | The later sentence supplies information needed to understand the earlier one. |
| R03 | Evidence | The cited data, model or literature support the proposition at the stated strength. Check the limits of examples before generalising. |
| R04 | Causation | The actors, mechanism, direction, timing and identification conditions match the evidence. An association alone cannot identify a cause. |
| R05 | Deduction | Premises, assumptions and intermediate steps support the result. Check the direction of necessary and sufficient conditions. |
| R06 | Contrast | The measures, denominators, samples, periods and comparison groups are comparable, or the limitations are explicit. |
| R07 | Illustration | The example clarifies the concept. Identify whether it is illustrative, simulated or observed. |
| R08 | Qualification | State the assumptions, exceptions, evidence type or limits that matter. |
| R09 | Counterevidence | Report failed tests and counterexamples faithfully, then adjust the scope of the original claim. |
| R10 | Transition | The two questions follow in a meaningful order. Connectives must reflect that order. |
| R11 | Conclusion | The conclusion follows from the stated premises or evidence. Any new result needs its own verification. |
| R12 | Coordination | The items address a shared local question or section task at the same level and on a consistent basis. |

For each edge, record `from_id`, `to_id`, `chapter_id`, `kind`, `relation`, the reasoning in `logic`, the premises, any missing premise, applicable assumptions, T/D/A/I/U evidence, `validity`, the L03 score, the reason and the specific revision. Use `valid`, `partly valid`, `invalid` or `NE` for validity. State what permits the inference or, for coordination, what shared question the items answer. Check the reading transition and the substantive inference independently, and record both findings. Review L03 scores of 0 or 1 for possible P0 or P1 defects. A connective cannot repair a missing premise.

## 14.5 Paragraphs, sections and traceability to the core proposition

| ID | Paragraph check | What to record |
| --- | --- | --- |
| P01 | Local purpose | The question the paragraph answers and its B-ID or necessary structural or methodological task |
| P02 | Placement | Why the paragraph belongs here, with the preceding paragraphs and dependencies it relies on |
| P03 | Completeness of the argument | The local claim, evidence, conditions, inference and any missing steps |
| P04 | Internal coherence | Any unmarked change of subject and the need to split or reorder the paragraph |
| P05 | Information contribution | What the paragraph adds in definition, evidence, explanation or navigation |
| P06 | Link forward | How the paragraph supports the next paragraph or a later synthesis |

P01–P06 guide paragraph review and carry no additional score. Defect priority uses P0–P3. Score L05 over the complete explanatory unit. A purely structural or transitional paragraph can receive L05 `N/A` with a reason. Apply the other checks as relevant. Before deleting a sentence, ask what the reader loses. Preserve or move any necessary definition, reproducibility detail, counterevidence, condition, signpost or summary. Trim repetition that adds nothing to understanding. Recapitulation can serve a clear purpose in abstracts, conclusions and summaries.

| Sentence function | Trace and response |
| --- | --- |
| `DIRECT` | Proposes or tests the central proposition. Link it to the B-ID, evidence ID or CP. |
| `INDIRECT` | Provides literature, definitions, methods, data or robustness work. Link it to the task it supports. |
| `BOUNDARY` | Records counterevidence, applicability, a failed hypothesis or uncertainty. Link it to the B-ID it qualifies. |
| `STRUCTURAL` | Introduces a question, guides a transition or helps the reader interpret a figure or table. Link it to the section or paragraph task. |
| `SUMMARY` | Synthesises earlier argument. Link it to that argument and preserve the verified conclusions. |
| `UNLINKED` | Assess the L04 defect. Rewrite, move or remove the sentence, or formally revise the CP. |

Record a trace from sentence ID through paragraph ID, section task and B-ID to CP-ID. Record the relevant task for necessary structural or methodological material. Counterexamples can qualify, refute or prompt a revision of the proposition. For a claim outside the paper's focus, decide whether it provides necessary context or belongs in a separate study. Check CP01–CP06 together, including agreement on numbers, periods and evidence strength among the abstract, results and conclusion. Diagnose whether each section fulfils its actual task.

| Typical section | Task to adapt to the manuscript |
| --- | --- |
| Abstract | Give a reader who has yet to read the paper its question, method, principal findings and key limits. |
| Introduction | Identify the real-world problem and the knowledge gap, state the CP and position the research. |
| Theory and literature | Define concepts, assumptions, mechanisms and testable differences, and compare them with prior work. |
| Data and design | Explain how the proposition is observed and tested so comparisons and verification are possible. |
| Results | Present findings, evidence strength, unsupported results and magnitudes. |
| Discussion | Explain the economic meaning, alternative explanations, scope and practical uses. |
| Conclusion | Synthesize verified findings and explain their broader significance. |

Map thesis chapters to C1–C3. Supporting appendices, abstracts and slides may receive their own language diagnostics. Keep their scores separate from the academic score of the main text. Record the audience and time constraints for a defence script. Judge spoken and written registers by accuracy and comprehension.

## 14.6 Scoring anchors for each unit

| Score | General anchor |
| --- | --- |
| 4 | Complete, precise and clear for its function. Ready as written. |
| 3 | A specific minor problem that still allows the reader to understand correctly. |
| 2 | Requires rereading or reconstructing an existing but unclear relationship. Substantive editing is needed. |
| 1 | Important information or reasoning is missing. Reliable comprehension is difficult. |
| 0 | Unintelligible, irrelevant or logically invalid, or seriously distorts the evidence. |
| `NE` | Unassessed or lacking necessary information. Include it in the applicable denominator. |
| `N/A` | A checked dimension genuinely does not apply to this unit. Record the reason. |

| Dimension | 4 | 3 | 2 | 1 | 0 |
| --- | --- | --- | --- | --- | --- |
| L01 | Easily and faithfully restated | Small ambiguity with one clear resolution | Needs repeated reading | Missing subject or important condition | Meaning is indeterminate or reversed |
| L02 | Precise referent, definition and scale | Minor difference with no misunderstanding | A definition or benchmark needs to be supplied | Key reference or measurement convention is unclear | Wrong term or unit changes the meaning |
| L03 | Valid relationship, premises and inference | Valid but awkward transition | A recoverable intermediate step is missing | An important premise is missing or the reasoning jumps | Invalid inference or contradiction |
| L04 | Clear and useful trace to the CP or task | Traceable with some redundancy | Contribution needs to be repositioned | Argumentative function is very weak | Untraceable and serves no necessary purpose |
| L05 | Reader can understand and explain the local proposition | A little more explanation would help | Incomplete explanation requires rereading earlier material | Formula or data lack a connection to economic meaning | Explanation fails or fundamentally misleads |
| L06 | Fully consistent with source, assumptions and evidence | Slight imprecision of wording | Qualification, label or unit needs correction | Strength of important evidence is materially overstated or understated | Reversed, fabricated or wrong claim |
| L07 | Natural, precise and economical | Isolated awkward phrasing or redundancy | Repetition, stiffness or compression hinders reading | Repeated awkwardness makes the text difficult to read | Wording fails to communicate effectively |

Judge reading effort and useful information in L07. Use W and the section tasks to record absent necessary information by ledger ID and expected location. Apply one score consequence per materially equivalent defect. When interpreting the blind reader's original answers, inspect whether the opening conveys the core claim, decisive result, and practical meaning, and whether later passages distinguish findings from untested mechanisms.

Give each 0–3 score a location, reason and proposed revision. A brief reason suffices at 3. Keep a location and record the function and evidence for a 4. Apply the anchors to the unit as a whole. When underlying sources are unavailable, an L06 finding may be limited to agreement with the visible manuscript results. Record that scope in `verification_scope`. Use `NE` if a missing source is essential to the judgement. Claim independent verification only when performed.

## 14.7 Scoring, coverage and section diagnostics

For dimension `j`, let `n_j` be the number of applicable units in the checked inventory, including `NE`, and `m_j` the number with an integer score from 0 to 4. Coverage is `m_j / n_j`. The dimension score is `L_j = 100 × sum(s_ij) / (4 × n_j)` only when `m_j = n_j > 0`. If `m_j < n_j`, report the dimension as `NE`. The scored subset's mean and its coverage may be reported as partial results. Exclude justified, checked `N/A` units from the denominator. If a whole dimension has no applicable unit, record `N/A` and the reason and withhold the comparable full-text total. Keep the full-text weights fixed.

`L = 0.15 × L01 + 0.10 × L02 + 0.25 × L03 + 0.20 × L04 + 0.10 × L05 + 0.10 × L06 + 0.10 × L07`

Report L only when all seven dimensions are complete. Display one decimal place and compare unrounded scores with thresholds. Full-text scores require the current version's unit-level audit. Sampling, previous-version scores, AI-detection percentages and readability formulas such as Flesch cannot supply it.

Use the same per-dimension method within each section. Attribute an edge crossing sections to the section containing its target. Score checkable claims individually for L06 and explanatory paragraphs or argument units for L05. Before scoring, record which sections belong to the main text using `main = YES` or `NO` in `chapters.csv`. If a dimension has no applicable units in a section, normalise the weights across that section's applicable dimensions and report which dimensions and weights were included. A section with no applicable units or an incomplete applicable dimension is `NE`. Report each section's task completion and high-risk sentences. Section totals are diagnostic, and comparisons across sections with different applicable dimensions need an explanation.

For example, eight 4s, one 3 and one 2 across ten applicable units give `(32 + 3 + 2) / (4 × 10) × 100 = 92.5`. If one of the ten units is unassessed, the dimension is `NE` at 90% coverage. Seven dimension scores of 90, 90, 65, 75, 85, 85 and 90 in order yield L = 79.75. An unrounded value below 90 still falls short if it displays as 90.0.

## 14.8 Defect severity, gates and reader test

| Severity | Definition | Response |
| --- | --- | --- |
| P0 | Materially distorts a research conclusion, such as treating an unsupported hypothesis as established, reversing a number or making a false causal claim | Block finalisation, check the evidence and G gates, then correct the text or the research. |
| P1 | Obstructs understanding or a main argument, such as an undefined core concept or a missing premise or condition | Revise and recheck neighbouring sentences and the local proposition. |
| P2 | Makes reading harder without materially distorting the core conclusion, such as unnecessary repetition, awkward wording or excessive compression | Make a targeted correction or document why the existing wording is acceptable. |
| P3 | Local style or formatting issue with no effect on understanding | Address according to venue requirements. |

Judge severity independently of the 0–4 score. An average cannot offset an open P0 or P1. Give each issue a unique ID and preserve the original, revision, verification evidence, status, re-reviewer and date. Use `OPEN`, `IN_PROGRESS`, `RECHECK` or `CLOSED`. Close an issue after verifying a correction or its evidenced absence in the revised text. Escalate substantive research defects through the G gates.

| L score, unrounded | Quality | Response |
| --- | --- | --- |
| 95–100 | Outstanding | Finalise when the other gates pass. |
| 90 to below 95 | Excellent | Submit when the other checks pass. |
| 85 to below 90 | Good | Make local revisions. |
| 80 to below 85 | Adequate | Revise systematically. |
| 70 to below 80 | Unsatisfactory | Address clear barriers to understanding. |
| 60 to below 70 | Seriously unsatisfactory | Rewrite multiple sections. |
| Below 60 | Ineffective | Rebuild the presentation of the argument. |

| Internal acceptance check | Requirement |
| --- | --- |
| Full-text L | At least 90 |
| L03 and L04 | At least 90 each |
| L01, L02, L05, L06 and L07 | At least 80 each |
| Each main section | Diagnostic score at least 85 and section task completed |
| Defects | Zero open P0 and P1 issues |
| Coverage and traceability | Review all applicable text, logic edges, explanations and claims. A person checks the entire inventory against the manuscript and confirms each sentence's link to the CP or a necessary task. |
| Fidelity | Revisions preserve meaning, numbers, assumptions, evidence type and the research protocol, or document evidence-supported corrections. Check agreement across the abstract, text, figures, tables, conclusion and necessary appendices. |
| Independent comprehension | An independent, isolated Agent reader scores at least 11/12, with 2/2 and no material misunderstanding on each of the three critical questions. |

1. Before launching the reader, fix six questions, their expected answers and their evidence locations against the version-locked manuscript. Cover the core proposition, main evidence, key measure, economic mechanism, evidence or causal boundary, and real-world significance. Mark the core proposition, key measure and evidence boundary questions as critical. Keep the answer key and evidence locations with the scoring reviewer.
2. Start a fresh, isolated Agent with general economics knowledge as the independent reader. Give it only the exact manuscript and the six fixed questions. The reader must have no involvement in drafting, revising or reviewing the manuscript, and no access to that history, the score rubric or answer key, summaries of the CP or reviewers' findings, or other review materials. Ask the reader to answer in its own words and give manuscript locations for its answers.
3. A separate reviewer scores each answer against the fixed evidence. Use 0 for incorrect, 1 for partial and 2 for fully correct. Accept wording differences that preserve meaning. The test requires at least 11/12 and 2/2 with no material misunderstanding on each critical question. If understanding breaks down, first check whether the manuscript provides enough explanation.
4. Preserve the actual Agent responses and their manuscript locations, the scoring reasons and the run evidence. In `review.json`, record `reader_kind` as `AGENT`, `reader_agent` as the Agent role or name, and `reader_run_id` as the actual run or session identifier. Record the hash of the manuscript given to the reader in `reader_manuscript_sha256` and verify that it matches `sha256` for the reviewed manuscript. Record the date in `reader_date` and a reference to the retained run evidence in `reader_evidence`. Set `reader_independent` and `reader_isolated` to `PASS` only when the evidence verifies both conditions. Use `reader_test.csv` for the fixed questions, expected answers, evidence locations, actual answers, scores and reasons. Without evidence of a qualifying run on the current manuscript, the reader requirement is `UNKNOWN`. A qualifying run that falls short of the score or critical-answer requirements yields `FAIL`. Record only answers, provenance and verification from the actual run.

Method edition 1.0 / L-V1.0 used a human reader for its formal comprehension test. Preserve historical results with their original rule and manuscript versions.

- `PASS` requires all numeric, inventory, traceability, defect, fidelity and reader conditions to be met.
- `FAIL` means at least one confirmed requirement is unmet or a P0 or P1 remains open.
- `UNKNOWN` means no failure has been confirmed and material evidence or review work is still missing.

`FAIL` takes precedence over `UNKNOWN`. List all reasons. Record Q, the G gates, verification depth including R2, novelty N, visualisation V and actual submission separately. With an incomplete L audit, report language acceptance as pending and identify the academic assessment as provisional. A partial audit of an abstract or other excerpt supports only conclusions about that scope.

## 14.9 Revision and re-review

Lock the original, document the CP and its evidence, set the section tasks and inventories, restate sentences, check logic and traceability, and score applicable units. Revise identified defects in P0–P3 order. Fix substantive errors and gaps before styling the prose. Define important terms, assumptions and benchmarks at first use, then use clear shorthand where appropriate. Keep the frozen research protocol intact. Refer a new experiment or substantive proposition to a separate research task for author approval and preserve the original experiment.

Record the action in `revisions.csv`. Use `KEEP` (retain), `CLARIFY`, `SPLIT`, `MERGE`, `MOVE`, `ADD` (supply a necessary explanation or transition), `DELETE` (remove redundancy) or `ESCALATE` (refer to a G gate or research task). Use `ADD` only for explanatory material supported by the original. Record old and new IDs and text, the reason, evidence type, expected dimension improvement, fidelity, affected dependencies and recheck result. Recheck the revision and linked units against the same evidence, then run the independent Agent reader test on the locked revised version. Stop once all mandatory gates pass and any remaining P2 or P3 issues have a reasoned disposition. Where evidence is missing, record the missing evidence and the resulting acceptance status.

## 14.10 Worked example

This constructed example illustrates a language audit of an introduction about exporter behaviour.

> Payment data reflect several dimensions of exporter behaviour: entry, the number of active exporters, survival, the size of shipments, and the share of exporters that change destinations.
>
> Exporters that leave a market at the same time are pushed out by the same force, and exporters that survive share an advantage whose source matters.
>
> If the advantage comes from scale, as with fixed payment costs, smaller firms are less protected; if it comes from a listed product, as with export controls, its effect stays within that product.
>
> Exporter counts can therefore stay stable while survival falls.

| Sentence | Function and relationship | Defect | Action |
| --- | --- | --- | --- |
| `Intro-P02-S01` | Defines five dimensions after a discussion of total counts | P2. The data source is unclear and the list is dense. | `CLARIFY` the source and preserve all five dimensions. |
| `Intro-P02-S02` | Links common exit timing to a common cause, R02 and R04 | P0. Simultaneous exits do not establish a single common cause. | `CLARIFY` by treating a common cause as a possibility and explaining the two observations separately. |
| `Intro-P02-S03` | Infers differences in protection and scope from the source of the advantage, R05 and R08 | P1. Restrictions on listed products may also affect other products. | `CLARIFY` the conditions and allow for spillovers. |
| `Intro-P02-S04` | Concludes the local argument, R11 | Both mechanisms need qualification. The coexistence of stable counts and falling survival needs empirical support. | `KEEP` or `CLARIFY`, link to later evidence and preserve the distinction between a possibility and a causal result. |

An illustrative revision follows.

> Firm-level customs data describe several distinct features of exporting: entry, the number of active exporters, the probability that an exporter keeps exporting, the size of shipments, and changes in destinations. Exporters may leave a market in the same month without responding to a single common cause. When exits are concentrated among small firms over several periods, they may reflect costs that are fixed per transaction, such as payment fees, which weigh more heavily on small shipments. A restriction on listed products may also affect other products indirectly. The timing alone does not identify the responsible cost. The number of exporters can therefore remain stable while the survival of small exporters declines.

The rewrite identifies the measurements and states the proposed mechanisms conditionally. The theory or methods section still needs precise indicator definitions. Explicitly identify any prespecified tests and any exploratory findings.

Example reader questions for a manuscript on this topic follow. Fix the actual answers and scores from the version being tested.

1. Why can stable exporter counts coexist with weaker export capacity? **Critical.**
2. What are the principal empirical figures and comparison period?
3. What does the survival measure capture, and how does it relate to the exporter count? **Critical.**
4. What chiefly accounts for the difference reported between small and large exporters?
5. Does the evidence establish payment costs as a cause? **Critical.**
6. What additional statistics should policymakers collect?

## 14.11 Working files and use across environments

Create a new review directory for each review and copy the [templates](../templates/). Use `review.json` for identity, rules, scope, inventory counts and human checks, G/R status, reader provenance and fidelity. Record the CP and local propositions in `cp_checks.csv` and `cp_map.csv`, the academic assessments in `academic_scores.csv`, `novelty.csv` and `figures.csv`, and the claim register and evidence in `claims.csv` and `evidence.csv`. Use `chapters.csv`, `paragraphs.csv`, `sentences.csv` and `links.csv` for the inventories and L and Q checks, `issues.csv` and `revisions.csv` for findings and re-review, `reader_test.csv` for the six questions and results, and `excluded.csv` for excluded material and reasons. Write the report in `report.md`. Use the template headers and keep all sentence, paragraph, edge, claim and evidence IDs unique within their respective inventories. A dependency on a formula, figure or table can use an evidence ID registered in `evidence.csv`. Export equivalent fields if using other tools. Tie the records to the manuscript hash and preserve earlier reviews.

For a pinned historical replay, run [the scorer](../scripts/score_review.py) with the review directory and `--historical`. It verifies arithmetic and record structure and checks some acceptance conditions. A person must check the inventory, meaning and evidence. The scoring reviewer must verify the independent Agent reader result before giving a PASS. Record missing, erroneous and unverified entries explicitly. Follow sections 01–12 for the academic review and section 15 for Q, which uses the same audit inventory. [Academic framework](framework.md) · [Statement validity audit](statement-validity-Q.md).

For online review, provide the full rules, templates and available manuscript, data and appendix materials. Apply sections 12 and 14 using the full text. For local review, read the rules from the package alongside `templates/`, `scripts/` and `rubric.json`, with the working directory, manuscript path and reading permissions established. If adopting this framework in a project with `AGENTS.md`, back up the existing file and merge instructions manually. For a batch review, consolidate and deduplicate the worksheets and check the complete inventories before scoring the whole work. Match the release, review ID, manuscript SHA-256 and change record when moving between environments.

## 14.12 Required report items

Report the complete CP from section 01A and the six CP checks, the academic, novelty and visualisation assessments, and the G gates and verification depth. Then report all seven L dimensions with coverage, section diagnostics, logical breaks and unlinked sentences, P0–P3 issues with original wording and targeted revisions, the independent Agent reader test with its scores and provenance under §14.8, and the L result. Include Q zero-defect counts and its PASS, FAIL or UNKNOWN result. State the academic assessment, language and statement-validity acceptance, and submission state separately. Point to the exact sentences or edges underlying low L03 or L04 scores. Prioritise defects that affect understanding and argument, and retain the full worksheets in the review directory. If the sentence-level review is incomplete, label the output as qualitative or partial and withhold a formal full-text L-V1.1 result.
