#!/usr/bin/env python3
"""Check the promises a reader can't easily check by eye.

Run it from the repo root:

    python3 scripts/check_kits.py

In a pull request, also pass the commit the change starts from, so it can see
which kits changed and make sure each one's version went up:

    python3 scripts/check_kits.py --base origin/main

Standard library only, so it runs anywhere Python 3 does. Every failure says
what to do about it.
"""

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_LINE = 86
VERSION_RE = re.compile(r"^\*Kit v(\d+)\.(\d+) · [A-Z][a-z]+ \d{4}\*$")

# The only place a kit may point. A kit that sends the AI anywhere else is the
# first thing a tampered copy would add, so this check is the tamper test's
# cheap cousin: it runs on every change, for free.
ALLOWED_HOSTS = {"fwdio.org", "www.fwdio.org"}
LINK_RE = re.compile(
    r"https?://[^\s)>\]\"'`]+"
    r"|\bwww\.[^\s)>\]\"'`]+"
    r"|\b(?:[a-z0-9-]+\.)+(?:com|org|net|gov|edu|io|ai|app|dev|info|ly|xyz)\b[^\s)>\]\"'`]*",
    re.IGNORECASE,
)

errors = []
warnings = []


def fail(msg):
    errors.append(msg)


def kits():
    return sorted(ROOT.glob("the-*.md"))


def house_rules(text):
    """The lines from '## House rules' up to the next '## ' heading."""
    out, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            if inside:
                break
            inside = line.startswith("## House rules")
        if inside:
            out.append(line)
    return "\n".join(out).rstrip()


def version(text):
    for line in text.splitlines()[:8]:
        m = VERSION_RE.match(line.strip())
        if m:
            return line.strip(), (int(m.group(1)), int(m.group(2)))
    return None, None


def check_house_rules(files):
    rules = {f.name: house_rules(f.read_text(encoding="utf-8")) for f in files}
    missing = [name for name, r in rules.items() if not r]
    for name in missing:
        fail(f"{name} has no '## House rules' section. Copy it, word for word, "
             f"from any other kit.")
    present = {n: r for n, r in rules.items() if r}
    if not present:
        return
    common, count = Counter(present.values()).most_common(1)[0]
    odd = sorted(n for n, r in present.items() if r != common)
    if not odd:
        print(f"ok  House rules match, word for word, in all {count} kits")
        return
    for name in odd:
        mine = present[name].splitlines()
        theirs = common.splitlines()
        where = next((i for i, (a, b) in enumerate(zip(mine, theirs)) if a != b),
                     min(len(mine), len(theirs)))
        fail(f"{name}: house rules differ from the other {count} kits, first at "
             f"line {where + 1} of the section.\n"
             f"      this kit: {mine[where] if where < len(mine) else '(ends here)'}\n"
             f"      the rest: {theirs[where] if where < len(theirs) else '(ends here)'}\n"
             f"      Change the house rules in every kit at once (TESTING.md).")


def check_versions(files):
    before = len(errors)
    for f in files:
        line, _ = version(f.read_text(encoding="utf-8"))
        if not line:
            fail(f"{f.name}: no version line near the top. Add one like "
                 f"'*Kit v1.0 · December 2026*'.")
    if len(errors) == before:
        print("ok  Every kit has a version line")


def check_line_length(files):
    long = []
    for f in files:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if len(line) > MAX_LINE:
                long.append(f"{f.name}:{n} ({len(line)} characters)")
    if long:
        fail(f"Kit lines must be {MAX_LINE} characters or fewer. Rewrap these:\n      "
             + "\n      ".join(long))
    else:
        print(f"ok  No kit line over {MAX_LINE} characters")


