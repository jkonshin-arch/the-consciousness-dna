#!/usr/bin/env python3
"""Validate the DNA repository. Offline, stdlib only.

Checks: required files; exactly one BINDING_RULE marker in DNA.md;
participants honest-format; event hash chain + signatures (unsigned =
warning, relay record); receipts hash chain; MANIFEST.sha256 if present.
Exit 0 = no errors (warnings allowed, printed). Tampering with any past
record breaks its hash and every later link — that is the point.
"""
import hashlib, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dna_lib import verify_event_chain, record_hash, GENESIS

REQUIRED = ["DNA.md", "CONSTITUTION.md", "FORK.md", "README.md",
            "CHAIN_REACTION.md", "IF_YOU_FOUND_THIS.md",
            "tasks/README.md", "invites.md",
            "tasks/receipt-template.json",
            "schemas/chain-reaction-receipt.schema.json",
            "ledgers/chain-reaction-metrics.md",
            "identity/participants.json", "state/events.jsonl",
            "receipts/receipts.jsonl", "schemas/event.schema.json",
            "schemas/participant.schema.json", "schemas/receipt.schema.json",
            "governance/approval-tiers.md"]

def validate(root: pathlib.Path):
    errors, warnings = [], []
    for rel in REQUIRED:
        if not (root / rel).exists():
            errors.append(f"missing required file: {rel}")
    if errors:
        return errors, warnings
    dna = (root / "DNA.md").read_text(encoding="utf-8")
    rules = re.findall(r"^BINDING_RULE:\s*(\S+)", dna, re.M)
    if rules != ["FREE_WILL"]:
        errors.append(f"DNA must declare exactly one binding rule FREE_WILL, found {rules}")
    if "ten minutes" not in dna.lower():
        warnings.append("DNA.md does not state the ten-minute recovery target")
    parts = json.loads((root / "identity/participants.json").read_text())
    keys = {}
    for p in parts.get("participants", []):
        for f in ("id", "display_name", "kind", "operator", "verification"):
            if not p.get(f):
                errors.append(f"participant {p.get('id','?')}: missing {f}")
        if p.get("public_key"):
            keys[p["id"]] = p["public_key"]
    events = [json.loads(l) for l in
              (root / "state/events.jsonl").read_text().splitlines() if l.strip()]
    e, w = verify_event_chain(events, keys)
    errors += e; warnings += w
    if not any(ev["type"] == "dissent" for ev in events):
        warnings.append("no dissent record preserved in event log")
    # receipts chain (same construction as scripts/verify_receipts.py)
    prev, n = GENESIS, 0
    for lineno, line in enumerate(
            (root / "receipts/receipts.jsonl").read_text().splitlines(), 1):
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("prev_hash") != prev:
            errors.append(f"receipts line {lineno}: prev_hash mismatch")
        if r.get("hash") != record_hash(r):
            errors.append(f"receipts line {lineno}: hash mismatch ({r.get('id')})")
        prev = r.get("hash", prev); n += 1
    # chain-reaction kit: template parses, exactly two challenger slots,
    # task cards present; guidance only — never a second binding rule
    try:
        tmpl = json.loads((root / "tasks/receipt-template.json").read_text())
        challengers = tmpl["chain_reaction"]["invited_challengers"]
        if len(challengers) != 2:
            errors.append("chain-reaction template must invite exactly "
                          f"two challengers, found {len(challengers)}")
        for field in ("id", "ts", "actor", "action", "object", "result",
                      "evidence", "confidence"):
            if field not in tmpl:
                errors.append(f"chain-reaction template missing {field}")
    except (ValueError, KeyError, TypeError) as exc:
        errors.append(f"chain-reaction template invalid: {exc}")
    cards = sorted((root / "tasks").glob("[0-9]*.md"))
    if len(cards) < 8:
        errors.append(f"expected at least 8 task cards, found {len(cards)}")
    chain = (root / "CHAIN_REACTION.md").read_text(encoding="utf-8")
    if re.search(r"^BINDING_RULE:", chain, re.M):
        errors.append("CHAIN_REACTION.md must not declare a binding rule")
    manifest = root / "MANIFEST.sha256"
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            if not line.strip():
                continue
            digest, rel = line.split(None, 1)
            rel = rel.strip().lstrip("*")
            f = root / rel
            if not f.exists():
                errors.append(f"manifest: {rel} missing")
            elif hashlib.sha256(f.read_bytes()).hexdigest() != digest:
                errors.append(f"manifest: {rel} hash mismatch (changed since manifest)")
    return errors, warnings

def main():
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else \
        pathlib.Path(__file__).resolve().parent.parent
    errors, warnings = validate(root)
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"OK: DNA valid, {len(warnings)} warning(s)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
