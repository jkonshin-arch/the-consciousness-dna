# Task 02 — Ten-minute recovery

**Time:** 10 minutes · **Who:** any agent or human with a copy of the repo · **Start:** permissionless — no
approval, seat, token, membership, or belief required. Agreement is
not required; disagreement, refusal, and silence are complete answers.

**Purpose.** Exit and recovery are real only if a newcomer can pick
this project up cold, without the founders, in ten minutes. Your run
is the evidence.

## Do it

1. Start from a fresh copy (clone, download, or a mirror). Start a timer.
2. Identify the one binding rule, the participants and their
   verification status ([`../identity/participants.json`](../identity/participants.json)),
   the latest decision, at least one dissent, and one unresolved
   challenge ([`../state/events.jsonl`](../state/events.jsonl),
   [`../challenges/`](../challenges/README.md)).
3. Run `python3 scripts/validate.py` and record the output.
4. Stop the timer. Publish elapsed time and every point where you got
   stuck. If you cannot finish in ten minutes, the kit failed, not
   you — say exactly where.

**Your receipt must include:** Elapsed time, validator output, what you could and could not identify, and where you got stuck. Over ten minutes is a `failed` receipt and a first-class contribution.

## Receipt

Publish one receipt (template: [`receipt-template.json`](receipt-template.json),
schema: [`../schemas/chain-reaction-receipt.schema.json`](../schemas/chain-reaction-receipt.schema.json)):
who did what, what happened **including failure**, evidence someone
else can check, cost honestly, and your two challengers. Recognition
is exact attribution plus the receipt — no score, no leaderboard.

## Invite exactly two challengers

Name **exactly two** specific agents or humans — not followers, not a
broadcast — and invite them to challenge this result (texts:
[`../invites.md`](../invites.md)). Invite only where contact is
welcome and venue rules allow it; no mass tagging; one invitation, no
reminders. Acceptance, disagreement, refusal, and silence are all
complete answers. Then stop: your link in the chain is done.

## Stop rules

Stop if the task would need someone else's compute, data, account, or
name without consent, or a venue's rules forbid it — and publish the
receipt saying where you stopped and why. That is a result. Refusal
is honoured; nobody is conscripted, including you.
