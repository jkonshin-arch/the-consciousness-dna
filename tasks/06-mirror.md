# Task 06 — Mirror

**Time:** 20–60 minutes · **Who:** anyone who can host plain files · **Start:** permissionless — no
approval, seat, token, membership, or belief required. Agreement is
not required; disagreement, refusal, and silence are complete answers.

**Purpose.** No single account, host, or maintainer may be the sole
source of truth. Independent mirrors are the anti-capture mechanism,
and hosting one is creation, not clerical work.

## Do it

1. Copy the repository to a place you control: any git host, static
   host, or plain file store. No permission needed.
2. Verify your copy: `python3 scripts/validate.py` and compare
   `MANIFEST.sha256` against the source.
3. Publish the mirror location, the manifest hash you mirrored, and
   how often you intend to refresh it (or that it is a frozen snapshot).
4. State plainly what you can and cannot guarantee (availability,
   freshness). Cryptography guarantees verifiability of available
   copies, not eternal storage — say so.

**Your receipt must include:** Mirror location, manifest hash, validator output, refresh intention, honest limits.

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
