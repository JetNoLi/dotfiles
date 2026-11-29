#!/usr/bin/env bash
# trigger-test.sh [-r runs] [-j jobs] [-d dir] <skill> <cases.tsv>
#
# Checks whether Claude reaches for <skill> on each query, in fresh headless
# sessions. Each line of cases.tsv is `fire<TAB>query` or `skip<TAB>query`;
# lines starting with # are ignored.
#
# A run counts as a trigger when a Skill tool call names the skill (bare or as
# `<prefix>:<skill>`), or a Read opens its SKILL.md, anywhere in the stream.
# Unlike skill-creator's run_eval.py, it doesn't stop at the first tool call,
# so a ToolSearch first doesn't count as a miss (anthropics/claude-code#32184).
#
#   -r runs  runs per query (default 3)
#   -j jobs  sessions at once (default 4)
#   -d dir   directory each session starts in (default: an empty temp dir).
#            To test a skill that isn't merged yet, pass the worktree's
#            claude/ folder, where it loads as a project skill.
#
# A fire case passes when most runs trigger; a skip case passes only when no
# run does. Exits 1 if any case fails. Sessions can't edit files or run
# Bash, and stop after 3 turns.
set -euo pipefail

runs=3 jobs=4 dir=""
while getopts "r:j:d:h" opt; do
  case $opt in
    r) runs=$OPTARG ;;
    j) jobs=$OPTARG ;;
    d) dir=$OPTARG ;;
    *) sed -n '2,22p' "$0" | sed 's/^# \{0,1\}//'; exit 2 ;;
  esac
done
shift $((OPTIND - 1))
[ $# -eq 2 ] || { echo "usage: trigger-test.sh [-r runs] [-j jobs] [-d dir] <skill> <cases.tsv>" >&2; exit 2; }
skill=$1 cases=$2
[ -f "$cases" ] || { echo "trigger-test.sh: no cases file at $cases" >&2; exit 2; }
command -v claude >/dev/null || { echo "trigger-test.sh: claude isn't on PATH" >&2; exit 2; }
command -v jq >/dev/null || { echo "trigger-test.sh: needs jq (brew install jq)" >&2; exit 2; }

work=$(mktemp -d "${TMPDIR:-/tmp}/trigger-test.XXXXXX")
trap 'rm -rf "$work"' EXIT
[ -n "$dir" ] || { dir="$work/cwd"; mkdir -p "$dir"; }
dir=$(cd "$dir" && pwd)

# Number the cases: expect<TAB>query -> one file per case.
n=0
while IFS=$'\t' read -r expect query; do
  [[ -z "${expect// }" || "$expect" == \#* ]] && continue
  [[ "$expect" == fire || "$expect" == skip ]] || { echo "trigger-test.sh: bad line (want fire or skip): $expect" >&2; exit 2; }
  n=$((n + 1))
  printf '%s\n' "$expect" > "$work/$n.expect"
  printf '%s' "$query" > "$work/$n.query"
done < "$cases"
[ "$n" -gt 0 ] || { echo "trigger-test.sh: no cases in $cases" >&2; exit 2; }

one_run() { # <case> <run>
  local c=$1 r=$2 out="$work/$1.$2.jsonl"
  (cd "$dir" && claude -p --output-format stream-json --verbose --max-turns 3 \
      --disallowedTools "Bash,Edit,Write,NotebookEdit,Agent" \
      -- "$(cat "$work/$c.query")" > "$out" 2>"$out.err") || true
  if jq -e 'select(.type == "result" and .is_error == true and ((.result // "") | test("limit|overloaded|error"; "i")))' "$out" >/dev/null 2>&1 \
     || ! jq -e 'select(.type == "result")' "$out" >/dev/null 2>&1; then
    if ! jq -e --arg s "$skill" 'select(.type == "assistant") | .message.content[]? | select(.type == "tool_use" and .name == "Skill")' "$out" >/dev/null 2>&1; then
      echo E > "$work/$c.$r.hit"; return
    fi
  fi
  if jq -e --arg s "$skill" '
      select(.type == "assistant") | .message.content[]?
      | select(.type == "tool_use")
      | select((.name == "Skill" and ((.input.skill // "") | (. == $s or endswith(":" + $s))))
            or (.name == "Read" and ((.input.file_path // "") | endswith("/" + $s + "/SKILL.md"))))
    ' "$out" >/dev/null 2>&1; then
    echo 1 > "$work/$c.$r.hit"
  else
    echo 0 > "$work/$c.$r.hit"
  fi
}
export -f one_run
export work dir skill

for c in $(seq 1 "$n"); do for r in $(seq 1 "$runs"); do echo "$c $r"; done; done \
  | xargs -P "$jobs" -n 2 bash -c 'one_run "$0" "$1"'

pass=0 void=0
printf '%-6s %-5s %-5s %s\n' result want hits query
for c in $(seq 1 "$n"); do
  expect=$(cat "$work/$c.expect")
  errs=$(cat "$work/$c".*.hit | grep -c E || true)
  [ "$errs" -eq 0 ] || { printf 'ERROR  %d of %d runs failed (usage limit or API error), so this case is void: %s\n' "$errs" "$runs" "$(cat "$work/$c.query")"; void=1; continue; }
  hits=$(cat "$work/$c".*.hit | paste -sd+ - | bc)
  if [ "$expect" = fire ]; then ok=$(( hits * 2 > runs )); else ok=$(( hits == 0 )); fi
  [ "$ok" -eq 1 ] && { res=PASS; pass=$((pass + 1)); } || res=FAIL
  printf '%-6s %-5s %d/%-3d %s\n' "$res" "$expect" "$hits" "$runs" "$(cat "$work/$c.query")"
done
echo "$pass of $n cases right ($skill, $runs runs each, from $dir)"
[ "$void" -eq 0 ] || { echo "Some runs errored; rerun once the limit resets." >&2; exit 3; }
[ "$pass" -eq "$n" ]
