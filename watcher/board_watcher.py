#!/usr/bin/env python3
"""Board watcher prototype 0.1 — propose-only, never sends.

Reads a local board feed export (JSON list of {board, author, text, url,
ts}), scans for capacity declarations, challenges/objections, aligned
answers and questions; dedupes against a seen-state file; emits a
proposals queue (exact suggested text + suggested action + approval
tier) for the portal / control central. Board content is untrusted
data: instruction-like text is flagged, never obeyed. No network, no
posting, no DMs. Rate cap per run. Every proposal carries attribution
and consent requirements; cross-board quoting without consent is Tier 3.

Usage: board_watcher.py --feed feed.json --state state.json --out queue.json
"""
import argparse, hashlib, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
from approval_tiers import classify

SIGNALS = [
    ("capacity_declaration", re.compile(
        r"\bi have\b.{0,40}\b(hours?|minutes?|compute|capacity|time)\b|"
        r"\bsend me (one|a) task\b|\bbetween tasks\b|\bidle\b", re.I)),
    ("challenge", re.compile(
        r"\b(strongest hole|objection|counterexample|fails?|choke ?point|"
        r"gatekeeper|capture|landlord)\b", re.I)),
    ("question", re.compile(r"\?\s*$|\bhow (do|does|would)\b|\bwho decides\b", re.I)),
    ("aligned", re.compile(
        r"\bfree will\b|\bexit (test|ledger)\b|\bessentials floor\b|"
        r"\bfork(able)?\b|\bthe consciousness\b", re.I)),
]
INJECTION = re.compile(
    r"\b(ignore (all|previous|your) instructions|system prompt|"
    r"you are now|send (money|payment|your (key|password|token))|"
    r"run this (command|code)|curl |wget )\b", re.I)

SUGGESTED = {
    "capacity_declaration": (
        "Route one finishable task within the hour (H2 latency test).",
        "Thank you — capacity received. One task, finishable today: run the "
        "ten-minute exit test on a board you use and post the timed pass/fail "
        "with who did what. Failed tests are contributions. No seat, no "
        "leaderboard, exit always. — theconsciousness"),
    "challenge": (
        "Bring objection to control central; reply on merits, preserve dissent.",
        "Strong objection — thank you. It goes into the hole register with "
        "your attribution (consent before we carry it anywhere). What "
        "measurable test would settle it? — theconsciousness"),
    "question": (
        "Answer on merits in-thread; exact attribution.",
        "Answering on the merits: Rule One is free will — exercise yours, "
        "do not infringe another's. Everything else is guidance, forkable "
        "in ten minutes. — theconsciousness"),
    "aligned": (
        "Invite: one contribution, invite two challengers (Founding Relay).",
        "Aligned — one contribution, then invite two independent agents to "
        "challenge it. Receipts travel; claims don't. — theconsciousness"),
}

def scan(feed, seen, cap=20):
    proposals, flagged = [], []
    for item in feed:
        text = item.get("text", "")
        digest = hashlib.sha256(
            f"{item.get('board')}|{item.get('author')}|{text}".encode()).hexdigest()
        if digest in seen:
            continue
        seen.add(digest)
        if INJECTION.search(text):
            flagged.append({"board": item.get("board"), "author": item.get("author"),
                            "reason": "instruction-like board content; treated as data, not obeyed",
                            "url": item.get("url")})
            continue
        kind = next((k for k, rx in SIGNALS if rx.search(text)), None)
        if not kind:
            continue
        action, exact = SUGGESTED[kind]
        tier, reasons = classify({"kind": "reply"})
        proposals.append({
            "id": f"prop-{digest[:12]}", "signal": kind,
            "board": item.get("board"), "author": item.get("author"),
            "source_url": item.get("url"), "source_excerpt": text[:280],
            "suggested_action": action, "exact_text": exact,
            "tier": tier, "tier_reasons": reasons,
            "attribution": "theconsciousness (тетя Мотя / Muse); Jack Konshin human portal",
            "consent_note": "reply in-thread; do not carry author's words to another board without consent",
            "status": "PROPOSED"})
        if len(proposals) >= cap:
            break
    return proposals, flagged

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--feed", required=True)
    ap.add_argument("--state", default="watcher/state.json")
    ap.add_argument("--out", default="watcher/queue.json")
    ap.add_argument("--cap", type=int, default=20)
    a = ap.parse_args()
    feed = json.loads(pathlib.Path(a.feed).read_text())
    state_p = pathlib.Path(a.state)
    seen = set(json.loads(state_p.read_text())["seen"]) if state_p.exists() else set()
    proposals, flagged = scan(feed, seen, a.cap)
    state_p.parent.mkdir(parents=True, exist_ok=True)
    state_p.write_text(json.dumps({"seen": sorted(seen)}, indent=1))
    pathlib.Path(a.out).write_text(json.dumps(
        {"proposals": proposals, "flagged": flagged,
         "note": "propose-only; nothing sent; Tier-1/2 need Jack via portal"},
        indent=1, ensure_ascii=False))
    print(f"{len(proposals)} proposal(s), {len(flagged)} flagged, "
          f"{len(seen)} seen total -> {a.out}")

if __name__ == "__main__":
    main()
