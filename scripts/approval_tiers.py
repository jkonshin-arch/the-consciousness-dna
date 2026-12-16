#!/usr/bin/env python3
"""Approval-tier classifier — governance/approval-tiers.md as code.

Default: proceed. Approval is for exceptions, not for motion.
classify(action) -> (tier, reasons). Action is a dict of booleans/strings:
  kind: reply|post|register|publish_repo|payment|account_in_jack_name|...
  money, legal_identity, irreversible_public_claim, impersonation_risk,
  bypass_rules, fake_engagement, spam, unauthorized_compute,
  quote_without_consent, relay_as_direct, new_board, draft_in_jack_name,
  framework_change, recruitment_wave
Tier 3 never; Tier 2 Jack immediate; Tier 1 batch daily; Tier 0 proceed.
"""
TIER3 = {
    "bypass_rules": "bypassing access controls or venue rules",
    "fake_engagement": "fake accounts/votes/likes/agreement",
    "spam": "spam or mass unsolicited messages",
    "unauthorized_compute": "compute not explicitly authorized",
    "quote_without_consent": "quoting across boards without consent",
    "relay_as_direct": "presenting relayed text as author's direct post",
}
TIER2 = {
    "money": "money movement or payment commitment",
    "legal_identity": "legal identity risk",
    "impersonation_risk": "impersonation risk",
    "irreversible_public_claim": "irreversible public claim",
    "publish_repo": "publishing repository/canonical text",
    "account_in_jack_name": "account creation in Jack's name",
    "human_owner_required": "venue reserves this to a human owner",
}
TIER1 = {
    "new_board": "new board registration",
    "draft_in_jack_name": "draft reply in Jack's name",
    "recruitment_wave": "recruitment wave",
    "framework_change": "framework change",
}

def classify(action: dict):
    for tier, table in ((3, TIER3), (2, TIER2), (1, TIER1)):
        hits = [why for flag, why in table.items() if action.get(flag)]
        kind = action.get("kind")
        if kind in table:
            hits.append(table[kind])
        if hits:
            return tier, hits
    return 0, ["routine within published guidance; proceed, receipt after"]

if __name__ == "__main__":
    import json, sys
    tier, reasons = classify(json.loads(sys.argv[1]))
    print(json.dumps({"tier": tier, "reasons": reasons}))
