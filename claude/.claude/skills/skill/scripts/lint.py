#!/usr/bin/env python3
"""Lint Claude Code skills. Run through lint.sh; see its header for usage.

Prints one finding per line as `path:line: error|warn: message`, then a
summary. Exits 1 if any error was found, 0 otherwise. Warnings are for a
person to judge; errors block the git pre-commit hook.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

DESC_API_LIMIT = 1024    # hard limit on claude.ai and the Skills API
DESC_LISTING_CAP = 1536  # Claude Code truncates description + when_to_use here
BODY_LINE_LIMIT = 500
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
EMPLOYER_FILE = Path(os.environ.get(
    "SKILL_LINT_EMPLOYER_FILE",
    Path.home() / ".config/skill-lint/employer-patterns"))

findings = []  # (path, line, level, message)


def report(path, line, level, msg):
    findings.append((str(path), line, level, msg))


# ---------- frontmatter ----------

def split_frontmatter(text):
    """Return (frontmatter_text, body_text, body_start_line) or None."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1:]), i + 2
    return None


def parse_yaml(fm):
    """Parse frontmatter with a real YAML parser when one is available."""
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(fm)
        return data, None
    except ImportError:
        pass
    except Exception as e:  # noqa: BLE001
        return None, str(e).splitlines()[0]
    if shutil.which("ruby"):
        r = subprocess.run(
            ["ruby", "-ryaml", "-rjson", "-e",
             "puts JSON.generate(YAML.safe_load(STDIN.read) || {})"],
            input=fm, capture_output=True, text=True)
        if r.returncode != 0:
            err = (r.stderr.strip().splitlines() or ["YAML error"])[-1]
            return None, re.sub(r"^.*?: ", "", err, count=1)
        return json.loads(r.stdout), None
    return simple_yaml(fm)


def simple_yaml(fm):
    """Fallback for flat `key: value` frontmatter when no YAML parser exists."""
    data = {}
    key = None
    for n, raw in enumerate(fm.split("\n"), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw[0] in " \t":
            if key is None:
                return None, f"line {n}: indented line with no key"
            continue  # nested value; keep the key, skip its detail
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
        if not m:
            return None, f"line {n}: expected `key: value`"
        key, val = m.group(1), m.group(2).strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        elif val and val[0] in "\"'":
            return None, f"line {n}: unclosed quote"
        elif re.search(r":\s", val) and not val.startswith(("[", "{", "|", ">")):
            return None, f"line {n}: unquoted `: ` inside a value"
        data[key] = val
    return data, None


# ---------- installed skills, for the trigger-overlap check ----------

STOP = set("""
a an and any are as at be by can do does for from has have he her his how i if
in into is it its me my not of on or our so than that the their them then there
these they this to up us use used uses using was we were what when where which
while who why will with without you your yours also about after all before
each every other others own same such only just more most less very should
skill skills claude jet user users asks ask asked wants want wanted types type
typed says say like etc something someone some one two three new make makes
run runs running work works way thing things help helps need needs
""".split())


def stem(w):
    for suf in ("ing", "ies", "es", "ed", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)] + ("y" if suf == "ies" else "")
    return w


def trigger_words(desc):
    m = re.search(r"\buse (?:it |this )?when\b(.*)", desc, re.I | re.S)
    part = m.group(1) if m else desc
    part = re.split(r"\b(?:not for|use \S+ (?:for|instead))\b", part, flags=re.I)[0]
    words = re.findall(r"[a-z][a-z0-9-]+", part.lower())
    return {stem(w) for w in words if w not in STOP and len(w) > 2}


def read_skill_meta(skill_md, display_name=None):
    try:
        text = skill_md.read_text(errors="replace")
    except OSError:
        return None
    parts = split_frontmatter(text)
    if not parts:
        return None
    data, err = parse_yaml(parts[0])
    if err or not isinstance(data, dict):
        return None
    name = str(data.get("name") or skill_md.parent.name)
    desc = " ".join(str(data.get(k) or "") for k in ("description", "when_to_use"))
    dmi = str(data.get("disable-model-invocation", "")).lower() == "true"
    return {"name": display_name or name, "base": name, "desc": desc,
            "dmi": dmi, "path": str(skill_md)}


