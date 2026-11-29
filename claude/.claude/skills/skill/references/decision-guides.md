# Decision guides for the plan branch

Each question has a default. Take it unless one of its signals applies.

## 0. Is it a skill at all?

| Signal | Put it in |
|---|---|
| Claude gets a convention wrong twice | CLAUDE.md (always loaded, under 200 lines) |
| The same playbook pasted three times | A skill |
| A side task floods the conversation | A subagent, or a skill with `context: fork` |
| It must happen every time | A hook |
| A fact learned about Jet or a project | Memory |

Default: a skill only when it is a playbook Jet reuses. A one-line convention
goes in CLAUDE.md.

## 1. Does an existing skill cover it?

Default: build only when nothing fits.

- Search the installed descriptions first: `~/.claude/skills`, the synced
  claude.ai skills, and plugin skills (`lint.sh` lists the overlaps it finds).
- Then search anthropics/skills, mattpocock/skills, obra/superpowers and
  compound-engineering.
- Vet an outside candidate through `/research` (the "Evaluate" route) and
  decide:
  - **Adopt**: vendor it unchanged into `claude/.claude/skills/<name>/`, with
    a LICENSE naming the upstream URL and commit SHA (see `grilling/LICENSE`).
  - **Adapt**: fork it, and note where it came from in its LICENSE.
  - **Skip**: build Jet's own.
- Check for a trigger clash in every case. A clash is settled by routing in
  the description ("Use this instead of X for …"), by setting the rival to
  `name-only` with `skillOverrides`, or by dropping one of the two. Plugin
  skills ignore `skillOverrides`.

## 2. Does it need hooks or rules?

Default: none.

- A rule that must hold every time goes in a hook. Use a Claude Code hook in
  `~/.claude/settings.json`. Use a git hook in dotfiles (`.githooks/`) when
  edits made outside Claude, such as in nvim, must be caught too.
- Fresh state at the start comes from `` !`cmd` `` in the skill body, or from
  a SessionStart or UserPromptSubmit hook when it must load without the
  skill.
- Guidance tied to files, which must apply even when the skill isn't loaded,
  goes in a path rule under `~/.claude/rules/`.
- wb's hooks are merged by `scripts/.config/scripts/tmux/claude-hooks-merge.sh`
  (run by `install.sh`). A new Claude Code hook for a skill follows that
  pattern.

## 3. How does it learn?

Default: no learnings file until a mistake repeats.

- Then add `references/learnings.md` with the promotion path: one line per
  mistake, in Jet's words with the fix. After the second time, a rule in the
  body. After that, a script or hook check.
- Facts about Jet go to memory. Facts about a repo go to that repo's docs.
- A trial skill gets a verdict date: keep, trim or drop.

## 4. Plain skill or plugin?

Default: a plain skill in dotfiles.

- Choose a plugin when skills, hooks and agents must ship together, when Jet
  will share them, or when `claude plugin eval` gating is wanted.
- A plugin costs `/plugin:name` namespacing, a reload after every edit
  (plugin skills are cached when a session starts), and no `skillOverrides`
  control.
