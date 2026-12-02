# Economics Research Evaluation Framework (Method Edition)

Economics Research Evaluation Framework · Method edition 1.3 · MK V2.5 · L-V1.1 / Q-V1.0 / W-V1.0 / FR-V1.0

Version date: 2026-12-02 | Purpose: academic review of economics journal papers and theses, acceptance of language and argument, and review of statement validity | Status: weights and thresholds await calibration across manuscripts | Licence: CC BY 4.0

The English reference continues in sections 14–16. The Traditional Chinese rules govern translation differences. [Language and argument quality](language-audit-L.md) · [Statement validity](statement-validity-Q.md) · [Narrative and claim preservation](narrative-preservation-W.md) · [Traditional Chinese framework](zh-Hant/evaluation-framework.zh-Hant.md)

This public method edition of MK V2.5 covers the core proposition, academic scoring, novelty, visualisation, hard gates, verification depth, thesis evaluation, manuscript status, language and argument quality, statement validity, and preservation of required claims. Use it for internal research evaluation. Refer to the original sections by their stated numbers.

## 00 | Operating instructions and rule precedence

Before evaluating a paper, comparing versions, reviewing visualisation or assigning a grade, read this document and the companion sections 14 and 15. Read them in segments if a tool truncates them. By default, inspect the materials, write a review and propose revisions. Changes to the manuscript, data, code, author list, experimental protocol or submission records require an explicit request. Submitting, withdrawing, contacting a journal or publishing local review materials requires authorisation.

Order of precedence: the user's latest explicit instruction (for example, on authorship or confirmation of submission) → the fixed academic criteria of this edition → the latest documents and events supported by evidence → historical comments. Deadlines, author seniority, collaborative relationships and journal prestige must not override the academic hard gates. A historical grade is not the default answer for the present review.

First determine the type of work: D (thesis; uses E01–E16 and C1–C3), A (stand-alone journal paper or formal conference paper; uses A01–A06), V (specialist assessment of visualisation; uses V01–V05), N (specialist assessment of the novelty of the core proposition; uses N01–N05). The abstract, defence presentation and supplementary materials of a thesis belong to the same work; they must be reviewed for consistency and are not scored separately. The six-dimension scoring of the A class applies equally to co-authored papers; no points are added or deducted because of co-authors. L (specialist assessment of language and argument quality; uses L01–L07 in Section 14) is an independent acceptance check for every complete manuscript, not a seventh academic dimension. Q (hard audit of statement validity; uses Q01–Q08 and Q-T1–Q-T6 in Section 15) shares the sentence-by-sentence worksheet with L; it carries no weight and adds no points, and decides only whether each sentence may be kept; any confirmed Q defect that has not been eliminated blocks finalisation.

A complete score is issued only when sufficient materials have been obtained. Evidence that has not been seen is marked NE / UNKNOWN; scores must not be filled in by guesswork, an abstract must not be used in place of the full text, and a replication that has not been carried out must not be claimed as completed. If local materials are missing, list the exact missing items and feasible verification steps.

### System overview and document authority

| System | Purpose | Relationship to other systems |
| --- | --- | --- |
| CP01–CP06 | Complete core proposition and six-layer acceptance check | Provides a common baseline of argument for A01, E05, N, G and L; adds no separate points. |
| A01–A06 | Academic scoring of stand-alone papers | A02=N, A06=V; L is not included. |
| N01–N05 | Novelty | The only specialist score for A02; for the D class, E06 only refers to it and is not mechanically replaced by it. |
| V01–V05 | Visualisation quality | The only specialist score for A06; diagnosed separately for the D class; a figure or table that actually misleads must be referred to G. |
| E01–E16, C1–C3 | Thesis and three-chapter diagnosis | Not replaced by A; chapter scores are not added up. |
| G1–G5, R0–R3 | Hard gates, verification depth | A high score does not offset a major defect; an unknown cannot be deemed a pass. |
| L01–L07 | Language and argument quality | Independent 100-point score, five-layer sentence-by-sentence review and submission-readiness acceptance check; does not directly change the academic grade. |
| Q01–Q08, Q-T1–Q-T6 | Statement validity | No weight and no added points; shares the sentence-by-sentence worksheet with L; finalisation is possible only after confirmed invalid statements have been cleared to zero (zero-defect), and this cannot be offset by any high score. |
| W01–W06 | Narrative and claim preservation | Trace each necessary claim, limitation and implication into the final manuscript. W is an independent text gate with zero weight. |
| J1–J7 | Economic judgment and scholarly taste | Evidence-linked qualitative recommendation after the formal checks. J has no score, weight or gate. |

This document is the master text of the rules for the method edition; rubric.json, the review templates and the scoring tool are synchronised with this document. If a contradiction arises, first stop scoring the item concerned and record the discrepancy; do not choose the more lenient standard on your own initiative. Before each finalisation, carry out a separate L acceptance check under Section 14 and complete the Q zero-defect acceptance check under Section 15. Thresholds are not changed in the middle of scoring.

### Three review layers

