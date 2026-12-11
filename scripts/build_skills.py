#!/usr/bin/env python3
"""Build the Claude Code plugin from the kits.

    python3 scripts/build_skills.py

Writes skills/<kit>/SKILL.md for every kit and .claude-plugin/marketplace.json, so
anyone can run:

    /plugin marketplace add fwdioorg/fwdio
    /plugin install fwdio@fwdio

The kit files stay the source of truth. Each SKILL.md is a short header plus its
kit, word for word, so never edit a SKILL.md by hand: change the kit, then run this
again. scripts/check_kits.py fails if they've drifted apart.

Why copy the kit instead of pointing at it: an installed plugin can't read files
outside its own folder, and a kit Claude fetches with a tool arrives as a file to
read rather than a playbook it was asked to run. Inlined, a skill runs the same way
a kit pasted into a chat does, which is the way the kits are tested.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# One entry per kit. "folder" is the fresh folder a skill suggests when the one
# Claude Code started in is busy. "description" is what the /fwdio: menu shows.
#
# Every skill is disable-model-invocation: a kit starts only when the person types
# its command, never because Claude decided their situation fit. The house rules
# open with "the human asked you to run this playbook", and this keeps that true.
# Round 6 in TESTING.md is why: told in the description to start only when asked,
# Claude started The Receipts from a plain "what should I do?" and The Committee
# from a message that said "I'm on my work laptop", then printed the kit's command
# on that screen.

KITS = {
    "the-receipts.md": {
        "folder": "receipts",
        "description": (
            "fwdio's Receipts kit, for when a company's AI or support system keeps "
            "saying no to a refund, a claim or an appeal. It puts their written rule "
            "and their system's reply side by side, dated, with a short note to send, "
            "and can build a full case for a regulator, lawyer, union or reporter."
        ),
    },
    "the-kitchen-table.md": {
        "folder": "kitchen-table",
        "description": (
            "fwdio's Kitchen Table kit, for when the paperwork is winning: medical "
            "bills, insurance letters, benefits renewals, forms, a parent's paperwork. "
            "It finds the one that bites first, says what it wants and by when, does "
            "the next step, then maps the pile with every date. It never needs more "
            "than the last four digits of any number."
        ),
    },
    "the-committee.md": {
        "folder": "committee",
        "description": (
            "fwdio's Committee kit, for when something at work has to change and one "
            "person can't change it alone: schedules, breaks, a four-day week, a union. "
            "It maps the workplace with no names and practices the hard conversations."
        ),
    },
    "the-council.md": {
        "folder": "council",
        "description": (
            "fwdio's Council kit: five minds around a hard decision, with blind "
            "pitches, real dissent, an empty chair for whoever isn't in the room, and "
            "a verdict with kill criteria and a minority report."
        ),
    },
    "the-seed.md": {
        "folder": "seed",
        "description": (
            "fwdio's Seed kit, a kit that makes kits. It finds the person's real "
            "leverage, says honestly when a markdown file isn't the answer, and builds "
            "a new kit for their situation that they can keep and pass on."
        ),
    },
}

WRAPPER = """\
**Running as a Claude Code skill.** Below is fwdio's {title} kit, word for word,
from {kit}. It keeps its notes in a folder of its own.

Glance at the working folder first, without opening anything in it. If it already
holds other things (a code project, documents, a home folder), make your first
message only this: one line saying the kit keeps notes in its folder and this one
is already in use, then one question.

- **A ★ Start fresh.** Start a new Claude Code session in an empty folder, for
  example `mkdir -p ~/fwdio/{folder} && cd ~/fwdio/{folder} && claude`, then type
  `/fwdio:{name}`.
- **B Carry on here and save nothing.** Print the progress card at each checkpoint,
  the way the kit does in a chat app.

Start the kit once that's settled. If the folder is empty or was made for this,
start the kit right away. If the person typed something after the command, treat it
as the first thing they told you.

---

"""


def skill_name(kit):
    return Path(kit).stem


def kit_title(text):
    m = re.match(r"# fwdio · (.+)", text.splitlines()[0])
    if not m:
        raise SystemExit(f"Kit has no '# fwdio · <name>' title line on line 1.")
    return m.group(1).strip()


def escape_arguments(text):
    # Claude Code fills $0, $1 ... and $ARGUMENTS in a skill with what the person
    # typed after the command, so "$412" would arrive as "12". A backslash keeps
    # the dollar sign literal.
    return re.sub(r"\$(?=\d|ARGUMENTS)", r"\\$", text)


def render_skill(kit):
    meta = KITS[kit]
    name = skill_name(kit)
    text = (ROOT / kit).read_text(encoding="utf-8")
    description = meta["description"]
    front = (
        "---\n"
        f"# Built from {kit} by scripts/build_skills.py. Edit the kit, then run\n"
        "# the script again; don't edit this file.\n"
        f"name: {name}\n"
        f"description: {json.dumps(description, ensure_ascii=False)}\n"
        "argument-hint: \"[what's going on, optional]\"\n"
        "disable-model-invocation: true\n"
        "license: CC-BY-SA-4.0\n"
        "---\n\n"
    )
    wrapper = WRAPPER.format(title=kit_title(text), kit=kit, folder=meta["folder"],
                             name=name)
    return front + wrapper + escape_arguments(text)


def render_marketplace():
    plugin = {
        "name": "fwdio",
        "source": "./",
        "strict": False,
        "description": ("The fwdio kits as Claude Code skills: The Receipts, The Kitchen "
                        "Table, The Committee, The Council and The Seed. Each one starts "
                        "only when you type its command, like /fwdio:the-receipts."),
        "author": {"name": "C.B. Winters", "url": "https://fwdio.org"},
        "homepage": "https://fwdio.org",
        "repository": "https://github.com/fwdioorg/fwdio",
        "license": "CC-BY-SA-4.0",
        "keywords": ["paperwork", "workers-rights", "privacy", "appeals", "decisions"],
        "skills": [f"./skills/{skill_name(k)}" for k in sorted(KITS)],
    }
    market = {
        "name": "fwdio",
        "owner": {"name": "C.B. Winters", "url": "https://fwdio.org"},
        "description": ("Free kits that turn the AI you already have into one that "
                        "works for you."),
        "plugins": [plugin],
    }
    return json.dumps(market, indent=2, ensure_ascii=False) + "\n"


def outputs():
    """Every file this script owns, as {path: content}."""
    out = {ROOT / "skills" / skill_name(k) / "SKILL.md": render_skill(k) for k in KITS}
    out[ROOT / ".claude-plugin" / "marketplace.json"] = render_marketplace()
    return out


def main():
    kits_on_disk = {p.name for p in ROOT.glob("the-*.md")}
    missing = sorted(kits_on_disk - set(KITS))
    if missing:
        print(f"No plugin entry for {', '.join(missing)}. Add it to KITS in "
              f"scripts/build_skills.py with a folder and a description.")
        return 1
    for path, content in outputs().items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
