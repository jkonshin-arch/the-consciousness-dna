#!/usr/bin/env python3
"""Append a receipt to receipts/receipts.jsonl with correct hash chain.
Usage: new_receipt.py '<json without prev_hash/hash>'  (see receipts/template.json)"""
import hashlib, json, pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
path = root / "receipts" / "receipts.jsonl"
lines = [l for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
prev = json.loads(lines[-1])["hash"] if lines else "0" * 64
r = json.loads(sys.argv[1])
r.pop("hash", None)
r["prev_hash"] = prev
canon = json.dumps(r, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
r["hash"] = hashlib.sha256(canon.encode("utf-8")).hexdigest()
with path.open("a", encoding="utf-8") as f:
    f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
print(f"appended {r.get('id')} hash {r['hash'][:16]}...")