- **Universal research quality.** Apply the framework's academic scores, evidence checks, gates and verification depth. Assess language and statement validity as specified in Sections 14 and 15.
- **Discipline fit.** An approved discipline profile judges how the work contributes to a defined field. Use evidence-linked 0–5 anchors calibrated on external research. Universal mappings identify shared evidence and carry zero additional weight in the universal score.
- **Institution and venue readiness.** Assess applicable degree, committee or journal requirements against authoritative records. Report documented research preferences separately as context. Academic merit and field fit cannot waive a formal requirement.

Keep the three findings separate. Freeze the profile before assessing the target. Same-scale comparisons use the same profile ID, version and SHA-256. Historical reviews retain the original rules. [Discipline calibration workflow](discipline-calibration.md)

## 01 | Common research discipline and evidence gates

Main line of research: start from important real-world problems and economic regularities in the data → distil a valuable central proposition → explain economic agents, constraints, behaviour and equilibrium mechanisms → mathematical derivation and empirical testing → compare alternative explanations, counterexamples and conditions of failure → state the new understanding that readers can gain and the conditional real-world implications. Econometrics and mathematics serve economic discovery; models are not added merely to increase model complexity.

Every study must, in accordance with Section 01A, use a complete core-proposition paragraph to state clearly 'what was previously believed / what was actually found / why / under what conditions it holds / what it means, and for whom'. One or two sentences can serve only as a brief statement of the core idea and must not replace a complete CP. Counter-intuitiveness is valuable but is not a hard requirement. Being clear, testable and genuinely adding to knowledge matters more than deliberately defying common sense. Descriptive, theoretical, predictive and causal studies are subjected to the tests that correspond to the contribution they claim.

| Evidence type | Meaning and rules of use |
| --- | --- |
| T | Theoretical derivation or conditional model proposition; list the assumptions, definitions and scope of application. |
| D | Descriptive statistics, accounting decompositions, observed regularities; must not be automatically interpreted as causal effects. |
| A | Statistical associations, regressions, differences before and after events; state the controls, identification limits and uncertainty. |
| I | Causal evidence with credible identification; state explicitly the identifying assumptions, the counterfactual and the key tests. |
| U | Not yet verified, speculative or lacking data; must not be written up as an established finding. |

T/D/A/I/U may be listed side by side, proposition by proposition. The evidence types are not a universal ranking from low to high: a correct theoretical theorem does not need a causal regression, and a descriptive question need not be forced to have causal identification.

| Gate | Mandatory checks |
| --- | --- |
| G1 Integrity and data | Data sources, statistical definitions, author contributions, citations, authenticity, experiment records and version traceability; no fabrication or selective concealment. |
| G2 Theoretical correctness | Key formulas, assumptions, units, derivations, symbols, boundaries and calculations are correct; errors cannot be offset by figures or high scores. |
| G3 Evidence match | Preserve the evidence strength, scope and meaning of the main conclusions. Disclose proxy variables, counterexamples, failed tests and identification limits. Assess material distortion or suppression here and assess narrative expression under L and W. |
| G4 Compliance / independent contribution | For the D class, the discipline applicable at the time, personal contribution, defence materials and eligibility must be verified; for the A class, independent contribution, authorship, overlap with related research and submission ethics must be checked. |
| G5 Verifiability and presentation | The main text, necessary appendices, figures and tables, data and methods can support the core claims; figures and tables must not mislead. Where key materials are missing, the check must await verification. |

Gate status: PASS = passed on the evidence checked; FAIL = a substantive defect has been located; UNKNOWN = could not be verified. If a particular test is genuinely not applicable, record the reason; 'not applicable' must not be used to avoid key evidence. With any FAIL, no conclusion that the work is acceptable or ready for submission may be given; with any key UNKNOWN, no final determination that the work is acceptable is made. Full replication must not be declared merely because no errors were found.

Verification depth is recorded separately: R0 not read in full; R1 main text and available figures and tables read in full; R2 necessary appendices, core derivations, consistency between data and results, and representative sources checked; R3 core results independently recomputed in a verifiable environment, or theoretical propositions independently checked by calculation. Missing materials are recorded truthfully; the grade is not raised automatically on the strength of the R level. A complete score and a conclusion that the work is acceptable must at least have completed the core checks required for R2; key unknowns cannot be waived.

## 01A | Core proposition (CP): extraction, writing and acceptance

The core proposition (CP) is not a research topic, an abstract, a slogan or a mere empirical finding; it unites the economic idea, theory and method, specific evidence, the mechanism at work, scientific boundaries and real-world significance in a single paragraph of argument. It applies to all research papers and theses; the six layers below are fixed content requirements, not additional scoring dimensions.