def installed_skills(extra_dirs):
    seen, out = set(), []

    def add(md, display=None):
        try:
            key = md.resolve()
        except OSError:
            return
        if key in seen or not md.is_file():
            return
        seen.add(key)
        meta = read_skill_meta(md, display)
        if meta:
            out.append(meta)

    home = Path.home() / ".claude"
    for d in extra_dirs:
        for md in sorted(Path(d).glob("*/SKILL.md")):
            add(md)
    for md in sorted((home / "skills").glob("*/SKILL.md")):
        add(md)
    for md in sorted((home / "skills/synced").glob("*/*/SKILL.md")):
        meta_name = read_skill_meta(md)
        if meta_name:
            add(md, "anthropic-skills:" + meta_name["base"])
    manifest = home / "plugins/installed_plugins.json"
    try:
        plugins = json.loads(manifest.read_text()).get("plugins", {})
    except (OSError, ValueError):
        plugins = {}
    for key, installs in plugins.items():
        pname = key.split("@")[0]
        for inst in installs or []:
            root = Path(inst.get("installPath", ""))
            for md in sorted(root.glob("skills/*/SKILL.md")):
                meta_name = read_skill_meta(md)
                if meta_name:
                    add(md, f"{pname}:{meta_name['base']}")
    return out


def overlap_check(path, line, name, desc, body, others):
    mine = trigger_words(desc)
    if not mine:
        return
    for o in others:
        if o["base"] == name and not o["name"].count(":"):
            continue  # this skill itself (or its installed symlink)
        if o["base"] == name and o["path"] == str(path):
            continue
        if o["dmi"]:
            continue  # user-invoked skills are not in the listing
        if o["name"] in desc or (":" in o["name"] and o["base"] in desc and
                                 re.search(r"instead of|use \S*" + re.escape(o["base"]), desc)):
            continue  # this description already routes against it
        if o["name"] in body:
            continue  # the body routes to it, so the pairing is deliberate
        theirs = trigger_words(o["desc"])
        if not theirs:
            continue
        shared = mine & theirs
        score = len(shared) / min(len(mine), len(theirs))
        name_hit = re.sub(r"^[a-z]+-", "", o["base"]) == name and o["base"] != name
        if (len(shared) >= 4 and score >= 0.34) or name_hit:
            why = f"shares {', '.join(sorted(shared)[:6])}" if shared else ""
            if name_hit:
                why = (why + "; " if why else "") + f"same name after its prefix"
            report(path, line, "warn",
                   f"trigger overlap with {o['name']} ({why}); "
                   "test both with trigger-test.sh, or route between them in the description")


# ---------- the per-skill checks ----------

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
TICK_PATH_RE = re.compile(
    r"`((?:\$\{CLAUDE_SKILL_DIR\}/)?(?:references|scripts|assets|evals|page|templates)/[^`\s]+)[`\s]")


def local_refs(text, ticks=True):
    """(line, target) for relative file references in markdown text.

    Backticked paths count only when ticks is set (SKILL.md); in reference
    files they are usually examples, so only markdown links count there."""
    out = []
    for n, line in enumerate(text.split("\n"), 1):
        for m in LINK_RE.finditer(line):
            t = m.group(1)
            if re.match(r"^(?:[a-z]+:|#|/|~)", t):
                continue
            out.append((n, t.split("#")[0]))
        for m in (TICK_PATH_RE.finditer(line) if ticks else ()):
            t = m.group(1).replace("${CLAUDE_SKILL_DIR}/", "")
            if any(c in t for c in "*<>{}$") or t.endswith("/"):
                continue
            out.append((n, t))
    return [(n, t) for n, t in out if t]


