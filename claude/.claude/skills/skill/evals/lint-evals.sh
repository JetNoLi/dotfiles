#!/usr/bin/env bash
# lint-evals.sh — checks 1 and 2 (the lint half) of the regression set.
#
# 1. Lint every skill in claude/.claude/skills: no errors. Then lint
#    /research and /diagram as they were before PR #22 restored $ARGUMENTS:
#    exactly two errors, at research/SKILL.md:12 and diagram/SKILL.md:14.
# 2. Lint each seeded-defect copy (seeds.py): the planted bug is reported
#    where lint can see it. The rest are left to review-evals.sh.
# Exits 1 on any miss. Run from anywhere inside the dotfiles repo.
set -uo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
lint="$here/../scripts/lint.sh"
repo=$(git -C "$here" rev-parse --show-toplevel)
work=$(mktemp -d "${TMPDIR:-/tmp}/lint-evals.XXXXXX")
trap 'rm -rf "$work"' EXIT
fail=0
ok()  { printf 'PASS  %s\n' "$1"; }
bad() { printf 'FAIL  %s\n' "$1"; fail=1; }

# 1a. Current skills: no errors.
out=$("$lint" "$repo"/claude/.claude/skills/*/ 2>&1)
if grep -q ': error:' <<<"$out"; then bad "current skills lint clean"; grep ': error:' <<<"$out"; else ok "current skills lint clean"; fi
grep ': warn:' <<<"$out" | sed 's/^/      /'

# 1b. Before PR #22: exactly the two lost-$ARGUMENTS errors.
git -C "$repo" archive c62b6f6^ claude/.claude/skills/research claude/.claude/skills/diagram | tar -x -C "$work"
out=$("$lint" --no-overlap "$work"/claude/.claude/skills/research "$work"/claude/.claude/skills/diagram 2>&1)
errs=$(grep ': error:' <<<"$out" | sed 's|.*/claude/.claude/skills/||'  | cut -d: -f1,2 | sort | tr '\n' ' ')
if [ "$errs" = "diagram/SKILL.md:14 research/SKILL.md:12 " ]; then ok "pre-#22 research:12 and diagram:14, nothing else"
else bad "pre-#22: expected diagram/SKILL.md:14 research/SKILL.md:12, got: ${errs:-none}"; fi

# 2. Seeded defects that lint can see.
printf 'globex\n' > "$work/employer-patterns"
python3 "$here/seeds.py" "$work/seeds" > "$work/cases.tsv" || exit 1
while IFS=$'\t' read -r case want; do
  [ "$want" = "-" ] && { printf 'SKIP  seeded %s (review only)\n' "$case"; continue; }
  out=$(SKILL_LINT_EMPLOYER_FILE="$work/employer-patterns" "$lint" "$work/seeds/$case/research" 2>&1)
  if grep -Eq "$want" <<<"$out"; then ok "seeded $case"; else bad "seeded $case: lint didn't report /$want/"; sed 's/^/      /' <<<"$out"; fi
done < "$work/cases.tsv"

# The base fixture itself must lint clean, or the seeds prove nothing.
out=$("$lint" "$here/fixtures/research" 2>&1)
if grep -q ': error:' <<<"$out"; then bad "base fixture lints clean"; else ok "base fixture lints clean"; fi
exit $fail