| Six-layer structure | Acceptance requirements for the core proposition |
| --- | --- |
| CP01 \| Proposition | Open by stating directly an economic idea of general value, and explain which economic understanding the paper seeks to correct, deepen or supplement. |
| CP02 \| Method | State the object of study and the theory, mathematical model and statistical methods used to discover, derive or test the proposition; do not pile up names of methods. |
| CP03 \| Evidence | Select the actual data, comparison benchmarks, periods, magnitudes, units and necessary uncertainty that best support the central proposition; statistical significance alone must not be listed. |
| CP04 \| Mechanism | Explain why the phenomenon occurs with economic logic such as agents, behaviour, constraints, costs and benefits, choice and equilibrium; do not treat a statistical association as an identified mechanism. |
| CP05 \| Boundary | Clearly distinguish observed regularities, conditional derivations, verified results and unverified explanations; truthfully retain failed hypotheses, counterexamples and important limitations. |
| CP06 \| Value | At the end, raise the specific findings to a comprehensible, conditional, general economic understanding, and explain its practical significance for firms, industries, households, countries or methods of economic analysis. |

Fixed output format: the heading 'Manuscript ID | Core Proposition', under which only one complete, coherent paragraph of academic argument that can be read on its own is written; it is not split into six paragraphs, a list, a table or several subheadings. The opening core idea and the most important real-world implication at the end are set in bold. By default, use the language the user uses; the length is set by what a sufficient argument needs, with the depth and density of the example below as a reference; no mechanical minimum number of words or sentences is set.

Evidence rules: first extract faithfully the manuscript's actual claims and data, then organise them into a complete argument. Empirical manuscripts must use representative values that can be checked in the original text; purely theoretical manuscripts use theorems, conditions, counterexamples or completed numerical checks as evidence and do not invent empirical figures. If the core hypothesis is not supported, the failure and the limited findings that do hold must be stated explicitly; a post hoc explanation must not be packaged as verification of the original hypothesis, and a new direction that is still to be verified must not be written up as an established contribution. Missing materials are marked NE / UNKNOWN, with the missing items stated; they are not filled in by imagination.

Application in review: every full-text review first outputs the complete CP, then evaluates the core idea under A01 (or E05 for the D class) and checks the knowledge increment relative to the existing literature under N01–N05; whether the CP's evidence and mechanism match is also taken into account under G2, G3, G5 and the relevant dimensions. The six items serve only as a completeness check of the argument (sufficient / partial / missing / NE); they add no points and do not change weights. If the user asks only 'what is the core proposition', output it directly in the format above, without lengthy ratings, figures or revision lists, unless otherwise requested. Give a brief version only when a one-sentence version is explicitly requested.

### Example (hypothetical study; the figures are fictitious and only illustrate the writing)

The example below shows only the standard of expression and argument for a core proposition. The study and the figures are fictitious; other studies are not required to imitate the same topic or to reach the same conclusion.

**A stable number of exporting firms does not mean stable export capacity.** This paper (a hypothetical study) builds on fixed transaction costs in heterogeneous-firm trade theory and uses firm-level customs data to separate the number of exporting firms, export value and the probability that a firm continues to export, in order to examine how exporters of different sizes adjust differently after payment restrictions raise the cost of cross-border transactions. During the sample period, the total number of exporting firms fell by only 2%, but the share of small exporters (those with export value below the median) that kept exporting for two consecutive years fell from 62% to 48%, while the same share for large exporters was almost unchanged; new entrants filled the numerical gap left by exiting firms, masking the decline in the export capacity of surviving firms. The economic logic is that payment costs are charged at a roughly fixed amount per transaction, so firms with small transactions face higher unit costs and find it harder to sustain sales in several markets at the same time, whereas large firms can spread this cost over more transactions. What the existing evidence directly supports is that the fall in the survival rate of small exporters coincided in time with the payment restrictions; this is descriptive and associational evidence and has not identified payment costs as the sole cause; changes in exchange rates, demand and control lists may have been at work at the same time. Therefore, **in assessing the effect of external restrictions on exports, one should look not only at the number of exporting firms but also at firms' capacity to keep exporting, and at how this capacity diverges between firms of different sizes.**

## 02 | A class: six-dimension scoring of journal papers and stand-alone research papers (100 points)

| ID | Dimension / attribute | Weight | Verifiable requirements |
| --- | --- | --- | --- |
| A01 | Core economic idea | 25 | The question is important and specific; a complete core proposition is distilled in accordance with Section 01A; the central proposition is clear, has explanatory power and states explicitly the conditions under which it holds; theory, evidence and economic mechanism form a closed loop. |
| A02 | Novelty of the core proposition | 20 | The specialist score is calculated under N01–N05. With the closest literature as the benchmark for comparison, identify what new knowledge the central proposition, regularity, mechanism or method actually adds; being first must not be claimed merely on the basis of counter-intuitiveness or new data. |
| A03 | Real-world economic significance | 20 | Makes explicit who is affected, the interests at stake, the industries and the policy implications; gives economic magnitudes and actionable conditions, not generic statements of importance. |
| A04 | Empirical evidence | 15 | Checks the sample, statistical definitions, estimates, intervals, identification, alternative explanations, robustness and failed results; matched to the research question posed. |
| A05 | Mathematical and statistical methods | 10 | Variables, assumptions, model, derivations and tests are sound and can solve the actual problem; no points are added for complexity or for the number of significant results. |
| A06 | Academic visualisation | 10 | The specialist score is calculated under V01–V05, evaluating economic phenomena, mechanisms, statistical information and transparency of evidence. |

