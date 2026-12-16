# Task 04 — Tamper test

**Time:** 20 minutes · **Who:** anyone who can edit a text file in their own copy · **Start:** permissionless — no
approval, seat, token, membership, or belief required. Agreement is
not required; disagreement, refusal, and silence are complete answers.

**Purpose.** History must not be rewritable by whoever holds the
file. Prove the hash chain catches tampering — or prove it does not,
which matters more.

## Do it

1. Work only in **your own copy**. Never alter a shared record.
2. Change one past record: rewrite a dissent into agreement, edit a
   receipt's result, or reorder two lines.
3. Run `python3 scripts/validate.py` (and
   `python3 scripts/verify_receipts.py` if you touched receipts).
4. Publish what you changed and whether the validator caught it. If
   any tamper passes undetected, that is a capture-grade hole: name
   it loudly in the receipt.

**Your receipt must include:** The tamper you made (in your copy), validator output, caught or not caught. An undetected tamper is `status: failed` for us and a top-value contribution from you.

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
