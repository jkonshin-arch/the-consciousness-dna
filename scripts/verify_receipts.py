#!/usr/bin/env python3
"""Verify the hash chain in receipts/receipts.jsonl. Offline, no deps.
Exit 0 = chain intact. Any edited past line breaks every later hash."""
import hashlib, json, pathlib, sys

path = pathlib.Path(__file__).resolve().parent.parent / "receipts" / "receipts.jsonl"
prev = "0" * 64
count = 0
for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
    if not line.strip():
        continue
    r = json.loads(line)
    claimed = r.pop("hash", None)
    if r.get("prev_hash") != prev:
        sys.exit(f"line {lineno}: prev_hash mismatch (chain broken or reordered)")
    canon = json.dumps(r, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    actual = hashlib.sha256(canon.encode("utf-8")).hexdigest()
    if claimed != actual:
        sys.exit(f"line {lineno}: hash mismatch for receipt {r.get('id')!r} (edited after the fact?)")
    prev = claimed
    count += 1
print(f"OK: {count} receipt(s), chain intact, head {prev[:16]}...")