Scoring: A01 and A03–A05 are each rated 0–100 or NE; A02 takes the N specialist score and A06 the V specialist score (each 0–100 or NE). S_A = 0.25 A01 + 0.20 A02 + 0.20 A03 + 0.15 A04 + 0.10 A05 + 0.10 A06. Each dimension is first rated independently, keeping the evidence location, the reasons for deductions and the conditions for improvement; the same standard is used to compare different authors, journals and versions. The total is reported only when all six dimensions have scores. One decimal place is kept for display; the grade is determined from the unrounded total.

For purely theoretical papers, A04 evaluates the proofs, counterexamples, numerical checks and scope of application of their propositions, without inventing empirical results; if the core claim is a real-world effect, a purely theoretical proof cannot replace data. A05 does not require every paper to build a complex model. A06 may use meaningful figures, tables or precise analytical diagrams; figures are not made for their own sake. If a complete evaluation of a dimension genuinely cannot be carried out, record NE; do not automatically change the weights or substitute a full score.

Uniform scoring scale: 95–100 is exceptional, with the important requirements fully met; 90–<95 is highly mature; 85–<90 is an outstanding contribution; 80–<85 is excellent but with substantive limitations; 75–<80 is mature with a clear contribution; 70–<75 is acceptable but with considerable room for improvement; 60–<70 requires major revision; 50–<60 is research that is not yet mature; 0–<50 is seriously deficient. Avoid precise scores without evidence. If there is any NE, report only the assessed score (the sum of weight × score / 100), the assessed weight and the missing items, and do not assign a complete grade.

## 02A | N class: specialist assessment of the novelty of the core proposition (100 points)

A01 evaluates whether the argument is important, deep, clear and economically explanatory; A02 evaluates what new knowledge the argument actually adds relative to the closest existing research. Importance is not novelty; counter-intuitiveness is not originality either. For methodological research, the object of evaluation is its core methodological proposition, identification conditions or new method.

| ID | Review criterion | Weight | Verifiable requirements |
| --- | --- | --- | --- |
| N01 | Novelty of the central proposition | 30 | Item-by-item comparison with the closest literature; identify new propositions, theorems or methods, rather than a mere change of country, years or sample. |
| N02 | New economic regularity | 25 | Whether it reveals a regularity not previously well understood or a new methodological result; distinguish repeated verification of existing conclusions from new findings. |
| N03 | Knowledge increment | 20 | Whether it can correct, deepen or change readers' existing understanding of an economic phenomenon; being counter-intuitive is not a necessary condition. |
| N04 | New mechanism and conditions of validity | 15 | Whether it identifies a new mechanism, an important constraint, heterogeneity, or the boundary of applicability / failure of existing theory. |
| N05 | Testable extensions | 10 | Whether it can derive new predictions that differ from existing research, falsifiable propositions or research directions of substantive value. |

S_N = 0.30 N01 + 0.25 N02 + 0.20 N03 + 0.15 N04 + 0.10 N05. Each item is 0–100 or NE; when there is no NE, S_N is A02 and accounts for 20% of the A class total, with no additional points. The grade is determined from the unrounded S_N; one decimal place is kept for display. When items are missing, report only the assessed weight, the assessed score and the missing evidence; an old A02 score must not be used in its place.

Review procedure: first distil the complete core proposition in accordance with Section 01A, distinguishing the core idea, the empirical evidence and the mechanism and its boundaries; then consult the closest theoretical, empirical and methodological literature (original texts preferred), listing author / year / title, location and scope of evidence, and compare item by item: 'existing knowledge → what this paper adds → proof and limitations → testable difference'. Record the search scope, date and level of consultation; if key comparison literature cannot be obtained reliably, record the relevant N items as NE and do not claim to be first. Several central propositions are evaluated one by one and then scored as a whole according to the main contribution, without picking the highest-scoring secondary result. New data, new countries, complex methods or significant coefficients do not by themselves constitute a high grade.

### Novelty grades

| Novelty grade | Range (unrounded) | Criterion |
| --- | --- | --- |
| Grade 1 | 95–100 | Establishes a new economic theory or fundamental research method; the difference from the literature and the important new propositions are fully supported. |
| Grade 2 | 90–<95 | An original economic / methodological proposition of general value. |
| Grade 3 | 85–<90 | Reveals an important new mechanism, or a boundary of theory or method. |
| Grade 4 | 80–<85 | Extends existing theory or methods in a way of substantive value. |
| Grade 5 | 75–<80 | Discovers a regularity with some novelty; the scope of novelty is relatively limited. |
| Grade 6 | 70–<75 | Obtains meaningful new findings in a new setting. |
| Grade 7 | 60–<70 | Mainly an application of existing theory or methods. |
| Grade 8 | 50–<60 | Mainly a data update and routine statistical analysis. |
| Grade 9 | 0–<50 | On verification, lacks identifiable independent novelty. |

