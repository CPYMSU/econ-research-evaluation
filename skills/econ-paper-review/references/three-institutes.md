# Assess an economics work

A request to evaluate a whole paper, thesis or revision uses the [Three Institutes Charter](../research-kingdom/references/three-institutes.md) of Research Kingdom. Each lead counts one score from 0 to 100 with the [institute scores](../research-kingdom/references/institute-scores.md) and estimates the [expected influence](../research-kingdom/references/expected-influence.md). This page says what economics adds. [中文說明](zh-Hant/system-and-benchmark.zh-Hant.md)

## First the Taste desk

**Is there an economic idea, does it hold together, and does it reach the people who judged and chose?** An editor answers this before anybody reviews the work. Run `creative-core` as the first editor. For a rejection run `research-question` as the second one, alone and if possible on another AI model. The [desk page](../research-kingdom/references/taste-desk.md) gives the reading, the eight questions, the four grounds and the record.

| The work | Decision |
| --- | --- |
| counts firms, plants or purchases and never says why anybody decides differently | `REJECT`, `PHENOMENON` |
| derives an outcome from equations alone and shows neither a real event nor anybody who judged | `REJECT`, `ORIGIN` |
| finds that demand rose and concludes that investment needs a subsidy | `REJECT`, `BROKEN` |
| shows why a new road fills up until the old congestion is back ([Duranton and Turner, 2011](https://doi.org/10.1257/aer.101.6.2616)) | `SEND` |

The first three are of a common kind and belong to no particular paper. A rejected work has a Taste score of 0, no review follows, and the report opens with the exact passage where the argument stops. When the two editors disagree, the work goes on.

**The author always receives the [complete report](../research-kingdom/references/taste-desk.md#every-reading-ends-in-a-complete-report) of the desk,** with the next step and the advice of each editor. In economics the next step usually goes from an observed quantity to what the people expected when they decided. `check` writes the report beside the record. Add `--language zh-Hant` to `card` and to `plan` for an author who reads Chinese.

## The first line of every report

**Does the work prove how an economy runs, or does it explain its own object?** Let the object stand alone, so that it changes nothing for the others and they change nothing for it, and see whether the argument falls. Then copy its widest claim, take the market, the product, the country and the policy out, and read what is left. [The two decisive tests](../research-kingdom/references/system-thinking.md#two-decisive-tests)

| The work says | When its object stands alone | Without its object | Verdict |
| --- | --- | --- | --- |
| "The subsidy raised employment by two percent and should be extended." | The question, the result and the advice still stand, because nobody asked what the other firms did. | A measure raised a number and should continue. | `PHENOMENON` |
| "It is not their intrinsic characteristics that trap people in poverty but their circumstances." ([Balboni and others, 2022](../research-kingdom/references/system-papers.md#from-a-television-to-poverty)) | If what people own had no influence on the work that they can do, there would be no trap to find and no reason to give once and enough. | What holds people where they are lies in what surrounds them and not in what they are. | `SYSTEM` |

The first sentence is of a common kind and belongs to no particular paper. The second comes from a real one, and its evidence carries it. A `PHENOMENON` can be careful, useful and worth publishing. It is filtered out all the same. The sum of its points for Taste is divided by two, and it receives no formal grade. Tell the author what still stands, which proof is missing, how the argument would have to be rebuilt and which real paper shows how it can be done. Never offer a closing sentence as the way out.

## The bar

Lock the benchmark `economics` into the plan. It names the works that a new one stands beside and the demands of the strictest economists on proof.

```sh
python research-kingdom/scripts/benchmark.py show economics
```

Economic history, law, engineering or medicine may enter an economics journal, and still another field decides what counts as proof there. When the list does not cover the work, have agents [build a benchmark](../research-kingdom/references/benchmark.md#build-one-when-none-fits) first. Without one every score stays provisional.

## Set the basis for comparison

Record the field, the design, the kind and the scope of the main claim, the evidence that it cannot do without, and the scope of the review. Take these from the actual question of the work. A source that is missing does not change the kind of claim that the text makes.

| Claim | What it needs |
| --- | --- |
| A theorem under stated assumptions | The path from the assumptions to the result, a search for counterexamples and the conditions under which the result changes. A regression is outside this claim. |
| A description or an association | What the sources measure, the sample, the units, the uncertainty, and whether the pattern can be found again in the same evidence |
| A causal effect or the effect of a policy | A comparison and identifying assumptions that isolate the effect. An association by itself leaves this requirement unmet. |
| A result of a simulation | Setup, inputs and a run that others can repeat. A statement about the real world needs its own validation. |

A method that the claim does not need is out of scope. It earns nothing and moves no weight elsewhere. If evidence is missing that the central claim cannot do without, the full score stays open and a narrower one may be given for its own scope. Compare two numbers only when the questions, the kinds of claim, the burden of proof, the coverage, the benchmark and the scoring rules match.

## The agents

The records use the names of the roles. The agents carry the same names with hyphens. Some keep the name under which this plugin first published them.

| Role in the records | Agent |
| --- | --- |
| `research_council`, `research_question`, `research_methods`, `research_evidence`, `research_publication`, `research_discipline`, `research_journal_strategy` and all `research_quality_…` | the same with hyphens, such as `research-council` and `research-quality-lead` |
| `research_creative_chair`, `research_creative_core` and the other six of the committee | `creative-chair`, `creative-core` and so on |
| `research_originality` | `novelty-comparator` |
| `research_visuals` | `figure-reviewer` |
| `research_language` | `statement-auditor` |
| `research_reader` | `independent-reader` |
| `research_author_liaison` | `author-requirements-liaison` |
| `research_writer` | `narrative-writer` |

`core-proposition-reviewer` reconstructs the argument of an economics manuscript and is the best first specialist for Scientific Assessment. `discipline-calibration-council` checks rubrics and can serve as the challenger of a new benchmark.

## Run the assessment

Work in a private folder. The commands are those of the [charter](../research-kingdom/references/three-institutes.md#record-and-verify-a-run), and the programs lie in this Skill.

```sh
python research-kingdom/scripts/taste_desk.py card --source manuscript.md --out desk.json
python research-kingdom/scripts/taste_desk.py check desk.json
python research-kingdom/scripts/institute_review.py plan --work-id PAPER --source manuscript.md --version v3 --scope "Full manuscript" --comparison-basis basis.json --benchmark economics --desk desk.json --out joint.json
python research-kingdom/scripts/institute_review.py first-read-card joint.json academic --out academic.card.json
```

1. Go on only after the desk has decided `SEND`. Start `research-council`, `creative-chair` and `research-quality-lead` in fresh contexts, each with the manuscript, a neutral task and nothing else. Save every reply word for word before you go on.
2. Start the specialists. They work alone and give no scores.
3. Seal the first reading and go on with the same lead. It now receives its specialists' replies, the evidence, the state of the proposition and the benchmark.
4. Each lead reads the closest primary work and works of the benchmark, does a piece of the work itself and decides its twenty statements with quoted passages. Give a second reader, if possible on another AI model, the same statements.
5. Seal the three judgments before anybody exchanges them, then check them together and write the [report](../templates/report.md).

A complete assessment of an economics paper also records the [capacity score](../research-kingdom/references/comprehensive-research-score.md). `research-council` owns CR03 and CR04, `creative-chair` CR01 and CR06, and `research-quality-lead` CR02 and CR05.

If the host cannot open separate contexts, call the result a set of role perspectives of one model. Never invent a run, a reading or a reference.

## Three opinions for the author

Each lead puts its own `opinion` into its judgment, with a number or without one: its view, what stands, and one to five pieces of [independent advice](../research-kingdom/references/independent-opinions.md). `seal` refuses a judgment without it. `prepare-exchange` writes all three side by side into a file that ends in `.opinions.md`. Hand it over whole.

## Read the results together

Show the verdict on the system, the benchmark, the three scores, the scope that each lead really examined, the execution and the scientific status. The mean needs three numbers for the same scope. It is provisional while a judgment or the execution is provisional, and it is diagnostic when the science is on HOLD or FAIL. A `PHENOMENON` gives the mean the status `FILTERED`. The three numbers stay visible, and the opening of the report also says when an institute expects a great influence all the same.

## A second paper beside this one

The closest work and the works of the benchmark inform the judgment through what they show. Score a second paper only when the user asks for it, and then under the same plan, the same benchmark and the same rules.
