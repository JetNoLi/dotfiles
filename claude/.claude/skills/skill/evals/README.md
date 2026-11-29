# /skill regression set

Rerun this set after every change to /skill, and fix the general case rather
than the test. Stop when checks 1–4 pass, or after three rounds. If it's
still failing after three rounds, the design is wrong, not the wording.

| # | Check | Run | Pass bar |
|---|---|---|---|
| 1 | Lint against Jet's skills, and against /research and /diagram as they were before PR #22 | `lint-evals.sh` | No errors on today's skills. Exactly `research/SKILL.md:12` and `diagram/SKILL.md:14` on the old copies |
| 2 | Seeded defects (`seeds.py`): lost `$ARGUMENTS`, a workflow summary in the description, a nested reference, no Done line, an employer string, a trigger clash | `lint-evals.sh` for the four lint can see; `review-evals.sh` for all six | Every bug caught, in 3 of 3 review runs |
| 3 | Replay past skills through the plan branch (`replay.tsv`), with a no-coach baseline | `replay-evals.sh`, then grade by hand | 4 of 5 match what Jet chose, and the coach beats the baseline |
| 4 | Trigger set (`triggers.tsv`), 3 runs each | `../scripts/trigger-test.sh -d <repo>/claude skill triggers.tsv` | 9 of 10 right, and no near miss fires |
| 5 | Watched dry run: Jet uses it on one small real skill in a fresh session | by hand | Jet would use it again unprompted |

Checks 2–4 start headless `claude` sessions in the repo's `claude/` folder,
where the worktree's copy of /skill loads as a project skill. They cost
about 60 sessions in all, so run check 1 alone for a wording tweak.

Results go in [results.md](results.md), newest first.