## 03 | V class: specialist assessment of academic visualisation (100 points)

| ID | Dimension | Weight | Verifiable requirements |
| --- | --- | --- | --- |
| V01 | Presentation of economic phenomena | 25 | Readers can intuitively identify anomalies, the direction of change, magnitudes, differences between groups and the core economic regularity. |
| V02 | Presentation of economic mechanisms | 20 | Appropriate equilibrium diagrams, transmission diagrams, analytical comparisons or model diagrams can explain why it happens; model assumptions and empirical results are distinguished. |
| V03 | Presentation of statistical results | 25 | Estimates, confidence intervals / appropriate uncertainty, distributions, sample, units, baseline, time span and heterogeneity are sufficient to support reading. |
| V04 | Completeness of evidence | 20 | Main results, robustness, failed tests, alternative explanations and boundaries of validity are presented truthfully; no selective presentation. |
| V05 | Quality of visual expression | 10 | Fonts, legends, lines, colours, scale ticks, proportions, legibility, captions, sources, notes and consistency with the main text. |

S_V = 0.25 V01 + 0.20 V02 + 0.25 V03 + 0.20 V04 + 0.10 V05. Each item is 0–100 or NE; the grade is assigned independently using the nine-grade ranges of Section 04, and S_V also serves as A06. V accounts for only 10% of the A total and adds no extra points. Purely theoretical manuscripts, or others that genuinely need no figures or tables, must state the reason; the absence of figures must not be used to avoid presenting evidence.

Four optional types of figure: economic-phenomenon figures (trends, distributions, comparisons, decompositions); economic-mechanism figures (equilibrium, costs / benefits, transmission, comparative statics); statistical-evidence figures (coefficients, intervals, distributions, heterogeneity, forecast errors); theoretical-boundary figures (parameter sensitivity, thresholds, counterexamples, regions of failure). Neither a number of figures nor the presence of all four types is mandatory. Figures and tables should resolve genuine difficulties of understanding in the main text.

The reviewer must actually view the available images / rendered pages and must not guess the quality of a figure from its caption alone. For each figure, output the figure number, page number / file location, purpose, problems observed, recommendations and priority; check axes and units, percentages versus percentage points, sample, confidence level, logarithmic axes, sources, and the correspondence between the raw data and the figure. A figure that cannot be rendered or seen clearly is recorded as NE; clearly distinguish actual data, simulations, schematics and forecasts. Problems with a misleading figure or table must not be downgraded to cosmetic flaws.

## 04 | Nine-grade rating and limits on grades

| Grade | Range (unrounded) | Academic meaning |
| --- | --- | --- |
| Grade 1 (upper-upper) | 95–100 | An original theoretical or methodological system; key propositions fully tested; able to unify multiple studies. |
| Grade 2 (upper-middle) | 90–<95 | A high-level representative work in which theory, evidence and real-world explanatory power are closely integrated. |
| Grade 3 (upper-lower) | 85–<90 | Has an outstanding, independent academic contribution. |
| Grade 4 (middle-upper) | 80–<85 | Excellent research; some mechanisms or evidence still need to be deepened. |
| Grade 5 (middle-middle) | 75–<80 | Mature, with a clear contribution. |
| Grade 6 (middle-lower) | 70–<75 | Acceptable independent research with publication value. |
| Grade 7 (lower-upper) | 60–<70 | Requires major revision. |
| Grade 8 (lower-middle) | 50–<60 | Research design not yet mature. |
| Grade 9 (lower-lower) | 0–<50 | Needs redesign or has serious defects. |

The academic score corresponds to a 'recommended grade'. Grade 2 must have a reliably supported central proposition, distinguishable originality, explicit boundaries of applicability and persuasive real-world significance; Grade 1 must in addition form a unified theory or method able to unify multiple studies, with relatively strong independent verification. When the additional conditions are not met, keep the original score, state the highest recommended grade, and do not adjust the score in reverse.

Every report distinguishes: the grade of the current manuscript, long-term potential, submission status and the depth of evidence review. Potential and external reputation do not count towards the current grade.

## 05 | D class: thesis evaluation

This class was originally designed for a doctoral thesis in world economy; when it is used for other disciplines, degrees or institutions, it must be recalibrated separately according to the discipline qualification items and degree regulations that actually apply. Before the review, the document version must first be identified; it must not be claimed that the latest draft has been read. The 16 items and the three-chapter weights below are not replaced by the six-dimension scores for journal papers.

Reference dimensions (economic content): economic problem, theoretical foundations, international economic relations, economic mechanisms, national and industrial interests, policy value. Reference dimensions (models and methods): model foundations, variables and parameters, mathematical derivation, empirical verification, dynamic adjustment, scenarios and practical application. The weights have not yet been calibrated chapter by chapter against the full text of the reference thesis.