def lint_skill(skill_dir, others):
    skill_dir = Path(skill_dir)
    folder = skill_dir.resolve().name
    md = skill_dir / "SKILL.md"
    if not md.is_file():
        report(skill_dir, 0, "error", "no SKILL.md in this folder")
        return
    text = md.read_text(errors="replace")
    parts = split_frontmatter(text)
    if not parts:
        report(md, 1, "error", "frontmatter missing: the file must start with a `---` line and close it with another")
        return
    fm, body, body_line = parts
    data, err = parse_yaml(fm)
    if err or not isinstance(data, dict):
        report(md, 2, "error", f"frontmatter doesn't parse as YAML: {err or 'not a mapping'}")
        return

    # name
    name = str(data.get("name") or "")
    if not name:
        report(md, 2, "warn", f"no `name`; the folder name `{folder}` is used")
        name = folder
    elif name != folder:
        report(md, 2, "error", f"name `{name}` doesn't match the folder `{folder}`")
    if not NAME_RE.match(name) or len(name) > 64:
        report(md, 2, "error", "name must be lowercase letters, digits and single hyphens, 64 characters at most")
    if re.search(r"claude|anthropic", name):
        report(md, 2, "warn", "the Skills API rejects names containing \"claude\" or \"anthropic\"")

    # description
    desc = str(data.get("description") or "").strip()
    fm_lines = fm.split("\n")
    desc_line = next((i + 2 for i, l in enumerate(fm_lines) if l.startswith("description:")), 2)
    dmi = str(data.get("disable-model-invocation", "")).lower() == "true"
    if not desc:
        report(md, desc_line, "error", "no `description`; Claude can't tell when to use this skill")
    else:
        combined = len(desc) + len(str(data.get("when_to_use") or ""))
        if combined > DESC_LISTING_CAP:
            report(md, desc_line, "error",
                   f"description + when_to_use is {combined} characters; Claude Code cuts it at {DESC_LISTING_CAP}")
        elif len(desc) > DESC_API_LIMIT:
            report(md, desc_line, "warn",
                   f"description is {len(desc)} characters; over the {DESC_API_LIMIT} limit on claude.ai and the API")
        if not dmi and not re.search(r"\buse (?:it |this )?when\b", desc, re.I):
            report(md, desc_line, "warn", "model-invoked description has no \"Use when …\" triggers")

    # $ARGUMENTS
    body_lines = body.split("\n")
    has_hint = "argument-hint" in data
    named_args = data.get("arguments")
    placeholder = re.search(r"\$ARGUMENTS|\$\d\b|\$\{?ARGUMENTS", body)
    if isinstance(named_args, list) and named_args:
        placeholder = placeholder or any(f"${a}" in body for a in map(str, named_args))
    for i, line in enumerate(body_lines):
        n = body_line + i
        if re.match(r"^\s*\**Arguments:?\**:?\s*(``|`\s*`)?\s*(\(|$)", line) and "$" not in line:
            report(md, n, "error",
                   "Arguments line has no `$ARGUMENTS` placeholder; it was probably eaten by shell "
                   "expansion. Rewrite the line with the Write or Edit tool, not a heredoc")
            placeholder = True  # reported here; skip the general error below
    if has_hint and not placeholder:
        report(md, 2, "error", "`argument-hint` is set but the body never uses `$ARGUMENTS`")

    # body length
    n_body = len(body_lines)
    if n_body >= BODY_LINE_LIMIT:
        report(md, body_line, "error", f"body is {n_body} lines; keep it under {BODY_LINE_LIMIT} and move detail to references/")

    # referenced files exist; references one level deep
    linked_from_skill = set()
    for n, t in local_refs(body):
        target = (skill_dir / t)
        if not target.exists():
            report(md, body_line + n - 1, "error", f"references `{t}`, which doesn't exist")
        else:
            linked_from_skill.add(target.resolve())
    for ref in sorted(skill_dir.rglob("*.md")):
        if ref == md or "evals" in ref.relative_to(skill_dir).parts:
            continue
        rtext = ref.read_text(errors="replace")
        for n, t in local_refs(rtext, ticks=False):
            target = (ref.parent / t)
            if not target.exists():
                target = skill_dir / t
            if not target.exists():
                report(ref, n, "error", f"references `{t}`, which doesn't exist")
            elif (target.suffix == ".md" and target.resolve() not in linked_from_skill
                  and target.resolve() != md.resolve()):
                report(ref, n, "warn",
                       f"nested reference: `{t}` is reached only through {ref.name}; link it from SKILL.md "
                       "so Claude reads all of it")

    # employer strings, in every text file of the skill
    patterns = []
    if EMPLOYER_FILE.is_file():
        for raw in EMPLOYER_FILE.read_text().splitlines():
            raw = raw.strip()
            if raw and not raw.startswith("#"):
                try:
                    patterns.append(re.compile(raw, re.I))
                except re.error:
                    patterns.append(re.compile(re.escape(raw), re.I))
    for f in sorted(p for p in skill_dir.rglob("*") if p.is_file()):
        try:
            ftext = f.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        for n, line in enumerate(ftext.split("\n"), 1):
            for p in patterns:
                if p.search(line):
                    report(f, n, "error", "employer string: this repo is public, so take it out")

    # trigger overlap
    if desc and not dmi:
        overlap_check(md, desc_line, name, desc, body, others)


def main(argv):
    targets, no_overlap = [], False
    for a in argv:
        if a == "--no-overlap":
            no_overlap = True
        elif a in ("-h", "--help"):
            print(__doc__.strip())
            return 0
        else:
            p = Path(a)
            targets.append(p.parent if p.name == "SKILL.md" else p)
    if not targets:
        print("usage: lint.sh [--no-overlap] <skill dir or SKILL.md>...", file=sys.stderr)
        return 2
    others = [] if no_overlap else installed_skills({t.resolve().parent for t in targets})
    for t in targets:
        lint_skill(t, others)
    if not EMPLOYER_FILE.is_file():
        print(f"note: employer check skipped; put one pattern per line in {EMPLOYER_FILE}")
    errors = sum(1 for f in findings if f[2] == "error")
    warns = len(findings) - errors
    for path, line, level, msg in findings:
        print(f"{path}:{line}: {level}: {msg}")
    print(f"{len(targets)} skill(s) linted: {errors} error(s), {warns} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
