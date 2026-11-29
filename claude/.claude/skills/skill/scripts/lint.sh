#!/usr/bin/env bash
# lint.sh [--no-overlap] <skill dir or SKILL.md>... — lint Claude Code skills.
#
# Errors (exit 1): frontmatter that doesn't parse; a name that doesn't match
# its folder; a missing or over-long description; an Arguments line or
# argument-hint with no $ARGUMENTS placeholder; a referenced file that
# doesn't exist; a body of 500 lines or more; an employer string.
# Warnings: a description with no "Use when" triggers; a nested reference;
# trigger overlap with an installed skill (personal, claude.ai-synced or
# plugin). --no-overlap skips the overlap check.
#
# Employer patterns live outside the repo, one regex per line, in
# ~/.config/skill-lint/employer-patterns (or $SKILL_LINT_EMPLOYER_FILE).
# Also run by dotfiles' .githooks/pre-commit on staged skills.
set -euo pipefail
exec python3 "$(dirname "${BASH_SOURCE[0]}")/lint.py" "$@"