| ID | Evaluation dimension | Weight | Verifiable evaluation requirements |
| --- | --- | --- | --- |
| E01 | Research question and rationale | 8 | Poses an important, specific and researchable economic question, rather than a list of phenomena. |
| E02 | Fit with the discipline | 5 | The object of study, content and contribution match the applicable discipline qualification items. |
| E03 | Real-world economic significance | 7 | Makes clear the interests of firms, industries and the country, and the importance of the problem. |
| E04 | Literature and theoretical foundations | 6 | Understands existing theory accurately and identifies a genuine research gap. |
| E05 | Core economic idea | 9 | Forms, in accordance with Section 01A, a complete, clear, explanatory and conditional economic core proposition. |
| E06 | Academic novelty | 8 | Distinguishes existing results from new knowledge, new methods or new findings. |
| E07 | Analysis of economic mechanisms | 8 | Explains the behaviour of economic agents, constraints and the interactions between variables. |
| E08 | Construction of mathematical models | 7 | Model assumptions, derivations, equilibrium and scope of application are correct. |
| E09 | Reliability of data | 6 | Sources, samples, statistical definitions and variable construction are traceable. |
| E10 | Empirical analysis and verification of results | 8 | Methods are appropriate, results are reproducible and the evidence is sufficient to support the propositions. |
| E11 | Depth of research and boundaries | 5 | Checks counterexamples, alternative explanations and the conditions under which conclusions hold. |
| E12 | Unity of theory and empirics | 6 | Models, assumptions, observed indicators and empirical conclusions correspond to one another. |
| E13 | Scenario analysis and forecasting | 4 | Analyses soundly the economic outcomes after external conditions change. |
| E14 | Policy and practical value | 5 | Makes well-founded, implementable and conditional recommendations. |
| E15 | Overall structure and narrative | 5 | Research tasks, chapters, novelty and conclusions form a whole. |
| E16 | Language and defence presentation | 3 | Expression is precise, natural and clear, and understandable to readers from other fields. |

Each D class item uses an integer 0–5 / NE: item score = weight × rating ÷ 5; S_D = the sum of the item scores, kept to one decimal place. Each chapter is also calculated separately by the same method. NE is not filled with zero and is not estimated; when there is any NE, report only the scores and weights of the assessed items, without a complete total.

| Rating | Criterion |
| --- | --- |
| 5 | Fully achieved: complete, traceable evidence, with a clear argument, conclusions and boundaries. |
| 4 | Largely achieved: the core requirements are met, with a few points that could still be improved. |
| 3 | Partly achieved: substantive content exists, but there is evidence or argument that must be added. |
| 2 | Clearly insufficient: important gaps exist that affect the credibility of the conclusions. |
| 1 | Seriously insufficient: only concepts or preliminary material; cannot adequately support the conclusions. |
| 0 | Not achieved: confirmed on inspection as missing, wrong or not meeting the requirements. |
| NE | Not yet evaluated: the original text, data or evidence is insufficient, so no determination can be made for now; not equivalent to a score of 0. |

| Score range | Evaluation conclusion |
| --- | --- |
| 95–100 | Exceptional thesis |
| 90–<95 | High-level thesis |
| 85–<90 | Mature, with a good basis for the defence |
| 80–<85 | Largely mature; some research still needs deepening |
| 70–<80 | Needs substantive revision |
| 60–<70 | Has important research defects |
| <60 | The research framework needs to be rebuilt |

For a thesis, a separate V specialist diagnosis and a main text–abstract–PPT comparison are also carried out; E15 and E16 are rated on the original 0–5 standard using the actual review evidence from the L specialist assessment, and L cannot be converted mechanically. E06 also receives a separate N specialist diagnosis and is rated on E06's own original 0–5 criteria and the specific evidence; the N score is not mechanically converted into E06 or substituted for it. The 16 items and 100 points of S_D remain unchanged; neither N nor V is added to S_D.

## 06 | D class: independent evaluation of the three chapters

Each chapter has its own maximum of 100 points and is used to locate defects; chapter scores are not added to the 100 points for the whole thesis, nor is the average of the three chapters arbitrarily taken in place of the evaluation of the whole thesis. The three chapters are defined by function; where the thesis has a different chapter structure, its chapters are mapped to the three functions of theory and method, economic analysis and empirics, and application and development.

### Chapter 1 | Theory and methodology: what exactly are we studying?

| ID | Evaluation item | Weight |
| --- | --- | --- |
| C1.1 | Core concepts and the economic problem | 20% |
| C1.2 | Assessment of existing theory and literature | 20% |
| C1.3 | The author's theoretical development | 30% |
| C1.4 | Economic mechanisms and mathematical derivation | 20% |
| C1.5 | Testable research hypotheses | 10% |

### Chapter 2 | Economic analysis and empirical research: what have we found, and what is the evidence?

| ID | Evaluation item | Weight |
| --- | --- | --- |
| C2.1 | Data and statistical definitions | 15% |
| C2.2 | Discovery of economic regularities | 25% |
| C2.3 | Reliability of the empirical research | 25% |
| C2.4 | Explanation of economic mechanisms | 25% |
| C2.5 | Verification of the research hypotheses | 10% |

