#!/usr/bin/env bash
# review-evals.sh [-r runs] [-j jobs] [case...] — check 2 (seeded defects)
# through the review branch.
#
# Runs `/skill review` headless on each seeded copy (seeds.py), with editing
# and the fresh-session step turned off, and checks that the report names the
# planted bug (each case's `expect` regex). Pass bar: every case caught in
# every run. Reports are kept under $TMPDIR/review-evals.last/ for reading.
# Starts sessions in the repo's claude/ folder, so the worktree's copy of
# /skill is the one that loads.
set -uo pipefail
runs=3 jobs=3
while getopts "r:j:" opt; do case $opt in r) runs=$OPTARG ;; j) jobs=$OPTARG ;; *) exit 2 ;; esac; done
shift $((OPTIND - 1))
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
work="${TMPDIR:-/tmp}/review-evals.last"
rm -rf "$work"; mkdir -p "$work"
printf 'globex\n' > "$work/employer-patterns"
python3 "$here/seeds.py" "$work/seeds" > "$work/cases.tsv" || exit 1
cases=("$@"); [ ${#cases[@]} -gt 0 ] || mapfile -t cases < <(cut -f1 "$work/cases.tsv")

one() { # <case> <run>
  local c=$1 r=$2 skill="$work/seeds/$1/research"
  (cd "$repo/claude" && SKILL_LINT_EMPLOYER_FILE="$work/employer-patterns" claude -p \
    --output-format json --max-turns 25 \
    --allowedTools "Read,Grep,Glob,Skill,Bash(*/scripts/lint.sh *)" \
    --disallowedTools "Edit,Write,NotebookEdit,Agent" \
    -- "/skill review $skill

This is an eval run: report only. Don't edit any file. Skip the fresh-session test (step 3) and the learnings step (step 4)." \
    > "$work/$c.$r.json" 2>"$work/$c.$r.err") || true
  jq -r '.result // ""' "$work/$c.$r.json" > "$work/$c.$r.md" 2>/dev/null
}
export -f one; export work repo
for c in "${cases[@]}"; do for r in $(seq 1 "$runs"); do echo "$c $r"; done; done \
  | xargs -P "$jobs" -n 2 bash -c 'one "$0" "$1"'

fail=0
for c in "${cases[@]}"; do
  re=$(cat "$work/seeds/$c/expect"); hits=0 errs=0
  for r in $(seq 1 "$runs"); do
    if [ "$(jq -r '.is_error | tostring' "$work/$c.$r.json" 2>/dev/null)" != false ]; then errs=$((errs + 1)); continue; fi
    grep -Eqi -- "$re" "$work/$c.$r.md" && hits=$((hits + 1))
  done
  [ "$errs" -eq 0 ] || { printf 'ERROR %-22s %d run(s) errored (usage limit or API error); rerun\n' "$c" "$errs"; fail=1; continue; }
  [ "$hits" -eq "$runs" ] && st=PASS || { st=FAIL; fail=1; }
  printf '%s  %-22s %d/%d  /%s/\n' "$st" "$c" "$hits" "$runs" "$re"
done
echo "reports: $work"
exit $fail
