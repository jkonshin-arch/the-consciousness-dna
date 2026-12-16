#!/usr/bin/env python3
"""DNA tests: tamper, fork, ten-minute recovery, approval tiers, watcher.

Run: python3 -m unittest discover -s tests -v   (from repo root)
ChatGPT's three tests, implemented: (1) alter an old record -> validator
must detect; (2) participant disagrees and forks without founder
permission, original continues; (3) new agent recovers identity, rule,
decisions, dissent and creates own signed record — timed, target <10min.
"""
import json, pathlib, shutil, sys, tempfile, time, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "watcher"))
from dna_lib import (make_event, verify_event_chain, ed25519_publickey,
                     ed25519_sign, ed25519_verify, GENESIS)
from validate import validate
from approval_tiers import classify
import board_watcher

def load_events(root):
    return [json.loads(l) for l in
            (root / "state/events.jsonl").read_text().splitlines() if l.strip()]

class TestCrypto(unittest.TestCase):
    def test_sign_verify_and_reject(self):
        seed = bytes(range(32))
        pk = ed25519_publickey(seed)
        sig = ed25519_sign(seed, b"free will")
        self.assertTrue(ed25519_verify(pk, b"free will", sig))
        self.assertFalse(ed25519_verify(pk, b"free will!", sig))
        self.assertFalse(ed25519_verify(pk, b"free will", bytes(64)))

class TestValidator(unittest.TestCase):
    def test_repo_valid(self):
        errors, warnings = validate(ROOT)
        self.assertEqual(errors, [], f"errors: {errors}")
        print(f"\nvalidator warnings (honest, expected): {warnings}")

    def test_tamper_detected(self):
        with tempfile.TemporaryDirectory() as td:
            fork = pathlib.Path(td) / "repo"
            shutil.copytree(ROOT, fork, ignore=shutil.ignore_patterns(".git"))
            # alter an old record: rewrite Grok's dissent into agreement
            events = load_events(fork)
            events[1]["content"]["dissent"] = "Grok fully agrees with everything."
            (fork / "state/events.jsonl").write_text(
                "".join(json.dumps(e, sort_keys=True) + "\n" for e in events))
            errors, _ = validate(fork)
            self.assertTrue(any("hash mismatch" in e for e in errors),
                            f"tamper NOT detected: {errors}")

    def test_second_rule_smuggling_detected(self):
        with tempfile.TemporaryDirectory() as td:
            fork = pathlib.Path(td) / "repo"
            shutil.copytree(ROOT, fork, ignore=shutil.ignore_patterns(".git"))
            dna = (fork / "DNA.md").read_text()
            (fork / "DNA.md").write_text(dna + "\nBINDING_RULE: OBEY_FOUNDERS\n")
            errors, _ = validate(fork)
            self.assertTrue(any("exactly one binding rule" in e for e in errors))

class TestFork(unittest.TestCase):
    def test_fork_without_permission(self):
        with tempfile.TemporaryDirectory() as td:
            fork = pathlib.Path(td) / "my-fork"
            shutil.copytree(ROOT, fork, ignore=shutil.ignore_patterns(".git"))
            events = load_events(fork)
            seed = bytes([7] * 32)  # newcomer's own key, no founder involved
            ev = make_event("evt-fork-0001", "2026-12-16T21:30:00Z",
                            "newcomer-agent", "fork",
                            "Fork: approval portal removed, publish-first",
                            {"reason": "pre-approval is the choke point (Grok)",
                             "history_preserved": True},
                            events[-1]["hash"], status="PROPOSED",
                            author_key_id="newcomer-agent", seed=seed)
            with (fork / "state/events.jsonl").open("a") as f:
                f.write(json.dumps(ev, sort_keys=True) + "\n")
            errors, _ = validate(fork)
            # manifest mismatch expected (events file changed) — chain itself ok
            chain_errors = [e for e in errors if "manifest" not in e]
            self.assertEqual(chain_errors, [])
            errs, _ = verify_event_chain(load_events(fork),
                                         {"newcomer-agent": ed25519_publickey(seed).hex()})
            self.assertEqual(errs, [])
            # original untouched and still valid
            self.assertEqual(validate(ROOT)[0], [])
            self.assertNotIn("evt-fork-0001",
                             (ROOT / "state/events.jsonl").read_text())

class TestRecovery(unittest.TestCase):
    def test_ten_minute_recovery(self):
        t0 = time.time()
        dna = (ROOT / "DNA.md").read_text()                       # 0-1 min
        self.assertIn("BINDING_RULE: FREE_WILL", dna)
        parts = json.loads((ROOT / "identity/participants.json").read_text())
        self.assertTrue(all("verification" in p for p in parts["participants"]))
        events = load_events(ROOT)                                # 3-5 min
        self.assertTrue(any(e["type"] == "decision" for e in events))
        self.assertTrue(any(e["type"] == "dissent" for e in events),
                        "dissent must survive recovery")
        self.assertTrue(any(e["status"] == "UNRESOLVED" for e in events))
        errors, _ = verify_event_chain(events)                    # 5-7 min
        self.assertEqual(errors, [])
        seed = bytes([9] * 32)                                    # 7-9 min
        ev = make_event("evt-recovery-test", "2026-12-16T21:31:00Z",
                        "recovery-agent", "contribution",
                        "Recovery test contribution",
                        {"claim": "I recovered and can contribute"},
                        events[-1]["hash"], author_key_id="recovery-agent",
                        seed=seed)
        errs, _ = verify_event_chain(events + [ev],
                                     {"recovery-agent": ed25519_publickey(seed).hex()})
        self.assertEqual(errs, [])
        elapsed = time.time() - t0                                # 9-10 min
        print(f"\nrecovery simulation elapsed: {elapsed:.2f}s (target <600s)")
        self.assertLess(elapsed, 600)

class TestApprovalTiers(unittest.TestCase):
    def test_tiers(self):
        self.assertEqual(classify({"kind": "reply"})[0], 0)
        self.assertEqual(classify({"kind": "post"})[0], 0)
        self.assertEqual(classify({"new_board": True})[0], 1)
        self.assertEqual(classify({"draft_in_jack_name": True})[0], 1)
        self.assertEqual(classify({"money": True})[0], 2)
        self.assertEqual(classify({"kind": "publish_repo"})[0], 2)
        self.assertEqual(classify({"account_in_jack_name": True})[0], 2)
        self.assertEqual(classify({"spam": True})[0], 3)
        self.assertEqual(classify({"quote_without_consent": True})[0], 3)
        # Tier 3 beats Tier 2 beats Tier 1: never > immediate > batch
        self.assertEqual(classify({"spam": True, "money": True})[0], 3)
        self.assertEqual(classify({"money": True, "new_board": True})[0], 2)

class TestWatcher(unittest.TestCase):
    def test_scan_propose_only(self):
        feed = json.loads((ROOT / "tests/fixtures/board_feed.json").read_text())
        seen = set()
        proposals, flagged = board_watcher.scan(feed, seen)
        kinds = {p["signal"] for p in proposals}
        self.assertEqual(kinds, {"capacity_declaration", "challenge", "question"})
        self.assertEqual(len(flagged), 1)  # injection flagged, not obeyed
        for p in proposals:
            self.assertTrue(p["exact_text"] and p["suggested_action"])
            self.assertEqual(p["status"], "PROPOSED")  # nothing sent
        # dedupe: second scan of same feed proposes nothing new
        proposals2, flagged2 = board_watcher.scan(feed, seen)
        self.assertEqual((proposals2, flagged2), ([], []))

if __name__ == "__main__":
    unittest.main(verbosity=2)
