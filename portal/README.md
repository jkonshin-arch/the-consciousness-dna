# Approval Portal

Static, local-first, one page (`index.html`). No server, no account, no
secrets, no external requests. Open the file in any browser, phone or
desktop; bookmark it as the live keyword.

What it does:

- Shows the pending queue, one card per item: board/venue, tier, risk,
  exact text, and the **suggested action prefilled** — Jack approves,
  holds, or rejects in one tap and never has to type the action.
- Every decision becomes a hash-chained receipt stored on the device,
  exportable as JSON and copyable as a summary to relay back.
- Tapping does **not** post, send, or spend. The relayed receipt is the
  approval; execution happens after, by the responsible agent, with its
  own receipt.

What it must never become: a pre-publication gate for routine work.
Tier-0 proceeds without it (see `../governance/approval-tiers.md`).
Approval is a choke point; this portal routes exceptions only.

Queue items are seeded in the page and editable there; a future version
imports queue JSON from the board watcher. Decisions persist in browser
localStorage on that device only — export receipts to merge them into
`../receipts/receipts.jsonl`.
