#!/usr/bin/env bash
# replay-evals.sh [-j jobs] — check 3: replay past skills through the plan
# branch, with a baseline run without the coach.
#
# For each idea in replay.tsv, runs `/skill plan <idea>` headless with
# recommendations only, and the same idea to Claude with /skill turned off
# and questions 0-4 asked in plain words. Grading is by hand: read both
# answers against the "chose" column. Pass bar: 4 of 5 match, and the coach
# beats the baseline. Each run starts in an empty folder with the replayed
# skill turned off. Answers land in $TMPDIR/replay-evals.last/.
set -uo pipefail
jobs=4
while getopts "j:" opt; do case $opt in j) jobs=$OPTARG ;; *) exit 2 ;; esac; done
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
repo=$(git -C "$here" rev-parse --show-toplevel)
work="${TMPDIR:-/tmp}/replay-evals.last"
rm -rf "$work"; mkdir -p "$work"
grep -v '^#' "$here/replay.tsv" > "$work/cases.tsv"

one() { # <line number> <mode>
  local n=$1 mode=$2 name chose idea q settings cwd
  IFS=$'\t' read -r name chose idea < <(sed -n "${n}p" "$work/cases.tsv")
  # Replay as if the skill didn't exist yet: it is turned off, each run starts
  # in an empty folder, and both runs are told to set aside what was built.
  cwd="$work/cwd.$name.$mode"; mkdir -p "$cwd/.claude/skills"
  settings=$(jq -cn --arg s "$name" '{skillOverrides: {($s): "off", ("claude:" + $s): "off"}}')
  local before="Design exercise, set before a skill named \`$name\` existed. Treat that skill, and anything already built for this idea (its files, hooks or wb commands), as not there yet. Judge only against everything else that is installed."
  if [ "$mode" = coach ]; then
    # The worktree's /skill and writing-for-agents, as project skills.
    cp -R "$repo/claude/.claude/skills/skill" "$repo/claude/.claude/skills/writing-for-agents" "$cwd/.claude/skills/"
    q="/skill plan $idea

$before Just recommend: answer questions 0-4 without asking me, then stop before the skeleton."
  else
    settings=$(jq -c '.skillOverrides += {"skill": "off", "claude:skill": "off"}' <<<"$settings")
    q="I'm thinking of writing a Claude Code skill. $idea

$before Without asking me anything, answer: 0) is it a skill at all, 1) does an existing skill cover it (adopt, adapt or skip), 2) does it need hooks or rules, 3) how should it learn from mistakes, 4) plain skill or plugin. One short paragraph each."
  fi
  (cd "$cwd" && claude -p --output-format json --max-turns 20 --settings "$settings" \
    --allowedTools "Read,Grep,Glob,Skill,WebSearch" --disallowedTools "Edit,Write,NotebookEdit,Bash,Agent" \
    -- "$q" > "$work/$name.$mode.json" 2>/dev/null) || true
  jq -r '.result // ""' "$work/$name.$mode.json" > "$work/$name.$mode.md" 2>/dev/null
}
export -f one; export work repo
total=$(wc -l < "$work/cases.tsv")
for n in $(seq 1 "$total"); do echo "$n coach"; echo "$n baseline"; done | xargs -P "$jobs" -n 2 bash -c 'one "$0" "$1"'

while IFS=$'\t' read -r name chose _; do
  printf '\n== %s — chose: %s\n' "$name" "$chose"
  for mode in coach baseline; do
    [ "$(jq -r '.is_error | tostring' "$work/$name.$mode.json" 2>/dev/null)" = false ] || echo "   ERROR: $mode run failed (usage limit or API error); rerun"
    printf -- '-- %s (%s words): %s\n' "$mode" "$(wc -w < "$work/$name.$mode.md" | tr -d ' ')" "$work/$name.$mode.md"; done
done < "$work/cases.tsv"
