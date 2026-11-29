# Claude skill guidelines

Contents: Basics · House choices · Mechanics · Review checklist · Sources

## Basics

Settle each of these for a new skill in plan question 0.

- **Triggers.** Write the description in the third person: one sentence
  saying what the skill does, then "Use when …". Give one trigger per
  branch, in words Jet actually types, and put the leading word first.
- **Branches.** List the distinct cases the skill handles. Inline what every
  branch needs, and put what only some branches need in a reference file.
- **Done line.** State the completion criterion first, in words Claude can
  check.
- **Who starts it.** A skill is model-invoked when Claude or another skill
  must reach it. It is user-invoked (`disable-model-invocation: true`, with a
  one-line human-facing description) when it only ever runs by hand, or when
  it has side effects that Jet always starts by hand. To keep a skill callable
  without its description in the listing, set it to `name-only` in
  `skillOverrides`.
- **Size and references.** Keep the body under 500 lines, with the rules
  that matter most near the top. Link every reference straight from
  SKILL.md and say when to read it. Give a reference of more than 100 lines
  a table of contents.
- **Scripts.** Script the deterministic, fragile parts. Call each script as
  `${CLAUDE_SKILL_DIR}/scripts/x.sh` and say whether to run it or read it. A
  script reports its own errors and says what to do next.

## House choices

These are Jet's choices where the sources disagree.

- **Positive rules.** Say what to do. Keep "never" for real guardrails, such
  as the public repo or sending code to hosted renderers, and pair each one
  with the positive target. (Pocock; superpowers allows prohibitions for
  discipline skills only.)
- **Specific triggers rather than pushy ones.** Anthropic's skill-creator
  advises a description that is "a little bit pushy". Jet has about 60
  skills installed, so this house uses precise triggers in Jet's words and routes against the
  rival skill where two overlap.
- **Collapse synonyms.** Write one trigger per real branch. Words that rename
  the same branch count once. (Pocock, CE; superpowers disagrees.)
- **Done line first.** Put it before the steps, not in a late section.
  (CE's **Done:**, Pocock's "It's working if".)
- **Claude Code only.** `${CLAUDE_SKILL_DIR}` and Claude Code frontmatter
  fields are fine. Rules shared between skills live with their owner, such
  as wb's help text, and each skill names the condition rather than copying
  the rule.
- **Test in proportion to the change.** A new skill gets the fresh-session
  test. A wording tweak gets a lint run.

## Mechanics

Checked against Claude Code 2.1.332 on 2026-11-28.

- Only the name and description load at startup, at about 100 tokens a
  skill. The body loads when the skill runs.
- The whole skill listing gets 1% of the context window. When it overflows,
  the descriptions of the least-used skills are dropped first, without a
  warning. Check the Skills row in `/context`.
- Claude Code cuts `description` plus `when_to_use` at 1,536 characters
  (`skillListingMaxDescChars`). The API and claude.ai limit is 1,024.
- After compaction, only the first 5k tokens of each skill are put back.
- `skillOverrides` in settings maps a skill name to `on`, `name-only`,
  `user-invocable-only` or `off`. Setting `name-only` drops the description
  from the listing. Verified 2026-11-28 with `claude -p --settings`:
  - The Skill tool can still invoke a `name-only` skill, so other skills
    can still call it.
  - The setting works on synced claude.ai skills, under the bare name or the
    `anthropic-skills:` name.
  - Plugin skills ignore it. Manage those through `/plugin`.
- `disable-model-invocation: true` removes the description from Claude's
  context, and Claude Code blocks Claude from calling the skill unless
  `/name` appears in the message. `user-invocable: false` hides the skill
  from the `/` menu.
- Claude Code fields outside the agentskills spec, such as `argument-hint`,
  `context` and `paths`, are ignored without an error in Claude Code. They
  fail a claude.ai upload.
- When a body has no `$ARGUMENTS`, Claude Code appends the arguments to the
  end, so a lost placeholder hides as a wrong line rather than an error.
- `` !`cmd` `` injects the command's output before Claude reads the skill.
  If the command fails, the whole invocation aborts.
- `allowed-tools` pre-approves tools for the turn that invokes the skill.
- Edits to personal skills reload live. Plugin skills are cached when a
  session starts.
- `/skill-doctor` flags skills that are never invoked.
  `claude plugin validate` checks frontmatter.

## Review checklist

Give every item a verdict in the review branch.

**Frontmatter and invocation**

1. The name is lowercase with hyphens, at most 64 characters, matches the
   folder, and doesn't contain "claude" or "anthropic".
2. The description opens with what the skill does. It doesn't summarise the
   steps. An agent that reads a workflow summary follows it instead of the
   body.
3. The triggers name one case per branch, in Jet's words, with synonyms
   collapsed.
4. Every trigger clash that lint reports is routed in the description,
   settled with `skillOverrides`, or accepted after a trigger test.
5. The choice of who starts it fits: model-invoked only if Claude or another
   skill must reach it.
6. A skill that takes arguments has an `argument-hint` and places
   `$ARGUMENTS`.

**Body**

7. A Done line comes first.
8. Branch selection comes early and is explicit.
9. Each step ends on a criterion Claude can check.
10. Rules are positive. Any "never" is a guardrail and is paired with the
    positive target.
11. No no-ops: every sentence changes behaviour compared with Claude's
    default. There are no slogans like "be thorough".
12. Where the skill delegates to wb or another skill, it names the
    condition and doesn't copy the other's rules.
13. The body is under 500 lines, and the rules that must survive compaction
    are near the top.

**References and scripts**

14. Every reference is linked straight from SKILL.md, one level deep, with a
    cue for when to read it. A reference over 100 lines has a contents line.
15. Scripts are called through `${CLAUDE_SKILL_DIR}`, say whether to run or
    read them, and report their errors with a next step.

**Repo**

16. Nothing names the employer, work systems or colleagues, because the
    repo is public.
17. A vendored skill is unchanged and has a LICENSE naming the upstream URL
    and SHA.
18. The skill is symlinked into `~/.claude/skills` (or is about to be, at
    merge), and any `skillOverrides` change is noted in the PR, since
    `~/.claude/settings.json` isn't tracked.

**Testing**

19. The skill was trigger-tested in a fresh session, including a near miss
    against its closest rival.

## Sources

| Source | Checked |
|---|---|
| Claude Code skills docs, https://code.claude.com/docs/en/skills | 2026-11-28 |
| Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | 2026-11-28 |
| Agent Skills overview, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | 2026-11-28 |
| Claude Code features overview, https://code.claude.com/docs/en/features-overview | 2026-11-28 |
| Anthropic's built-in skill-creator (`anthropic-skills:skill-creator`) | 2026-11-28 |
| Matt Pocock's writing-for-agents (vendored here at bbadaa6) | 2026-11-28 |
| Compound Engineering 3.31.0: `AGENTS.md`, `CODING_STANDARDS.md`, `ce-skill-work` | 2026-11-28 |
| obra/superpowers `writing-skills` | 2026-11-28 |
| agentskills spec, https://agentskills.io/specification | 2026-11-28 |
| anthropics/claude-code#32184 (run_eval.py misses after ToolSearch) | 2026-11-28 |
| Scott Spence, skill activation measurements (third party) | 2026-11-28 |

Refresh this file with a `/research` best-practices pass at the verdict
sitting.
