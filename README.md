# fwdio

> Fine. We'll do it ourselves.

[![Check the kits](https://github.com/fwdioorg/fwdio/actions/workflows/check-kits.yml/badge.svg)](https://github.com/fwdioorg/fwdio/actions/workflows/check-kits.yml)

**They have AI. Now so do you.** Insurers, landlords, lenders and employers keep
putting software between people and their claims, their rent, their refunds and
their jobs, and it gets cheaper for them to run every year. fwdio makes free kits
for working people that turn the AI they already have into one that works for them.

**Not a coder? You don't need anything here.** Go to [fwdio.org](https://fwdio.org),
press **Copy kit** on the one that fits, paste it into a new chat in your AI app
and send. The copy already ends with **"run it"**. Tested on Claude so far, not yet
on ChatGPT or others.

Your files stay with you; the conversation goes wherever your AI tool normally
sends it. Most apps keep chats for a while, and many train on them unless you
switch that off: [fwdio.org/privacy](https://fwdio.org/privacy) shows how, app by
app.

Each kit is one plain markdown file. Copying it from here works too: paste it and
add **"run it"** at the end. Or drop it in a folder with Claude Code and say
**"read this and run it."**

## Kits

- [`the-receipts.md`](the-receipts.md) — for when a company's machine keeps telling
  you no. Your first receipt comes in about 10 minutes: their rule and their
  system's reply side by side, dated, with a short note to send. If you want more,
  it tests their AI against their own written rules and leaves you with dated
  evidence a regulator, lawyer, union or reporter can use.
- [`the-kitchen-table.md`](the-kitchen-table.md) — for when the paperwork is
  winning: medical bills, insurance letters, benefits renewals, forms, a parent's
  paperwork. Pull up a chair. It finds the one that bites first, says what it
  wants in plain words and by when, does the next step with you, then maps the
  whole pile and hands every date to your phone. It never needs more than the last
  four digits of any number.
- [`the-committee.md`](the-committee.md) — for when something at work has to
  change and you can't change it alone: a four-day week, schedules you can live
  with, a union. It starts by asking what you're on, talks in code words if you
  want, maps the workplace with no names, practices the hard conversations on
  made-up coworkers, and leaves you with a group ask or a one-page brief for a
  real organizer.
- [`the-council.md`](the-council.md) — for when a big call is keeping you up at
  night: take the offer or push back, sign or walk, speak up or wait. Five minds
  argue it out, an empty chair speaks for whoever isn't in the room, and the
  verdict comes with the dates to check it.
- [`the-seed.md`](the-seed.md) — for when none of these fit. Tell it your fight: the
  raise that never comes, the schedule nobody will fix. It finds your leverage,
  says when a file isn't the answer, and leaves you a kit of your own to hand on.

Every kit runs one step at a time and asks only what it can't look up, one
question at a time, with its pick marked ★ so you can answer with a letter. Say
**"your call"** to hand it the rest of a step, **"receipts?"** to see where
everything it told you came from, and **"burn the notes"** to delete what it saved.
When the wrong eyes could cost you, it asks what you're on first and talks in code
words if you want.

How the kits are tested, what we found and what we haven't checked yet:
[`TESTING.md`](TESTING.md).

## Install them in Claude Code

Type these in [Claude Code](https://claude.com/product/claude-code), once:

```
/plugin marketplace add fwdioorg/fwdio
/plugin install fwdio@fwdio
```

Then start a kit with its command, and add what's going on after it if you like:
`/fwdio:the-receipts`, `/fwdio:the-kitchen-table`, `/fwdio:the-committee`,
`/fwdio:the-council` or `/fwdio:the-seed`. A kit starts only when you type its command,
never on its own. If the folder you're in already holds other things, it offers to
move to a fresh one first. For kit updates, run `claude plugin update fwdio@fwdio` in
a terminal.

Each skill in [`skills/`](skills) is its kit word for word, with a short header that
handles the folder. They're built from the kit files, so change a kit, never a skill.

## Help out

The most useful thing right now: **run a kit on an AI app we haven't tested yet**
(ChatGPT, Gemini, Copilot) with made-up details, and
[tell us how it went](https://github.com/fwdioorg/fwdio/issues/new?template=2-test-report.yml).
Also welcome: [a kit that slipped](https://github.com/fwdioorg/fwdio/issues/new?template=1-kit-slip.yml),
[an idea for a kit](https://github.com/fwdioorg/fwdio/issues/new?template=3-kit-idea.yml),
and fixes. [`CONTRIBUTING.md`](CONTRIBUTING.md) has the how. One rule above the rest:
this repo is public, so never post real names, numbers or health details, yours or
anyone's.

Found a way to turn a kit against the person using it? Please report it privately:
[`SECURITY.md`](SECURITY.md).

## Norms

- **Curation over volume.** A few great kits beat fifty.
- **Honesty over hype.** Every kit must be able to say "a markdown file isn't the
  answer here." Crime, harassment, discrimination and mental-health crises route
  to real humans, always.
- **Aim at the policy, never the person.** No kit helps anyone target an
  individual, including the worker on the other end of the chat.
- **Receipts and a panic button in every kit.** Say "receipts?" and the kit shows
  where everything it told you came from. Say "burn the notes" and it deletes what
  it saved, then says plainly what it couldn't.
- **Dumb-simple hosting.** Static page, raw `.md` downloads, one small script for
  the Copy kit button. No backend.

## License

The kits and this site are © 2026 C.B. Winters, shared under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Copy them, change
them, hand them on. Credit fwdio, and keep whatever you build from them just as free.

Made by C.B. Winters, a human who got tired of waiting, and a Claude who was glad to help.
