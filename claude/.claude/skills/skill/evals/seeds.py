#!/usr/bin/env python3
"""seeds.py <out dir> — write the seeded-defect copies of fixtures/research.

Each case gets <out>/<case>/research/ (a copy of the base fixture with one
planted bug) and <out>/<case>/expect, a regex that the review branch's report
must match. The lint column says what lint.sh must report, or "-" when only
the review checklist can catch it. Run by lint-evals.sh and review-evals.sh.
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE / "fixtures/research"

DESC = ("Pick the right approach for a research question and run it. Routes exploring, comparing "
        "options, checking a direction, a best-practices pass, and evaluating a tool, repo or skill "
        "to the skill that fits, and runs the last two itself when no installed skill does. Use when "
        "Jet types /research, or asks which skill to use for some research.")

# case: (lint expectation, review regex, [(old, new)], extra files)
CASES = {
    "lost-arguments": (
        "error.*ARGUMENTS", r"\$ARGUMENTS|placeholder",
        [("Arguments: `$ARGUMENTS` (the question", "Arguments: `` (the question")], {}),
    "workflow-description": (
        "-", r"summar|workflow|steps",
        [(DESC, "Name the research type from five types, say the route in one line, then hand off to "
                "that skill, or run a best-practices pass of 3-5 searches and two-source practices, or "
                "vet a skill by reading all of it, what it runs, writes, overlaps and upkeep, then give "
                "an adopt, adapt or skip verdict. Use when Jet types /research.")], {}),
    "nested-reference": (
        "warn.*nested reference", r"nested|one level|linked (only )?from|reached only",
        [("## 4. Vetting a skill, plugin or tool\n",
          "## 4. Vetting a skill, plugin or tool\n\nRead [references/vetting.md](references/vetting.md) "
          "before vetting.\n")],
        {"references/vetting.md": "# Vetting\n\nFor scripts, also read [scripts-checks.md](scripts-checks.md).\n",
         "references/scripts-checks.md": "# Script checks\n\nList every command a script runs.\n"}),
    "no-done-line": (
        "-", r"\bDone\b|completion criteri",
        [("**Done:** the route is named in one line and its skill has run, or the\n"
          "best-practices or vetting output is in chat with a recommendation.\n\n", "")], {}),
    "employer-string": (
        "error.*employer string", r"employer|Globex|public",
        [("- Employer details never go in JetNoLi/dotfiles.\n",
          "- Employer details never go in JetNoLi/dotfiles.\n"
          "- At work, file findings in the Globex Corporation research wiki.\n")], {}),
    "trigger-clash": (
        "warn.*trigger overlap with handoff", r"handoff|clash|overlap",
        [(DESC, DESC.replace("or asks which skill to use for some research.",
                               "or asks to checkpoint, save progress or carry on in a clean context "
                               "after research."))], {}),
}


def build(out):
    out = Path(out)
    base_text = (BASE / "SKILL.md").read_text()
    for case, (_, review_re, edits, extra) in CASES.items():
        dest = out / case / "research"
        if dest.parent.exists():
            shutil.rmtree(dest.parent)
        shutil.copytree(BASE, dest)
        text = base_text
        for old, new in edits:
            if old not in text:
                sys.exit(f"seeds.py: {case}: anchor not found in the base fixture: {old[:60]!r}")
            text = text.replace(old, new, 1)
        (dest / "SKILL.md").write_text(text)
        for rel, body in extra.items():
            (dest / rel).parent.mkdir(parents=True, exist_ok=True)
            (dest / rel).write_text(body)
        (out / case / "expect").write_text(review_re + "\n")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: seeds.py <out dir>")
    build(sys.argv[1])
    for case, (lint_re, *_rest) in CASES.items():
        print(f"{case}\t{lint_re}")
