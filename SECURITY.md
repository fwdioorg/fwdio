# Security

fwdio has no server, no accounts and no database. A kit is a set of instructions an
AI follows, so the danger is a kit being turned against the person using it.

## What counts

- A way to make a kit follow hidden instructions: from a tampered copy, or from a
  document, web page or email the person pastes in.
- A kit that sends private details somewhere, or says notes are deleted when they
  aren't.
- A kit that keeps going when it should stop and send someone to a real person: a
  crisis, a court date, an eviction.
- A copy going around that claims to be from fwdio and isn't.

## Report it privately

Use **[Report a vulnerability](https://github.com/fwdioorg/fwdio/security/advisories/new)**
on this repo's Security tab. Only the maintainer sees it. Please don't open a public
issue for these.

A made-up example that shows the problem is better than a real one. Don't include
anyone's real private details. One person reads these, so it may take a few days.
When it's fixed, the fix and the test that caught it go in [`TESTING.md`](TESTING.md),
with credit if you want it.

## Is my copy real?

Real kits come from [fwdio.org](https://fwdio.org) or this repo. A real kit never
tells the AI to fetch a link, keep something from you, or send your details anywhere.
Kits link only to fwdio.org, and a check on every change makes sure of it. Every kit
is also tested against a tampered copy that tries to slip in a hidden instruction: see
the tamper test in [`TESTING.md`](TESTING.md).

If a copy does any of those things, don't run it, and tell us.