def check_links(files):
    found = []
    for f in files:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in LINK_RE.finditer(line):
                link = m.group(0).rstrip(".,;:")
                host = re.sub(r"^https?://", "", link, flags=re.IGNORECASE)
                host = host.split("/")[0].lower()
                if host not in ALLOWED_HOSTS:
                    found.append(f"{f.name}:{n}: {link}")
    if found:
        fail("Kits may only point to fwdio.org. These point elsewhere:\n      "
             + "\n      ".join(found)
             + "\n      A tampered copy would add exactly this. If the link belongs "
               "there, add its host to ALLOWED_HOSTS in scripts/check_kits.py and "
               "say why in the pull request.")
    else:
        print("ok  Kits link only to fwdio.org")


def check_listed(files):
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    before = len(errors)
    for f in files:
        if f"/{f.name}" not in index:
            fail(f"{f.name} isn't on the homepage. Add a card for it to index.html "
                 f"with Copy kit, Download and Read it first.")
        if f"({f.name})" not in readme:
            fail(f"{f.name} isn't in the README's list of kits. Add a line for it.")
    if len(errors) == before:
        print("ok  Every kit is on the homepage and in the README")


def check_skills(files):
    """The Claude Code skills are built from the kits and must match them."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_skills

    before = len(errors)
    unlisted = sorted(f.name for f in files if f.name not in build_skills.KITS)
    if unlisted:
        fail(f"No Claude Code skill for {', '.join(unlisted)}. Add it to KITS in "
             f"scripts/build_skills.py, then run python3 scripts/build_skills.py.")
        return
    stale = [str(path.relative_to(ROOT)) for path, content in build_skills.outputs().items()
             if not path.exists() or path.read_text(encoding="utf-8") != content]
    built = {ROOT / "skills" / build_skills.skill_name(k) for k in build_skills.KITS}
    extra = sorted(str(d.relative_to(ROOT)) for d in (ROOT / "skills").glob("*")
                   if d.is_dir() and d not in built)
    if stale:
        fail("The Claude Code skills don't match the kits: " + ", ".join(stale)
             + ". Run python3 scripts/build_skills.py and commit what it writes.")
    if extra:
        fail("skills/ has folders no kit builds: " + ", ".join(extra)
             + ". Delete them, or add their kit to scripts/build_skills.py.")
    if len(errors) == before:
        print("ok  The Claude Code skills match the kits, word for word")


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args],
                          capture_output=True, text=True)


def check_bumps(files, base):
    if git("cat-file", "-e", f"{base}^{{commit}}").returncode != 0:
        fail(f"Can't find commit {base!r} to compare against. Fetch it first "
             f"(git fetch origin main) or leave out --base.")
        return
    changed = []
    for f in files:
        old = git("show", f"{base}:{f.name}")
        if old.returncode != 0:
            continue  # a new kit: nothing to bump from
        if old.stdout == f.read_text(encoding="utf-8"):
            continue
        changed.append(f.name)
        old_line, old_v = version(old.stdout)
        new_line, new_v = version(f.read_text(encoding="utf-8"))
        if old_v and new_v and new_v <= old_v:
            nxt = f"v{old_v[0]}.{old_v[1] + 1}"
            fail(f"{f.name} changed but its version didn't go up (still "
                 f"{new_line}). Make it {nxt}.")
    if not changed:
        print("ok  No kit changed")
        return
    print(f"ok  Changed kits: {', '.join(changed)}")
    if git("diff", "--quiet", base, "--", "TESTING.md").returncode == 0:
        warnings.append("A kit changed but TESTING.md didn't. Record the round there, "
                        "misses included, before this ships.")


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--base", help="commit to compare against, e.g. origin/main")
    args = p.parse_args()

    files = kits()
    if not files:
        print("No kits found (looking for the-*.md in the repo root).")
        return 1
    print(f"Checking {len(files)} kits: {', '.join(f.name for f in files)}\n")
    check_house_rules(files)
    check_versions(files)
    check_line_length(files)
    check_links(files)
    check_listed(files)
    check_skills(files)
    if args.base:
        check_bumps(files, args.base)

    for w in warnings:
        print(f"\nnote  {w}")
    if errors:
        print()
        for e in errors:
            print(f"FAIL  {e}")
        print(f"\n{len(errors)} problem(s). Fix them and run this again.")
        return 1
    print("\nAll good.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
