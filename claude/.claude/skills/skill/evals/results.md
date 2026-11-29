# Results

Newest first.

## 2026-11-29: first build (round 1 of 3)

Claude Code 2.1.332, run from the worktree before merge.

| # | Check | Result |
|---|---|---|
| 1 | Lint | **Pass.** No errors on today's 11 skills. Two warnings, both real clashes from the research audit: handoff vs ce-handoff, prototype vs ce-prototype. The pre-#22 copies give exactly `research/SKILL.md:12` and `diagram/SKILL.md:14`. |
| 2 | Seeded defects | **Pass.** Lint caught 4 of 4: lost `$ARGUMENTS`, nested reference, employer string, trigger clash. The review branch caught 6 of 6 in 3 of 3 runs (18/18). The reports were read as well as regex-matched, and no "missing Done line" was raised against the seeds that have one. |
| 3 | Replay | **Pass, 5 of 5** (decide counts as partial). family: hooks. grill-me: adopt grilling and add a thin wrapper. prototype: flags the ce-prototype clash. diagram: run as a trial with a verdict date. decide: script the deterministic parts (proposed in general, without naming a validator). The baseline without the coach matched about 2 of 5: family and prototype, with no trial and no adopt. |
| 4 | Triggers | **Pass, 10 of 10** after one tuning step. The first run missed "check the description and triggers of my handoff skill" (0/3), so the description gained "(its description and triggers included)". Then fire went 5/5 at 3/3 each, and skip 5/5 at 0/3 each. |
| 5 | Watched dry run | Not run yet. Jet runs it on one small real skill. |

Problems found in the harness and fixed in this round:

- A usage limit made runs return a limit message, which was scored as a miss. The runners now report ERROR instead.
- `jq '.is_error // true'` turns `false` into `true`. Fixed to use `tostring`.
- In the first replay, both runs could see the skill being replayed, so every answer was "it already exists". Each run now starts in an empty folder with that skill turned off.
