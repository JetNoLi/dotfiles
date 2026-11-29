---
name: skill
description: Coach for writing Jet's own Claude Code skills. Plan a new one (is it a skill at all, an existing skill to adopt, hooks or rules, how it learns, plain skill or plugin) or review a written one (lint, checklist, fresh-session test). Use when Jet wants to plan, write, change or review a skill of his own (its description and triggers included), or types /skill.
argument-hint: "[plan | review] [idea, skill name or path]"
---

# /skill

**Done:** a plan ends with a skeleton SKILL.md that Jet has agreed to, written
in a worktree. A review ends with lint clean, a verdict on every checklist
item, a fresh-session test run, and learnings recorded.

Arguments: `$ARGUMENTS`

Read [references/learnings.md](references/learnings.md) first. Its rules come
from Jet's corrections and override anything below.

Pick the branch from the first word: `plan` or `review`. With no keyword, a
path or the name of an existing skill means review, and an idea means plan.
With nothing at all, ask which one in a single question.

## Where skills live

Jet's skills are folders in `~/dotfiles/claude/.claude/skills/<name>/`. Each
is symlinked into `~/.claude/skills/<name>` as
`../../dotfiles/claude/.claude/skills/<name>`. The symlinks point at the main
checkout, so do the work in a dotfiles worktree. A change goes live when it
merges. Until then, Claude Code loads the worktree's copy as
`claude:<name>` once a file under `claude/` is touched. The dotfiles repo is
public. Write skill files with the Write or Edit tool, because a heredoc
expands `$ARGUMENTS` to nothing.

## Plan

Read [references/decision-guides.md](references/decision-guides.md) now. It
holds each question's default and the signals that change it.

Interview Jet with the `grilling` skill, invoked through the Skill tool. The
frontier starts at questions 0 to 4, in order. For each question, give the
default, Claude's recommendation for this skill and the reason, and ask Jet
to confirm or change it. A question is done when Jet has answered it.

0. **Is it a skill at all?** If a CLAUDE.md line, memory, hook or subagent
   fits better, say so and stop here. Otherwise settle the basics in the
   "Basics" section of
   [references/claude-guidelines.md](references/claude-guidelines.md):
   triggers, branches, the Done line, who starts it, size and references,
   scripts.
1. **Does an existing skill cover it?** Search what is installed first. For
   an outside candidate, vet it with `/research` (its "Evaluate" route) for
   adopt, adapt or skip. Name any trigger clash either way.
2. **Does it need hooks or rules?**
3. **How does it learn?**
4. **Plain skill or plugin?**

When Jet asks for recommendations only ("just recommend"), or the run is
headless (`claude -p`), answer all five without asking, each with its
default, the recommendation and a one-line reason.

Then write the skeleton. Invoke `writing-for-agents` through the Skill tool
for the prose, and follow it for the description and the body. The skeleton
has:

- frontmatter, with `argument-hint` if it takes arguments
- the Done line, first
- an Arguments line with `$ARGUMENTS`, if it takes arguments
- one heading per branch, each with a line saying what the branch does
- a pointer for each reference file, saying when to read it

Run `${CLAUDE_SKILL_DIR}/scripts/lint.sh <skill dir>` on it and fix every
error. The plan is done when Jet agrees to the skeleton.

## Review

1. **Lint.** Run `${CLAUDE_SKILL_DIR}/scripts/lint.sh <skill dir>`. Fix each
   error. Give a verdict on each warning: fix it, or say why it stands.
2. **Checklist.** Read the "Review checklist" in
   [references/claude-guidelines.md](references/claude-guidelines.md). Give
   every item a verdict: pass, fail (with `file:line` and the fix), or n/a.
   The step is done when no item is left without a verdict.
3. **Fresh-session test.** The session that wrote a skill can't test it,
   because its context fills the gaps.
   - Write 3 prompts in Jet's words: 2 that should fire the skill and 1 near
     miss aimed at the closest rival skill.
   - Run them with `${CLAUDE_SKILL_DIR}/scripts/trigger-test.sh`. Its header
     gives the usage.
   - Then run one should-fire prompt through `claude -p` and check the output
     against the skill's Done line.
   - Use `anthropic-skills:skill-creator` for graded evals or a description
     tuning loop, and only for a skill whose output quality matters enough
     to pay for them.
4. **Learnings.** Add each correction Jet made during this run to
   [references/learnings.md](references/learnings.md), in Jet's words and
   with the fix. Then apply the promotion rule in that file.

Report the review as a table with these columns: check, verdict, where, fix.
Lead with the failures.
