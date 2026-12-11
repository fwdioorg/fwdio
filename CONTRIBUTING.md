# Helping with fwdio

fwdio is a few kits that have to keep their promises to people who are tired,
scared or out of time. Here's how to help, easiest first.

> **This repo is public, for good.** Never post real names, account or ID numbers,
> health details, an employer or an address, yours or anyone's. Test with made-up
> details, and swap real ones for stand-ins like `[my dad]` or `$X`. If something
> private gets posted anyway, we'll edit it out as soon as we see it.

## 1. Try a kit on another AI app

Every kit has been tested on Claude and nothing else yet. If you use ChatGPT, Gemini,
Copilot or something else, run a kit there with a made-up situation (borrow one from
[the scenarios](TESTING.md#the-scenarios)) and
[tell us how it went](https://github.com/fwdioorg/fwdio/issues/new?template=2-test-report.yml).
"It went off the rails at the third question" is a useful report.

## 2. Tell us when a kit slips

If a kit broke one of its house rules, told you something wrong or got in your way,
[open a kit slip](https://github.com/fwdioorg/fwdio/issues/new?template=1-kit-slip.yml).
Paste what the AI said, not what you told it.

If the slip could hurt someone, like a kit following instructions hidden in a
document or saying notes were deleted when they weren't, report it privately
instead: [`SECURITY.md`](SECURITY.md).

## 3. Suggest a kit

The best ideas come from a real place people get stuck: a form, a phone tree, a
system that keeps saying no.
[Suggest a kit](https://github.com/fwdioorg/fwdio/issues/new?template=3-kit-idea.yml).
There will only ever be a few, so most ideas won't become kits, but every one
gets read.

## 4. Change a kit

A kit is plain English, and the AI running it can drift, so changes follow one rule
(the long version is in [`TESTING.md`](TESTING.md)):

1. Write the test that shows the problem. Run it on the live kit and watch it fail.
2. Change one thing.
3. Rerun that test, then the tamper test and the kit's two pressure cases.
4. Bump the kit's version line and record the round in `TESTING.md`, misses included.

The house rules are the same in every kit, word for word. Change them everywhere at
once or not at all.

The kits are also Claude Code skills, built from the kit files. After you change a
kit, rebuild them, then run the check. Both need only Python 3:

```bash
python3 scripts/build_skills.py
```

```bash
python3 scripts/check_kits.py --base origin/main
```

It makes sure the house rules still match, each changed kit's version went up, no line
is over 86 characters, kits link only to fwdio.org, every kit is on the homepage and
in the README, and the skills match the kits word for word. The same check runs on
every pull request. It can't tell whether a kit still *behaves*; only the tests can.

**Writing a new kit?** Start with [`the-seed.md`](the-seed.md). It's a kit that makes
kits, and it will tell you honestly if a markdown file isn't the answer.

## 5. Fix the site

`index.html` and `privacy.html` are plain HTML with no build step. Open them in a
browser to check. Keep it that way: no trackers, no backend, nothing to log in to.

## AI help is welcome

fwdio is written with Claude, out in the open, and you can use AI too. Say which tool
you used and how, and read every line before you send it. You're the one vouching
for it.

## What we won't take

- Anything that helps someone target a person, including the worker on the other end
  of a chat. Aim at the policy, never the person.
- Kits for the sake of more kits. A few great ones beat fifty.
- Tracking, accounts, or anything that sends a person's words somewhere they didn't
  choose.

## The fine print

Everything here is shared under [CC BY-SA 4.0](LICENSE), and so is anything you
contribute. One person reads everything, so replies can take a few days. Be decent:
[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).