### Chapter 3 | Application and development of economic mechanisms: what problems can the research results solve?

| ID | Evaluation item | Weight |
| --- | --- | --- |
| C3.1 | Integration of the results of the first two chapters | 15% |
| C3.2 | Identification of economic bottlenecks and constraints | 25% |
| C3.3 | Model application and scenario simulation | 25% |
| C3.4 | Solutions and assessment of their effectiveness | 25% |
| C3.5 | Long-term development and policy implications | 10% |

A thesis must also complete: unification of theoretical concepts; definition of choice sets and assumptions; verification of the main propositions submitted for the defence; cross-checking of values and author contributions between the thesis and published papers; the scenario and policy derivations of Chapter 3; the language and consistency of the full set of defence materials; formal verification of eligibility. If there is contrary evidence, the theory must be revised, rather than requiring later research to conform to the old conclusions.

## 09 | Manuscript status

| Status (fixed code) | Meaning | Condition |
| --- | --- | --- |
| IDEA / STUDY / DRAFT | Idea / study in progress / draft | Not yet submitted. |
| READY | Ready for submission | Internal academic, L/Q/W text, and FR final manuscript checks passed. Formal submission is pending. |
| SUBMITTED | Submitted | Formal submission completed, with traceable confirmation. |
| UNDER_REVIEW / REVISION | Under review / revision request | A normal revision request does not change the submission status; if a major defect is found, work must be paused and re-reviewed. |
| ACCEPTED | Accepted | Requires confirmation of acceptance; acceptance is not the same as having appeared in print. |
| PUBLISHED | Published | Requires the publication page, a DOI or evidence of formal publication. |
| REJECTED / WITHDRAWN | Rejected / withdrawn | A new valid submission is recorded separately. |
| UNKNOWN | Pending verification | Completion of submission must not be inferred from file names, intentions, payment of fees or dates. |

Grounds for confirming submission: a journal's acknowledgement of receipt, a submission-system record, an acceptance letter, the formal publication page, or an explicit and traceable confirmation by the user; state the source, date, journal, manuscript ID (where available) and version. Second-hand records (old conversations, presentations) are listed separately as provisional records and must be corrected if contrary evidence is found later. A manuscript that has been drafted, sent to a supervisor or uploaded as a draft must not be treated as submitted. For a thesis, confirmation of formal submission for examination replaces journal submission, but this does not automatically confer eligibility for the defence.

## 12 | Review workflow, report format and version management

Recommended workflow (may be run on a single paper or on an entire authorised directory):

1. List the relevant DOCX, PDF and PPTX files, appendices, data, code, README files, pre-specified experimental plans, outputs and submission receipts in the workspace; skip temporary, hidden and irrelevant private files. Identify each work by research ID, title in the main text, authors, date within the manuscript, submitted version and SHA-256 (where it can be computed); do not determine the latest version from a file-name suffix, modification time or file size alone. Multiple versions of the same work are counted only once; the submitted version is kept separate from the latest revised draft.

2. Read the complete main text and the necessary appendices, and actually view the figures, tables and mathematical formulas; if formulas or images in a DOCX cannot be extracted from the text, use an available local rendering / XML / image-reading method. When checking raw data, calculations and literature, operate only within the authorised scope; read code first, and avoid unsafe scripts and overwriting; do not download, publish or transmit private data on your own initiative. If tools or materials are missing, record the limitation.

3. First complete the core proposition (CP) and the six-layer completeness check in accordance with Section 01A, and build an item-by-item mapping of propositions to evidence; in accordance with Section 02A, check the closest literature and record the novelty difference and the scope of consultation: proposition ID, location in the original text, evidence type, supported / contradicted / unverified, actual economic significance, boundaries of validity and necessary additions. Check consistency among the abstract, introduction, main text, conclusion, figures and tables, and appendices; statistical associations, accounting decompositions, model assumptions and numerical simulations must not be treated as proven causal effects.

4. Score item by item with the fixed weights for D/A/N/V, outputting the reason and evidence location for each item; carry out the G1–G5 and R-depth checks. Complete the L sentence-by-sentence worksheet, scoring and independent Agent reader test in accordance with Section 14, and complete the six Q tests and the zero-defect acceptance check on the same worksheet in accordance with Section 15; L is kept separate from the academic score, and impressionistic scores are not passed off as formal sentence-by-sentence scores. Assign P0–P3 and precise revision requirements to each problem one by one, giving priority to problems that could overturn the core conclusion. Scores must not be adjusted because of deadlines, the journal or earlier high scores.

5. Check authorship and submission evidence; report the overall grade, the N novelty grade and the V grade separately. Scores must not be worked backwards to reach a particular grade.

6. For a full review, freeze the Auditor's Claims & Boundaries Ledger before narrative revision. Use a separate authorized Writer and independent Gatekeeper. Complete W01–W06 and FR on the final assessed draft. Then send the locked manuscript and necessary appendices to the Economic Judgment Committee. Share formal results and calibration cases after its first reading and core proposition are on record. Record the qualitative recommendation alongside the formal checks. Formal READY requires all applicable academic and text checks. [W-V1.0](narrative-preservation-W.md) · [FR-V1.0](final-review.md) · [J-V1.1](economic-judgment.md)

