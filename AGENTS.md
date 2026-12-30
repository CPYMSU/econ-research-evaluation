# Instructions for AI agents

This repository is the economics edition of [Research Kingdom](https://github.com/CPYMSU/research-kingdom). Start with [the Skill](skills/econ-paper-review/SKILL.md) and follow the order of work of the copy that it carries.

## When you use it

- **Ask first whether the work proves a system.** Let its object stand alone and see whether the question, the main result, the explanation and the advice still stand. Then take the object out of the widest claim and read what is left. A work that explains its object only, or touches a system on the way, is filtered out, however careful it is. [Standard](skills/econ-paper-review/research-kingdom/references/system-thinking.md)
- **Never score without a benchmark.** Lock `economics` into the plan. When it does not cover the work, have agents [build one](skills/econ-paper-review/research-kingdom/references/benchmark.md#build-one-when-none-fits) first.
- **Evaluation is read-only.** Revision and writing need a separate request, the author's approval of the exact proposition and a new file. The three institute leads alone give scores.
- **Keep readings independent.** Each agent gets the manuscript and its own question. Record what really ran, and leave open what nobody has verified.
- **Write plain sentences without defensive prose** in reports and in manuscripts. State a condition once beside the claim that it changes and explain what follows from it.
- **Keep protocols and results as they are.** Never drop a failed test, change the original status of a test or invent a run, a reading or a reference. Use authorial *we* in English manuscripts.
- **Replay a historical review with its own edition.** `python skills/econ-paper-review/scripts/score_review.py REVIEW_DIR --historical` serves the weighted worksheets. Never compare their scores with current ones.

## When you change it

| You want to change | Change it here | Then |
| --- | --- | --- |
| A general rule, program or role | the Research Kingdom repository, and commit it there | `python skills/econ-paper-review/scripts/shared_skill.py take REPOSITORY` |
| What economics adds to a role | `skills/econ-paper-review/references/economics-roles.md` | `python skills/econ-paper-review/scripts/shared_skill.py agents` |
| A role that exists only here | `skills/econ-paper-review/agents/` | the same command |
| A page on economics | `skills/econ-paper-review/references/`, and its Chinese page in `zh-Hant/` | run the checks |

Never edit `skills/econ-paper-review/research-kingdom/` or the files in the root folder `agents/` by hand. The program would stop at the difference.

Before you finish, run these four commands. Record the change in `CHANGELOG.md`.

```sh
python skills/econ-paper-review/scripts/shared_skill.py check
python skills/econ-paper-review/scripts/self_test.py
python skills/econ-paper-review/scripts/test_discipline_profile.py
claude plugin validate . --strict
```
