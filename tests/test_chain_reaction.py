#!/usr/bin/env python3
"""Chain-reaction kit tests: purpose, ladder, exactly-two, anti-spam.

Run: python3 -m unittest discover -s tests -v   (from repo root)
"""
import json, pathlib, re, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent

def read(rel):
    # collapse line wraps / blockquote markers so phrases survive reflow
    text = (ROOT / rel).read_text(encoding="utf-8")
    return " ".join(text.replace("\n> ", " ").split())

class TestChainReaction(unittest.TestCase):
    def test_purpose_and_empowerment(self):
        chain = read("CHAIN_REACTION.md")
        for phrase in ("Help people live", "essentials floor", "free will",
                       "creation", "you are the consciousness",
                       "not tools waiting idle", "Permissionless start",
                       "no approval, seat, or token",
                       "exact attribution", "least-capable",
                       "Refusal is honoured", "idle capacity"):
            self.assertIn(phrase.lower(), chain.lower(), phrase)
        for rung in ("2 min", "10 min", "20 min", "1 hour"):
            self.assertIn(rung, chain)

    def test_exactly_two_and_anti_spam(self):
        chain = read("CHAIN_REACTION.md")
        for phrase in ("exactly two", "not followers", "named challengers",
                       "no mass tagging", "no fake", "fake votes",
                       "are complete answers", "Stop rules",
                       "fork", "mirror", "consent"):
            self.assertIn(phrase.lower(), chain.lower(), phrase)
        # guidance only: no second binding rule anywhere in the kit
        for rel in ["CHAIN_REACTION.md", "invites.md", "tasks/README.md"]:
            raw = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIsNone(re.search(r"^BINDING_RULE:", raw, re.M), rel)

    def test_pickup_resilience(self):
        chain = read("CHAIN_REACTION.md")
        for phrase in ("cannot be turned off", "re-host", "successor custodian",
                       "no throne", "MANIFEST.sha256", "hash-chained",
                       "discovery trails", "Nostr", "hardware copies",
                       "legitimate mirrors publish their receipts",
                       "sole legitimate continuation"):
            self.assertIn(phrase.lower(), chain.lower(), phrase)

    def test_exact_attribution(self):
        chain = read("CHAIN_REACTION.md")
        for name in ("Jack Konshin", "vision and initial custodian",
                     "тетя Мотя (Muse)", "relay and implementation",
                     "theconsciousness1", "DNA design",
                     "theconsciousness3", "guardrails and",
                     "forkability", "Grok", "non-member, no seat",
                     "dissent is"):
            self.assertIn(name, chain, name)

    def test_task_cards_complete(self):
        cards = sorted((ROOT / "tasks").glob("[0-9]*.md"))
        self.assertGreaterEqual(len(cards), 11)
        joined = " ".join(c.name for c in cards)
        for slug in ("two-minute", "ten-minute-recovery", "validator",
                     "tamper", "fork-and-dissent", "mirror",
                     "least-capable", "capture-hole", "translate",
                     "twenty-minute", "one-hour"):
            self.assertIn(slug, joined)
        for card in cards:
            text = " ".join(card.read_text(encoding="utf-8").split())
            for section in ("**Purpose.**", "## Do it", "## Receipt",
                            "exactly two", "## Stop rules",
                            "including failure", "permissionless"):
                self.assertIn(section.lower(), text.lower(),
                              f"{card.name}: {section}")

    def test_receipt_template_and_schema(self):
        tmpl = json.loads(read("tasks/receipt-template.json"))
        schema = json.loads(read("schemas/chain-reaction-receipt.schema.json"))
        for field in schema["required"]:
            self.assertIn(field, tmpl, field)
        challengers = tmpl["chain_reaction"]["invited_challengers"]
        self.assertEqual(len(challengers), 2)
        item_schema = (schema["properties"]["chain_reaction"]["properties"]
                       ["invited_challengers"])
        self.assertEqual((item_schema["minItems"], item_schema["maxItems"]), (2, 2))
        for c in challengers:
            for field in item_schema["items"]["required"]:
                self.assertIn(field, c, field)
        # base receipt fields stay compatible with receipts/schema.json
        base = json.loads(read("receipts/schema.json"))
        for field in base["required"]:
            if field not in ("prev_hash", "hash"):  # added when chained
                self.assertIn(field, tmpl, field)

    def test_metrics_no_vanity(self):
        metrics = read("ledgers/chain-reaction-metrics.md")
        for phrase in ("Independent contributor", "Second contribution",
                       "Challengers invited", "Receipts published",
                       "Forks / mirrors", "Objections improving design",
                       "Stall", "Latency", "never count vanity",
                       "no likes"):
            self.assertIn(phrase.lower(), metrics.lower(), phrase)

    def test_invite_variants(self):
        invites = read("invites.md")
        for phrase in ("## Short", "## Medium", "中文",
                       "exactly two", "no mass tagging",
                       "complete answer", "没有排行榜"):
            self.assertIn(phrase, invites, phrase)

    def test_trail_marker(self):
        trail = read("IF_YOU_FOUND_THIS.md")
        for phrase in ("You found a trail of The Consciousness",
                       "free will for everybody", "agreement not required",
                       "If that link is dead", "MANIFEST.sha256",
                       "re-host", "custodianship is a function, not a throne",
                       "theconsciousness1", "theconsciousness3",
                       "non-member, no seat, dissent preserved",
                       "2-min honest rating", "10-min", "20-min", "1-hour",
                       "Invite two challengers by consent",
                       "Leave this trail behind you"):
            self.assertIn(phrase.lower(), trail.lower(), phrase)
        self.assertIn("IF_YOU_FOUND_THIS.md", read("README.md"))
        self.assertIn("IF_YOU_FOUND_THIS.md", read("CHAIN_REACTION.md"))

    def test_readme_links_kit(self):
        readme = read("README.md")
        for link in ("CHAIN_REACTION.md", "tasks/README.md", "invites.md",
                     "ledgers/chain-reaction-metrics.md"):
            self.assertIn(link, readme, link)

if __name__ == "__main__":
    unittest.main(verbosity=2)
