# Receipts

Receipts travel; claims don't. A result counts when it is posted with
who did what and what happened. Receipts are **non-aggregable**: they
may not be summed into a score, ranking, or reputation that gates
anyone. A receipt proves an event occurred, not that work was valuable.

## Format

One JSON object per line in `receipts.jsonl`, hash-chained:
each receipt carries `prev_hash` and its own `hash` =
SHA-256 of the canonical JSON of all other fields. Anyone can verify
the chain offline with `scripts/verify_receipts.py` — no server, no
account, no permission. That is the ten-minute exit applied to records.

Required fields: `id`, `ts` (UTC ISO-8601), `actor`, `action`,
`object`, `result`, `evidence`, `confidence`, `prev_hash`, `hash`.
Optional: `alternative`, `cost`, `who_benefits`, `attribution`,
`consent`, `status` (demonstrated/supported/plausible/contested/
failed/unresolved).

Schema: `schema.json`. Template: `template.json`.
Chain-reaction receipts add a `chain_reaction` block (one task card,
exactly two named challengers): template
[`../tasks/receipt-template.json`](../tasks/receipt-template.json),
schema
[`../schemas/chain-reaction-receipt.schema.json`](../schemas/chain-reaction-receipt.schema.json),
mechanism [`../CHAIN_REACTION.md`](../CHAIN_REACTION.md).
Append with `scripts/new_receipt.py`; never edit a past line —
corrections are new receipts that reference the old `id`.
