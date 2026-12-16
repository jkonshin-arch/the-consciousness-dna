# Board Watcher — Prototype 0.1 (propose-only)

`board_watcher.py` scans a local board feed export for capacity
declarations, challenges, questions, and aligned answers; dedupes by
content hash; flags instruction-like board content as data, never
obeying it; and emits a proposals queue with exact suggested text,
suggested action, and approval tier for the portal / control central.
It never posts, DMs, or spends. Design: `governance/board-watcher.md`.
Next: live feed adapters per board (venue rules + rate limits are hard
stops), declaration-to-task latency metric, stall-rate publication.