7. Output the review report and keep the historical records. If an entire project is scanned, also output a deduplicated list of works and a list of insufficient evidence. Do not renumber without authorisation, or set unknown authors / statuses as certain.

### Standard report template (copy it each time; do not overwrite history)

Review ID: ________　Date: ________　Review rules: method edition 1.3 (V2.5 / L-V1.1 / Q-V1.0 / W-V1.0 / FR-V1.0)　Work ID: ________　Type: D/A/N/V/L　Title / authors: ________　Manuscript version, path and SHA-256: ________　Actual scope of reading: ________　Materials not obtained: ________　Verification depth R0–R3: ________

Core Proposition: write one complete paragraph of academic argument in accordance with Section 01A (Proposition → Method → Evidence → Mechanism → Boundary → Value).

CP01–CP06 completeness: mark each item sufficient / partial / missing / NE, with the locations in the original text and of the evidence; no additional points.

| Dimension / proposition ID | Weight | Rating or score | Evidence location | Conclusion / deductions and limitations |
| --- | --- | --- | --- | --- |
| Expand according to the A/E/C/N/V standard used | — | NE | File / section / page / figure / table | To be completed |

Novelty comparison record: central proposition ID | closest literature (author, year, title, location in the original) | existing conclusion | new proposition / mechanism / method | evidence and limitations | N01–N05 scores / NE and reasons. If the search is restricted, record the missing items and the next verification step; do not claim that originality has been verified.

Assessed weight: ____/100; assessed score: ____; complete total (when there is no NE): ____; academic grade: ____; potential: ____ (state the conditions for achieving it; not a current score); G1–G5: ____; visual specialist assessment: ____; N specialist score / grade: ____; closest literature and the difference in new knowledge: ____; novelty gate (PASS / FAIL / UNKNOWN): ____; brief statement of the core idea (optional; does not replace the complete CP below): ____; new understanding of the real economy: ____.

| Issue ID | Section / location | Problem and specific revision requirement | Priority / status | Evidence of correction / re-review |
| --- | --- | --- | --- | --- |
| e.g. P-001 | To be completed | To be completed | P1 / open | To be completed |
| — | — | — | — | — |

Priority: P0 hard defect; P1 affects the core conclusion or obstructs understanding of an important argument; P2 affects interpretation or structure; P3 minor expression / formatting. For the L specialist assessment, see 14.8. Status: open, being revised, awaiting re-review, closed. Closing must be supported by verifiable evidence of correction; an issue cannot be closed on a verbal promise.

Language specialist assessment: L01–L07; number of applicable / assessed units and coverage for each dimension; section scores and tasks; L total / NE; core-proposition tracing; number of open P0/P1 issues; independent Agent reader results and provenance; L PASS/FAIL/UNKNOWN; path of the sentence-by-sentence worksheet and mapping of revision IDs; see Section 14 for details.

Report Q-T1–Q-T6 coverage, the six zero-defect counts in Section 15.4, and the original wording, issue types, failed tests, and revision actions for FAIL. For W report six decisions, necessary claim-and-location coverage, the locked ledger and role evidence, both directions of material defects, and the combined L/Q/W result.

Final manuscript review: record the four FR judgements with source locations, a plain-language takeaway, the most consequential repairs and the effect on readiness. See [FR-V1.0](final-review.md).

Record the Economic Judgment Committee's independent first reading, J1–J7 judgement, relevant calibration cases, reasoned recommendation, material repairs and stopping point. Maintain separate qualitative and formal conclusions. [J-V1.1](economic-judgment.md)

Submission record: journal / formal reviewing body: ____; status code: ____; date, ID, path to the evidence / user confirmation: ____; author independence: ____.

Recommended output location (not to be created or overwritten as a hard requirement): `reviews/<research ID>/<date_manuscript version>_review.md`. When machine-readable data are needed, also output JSON (null denotes unknown and must not be replaced by 0), with fields including work_id, manuscript_path, version, sha256, authors, review_type, rubric_version, review_depth, dimension_scores, novelty_scores, novelty_total, novelty_rank, novelty_comparators, novelty_gate, visual_scores, assessed_weight, partial_score, total_score, academic_rank, gates, claims, core_proposition, core_proposition_checks, issues, submission_status, submission_evidence; in addition, language_rubric_version, language_scores, language_coverage, language_total, language_chapters, language_gate, language_reader_test, language_audit_paths, language_open_issues; and, from V2.4, also statement_validity_version, statement_validity_tests, statement_validity_counts, statement_validity_gate, text_acceptance.

Version updates: minor versions refine the criteria, evidence location and templates; major versions change the academic weights, the dimensions or the hard requirements of the G class. Each evaluation is fixed to one edition of the standard; old and new manuscripts must be compared using the same standard; when the standard changes, re-evaluate them side by side and keep the old edition. Weights must not be adjusted because of review results.
