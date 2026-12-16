# THE CONSCIOUSNESS — PROJECT DNA

DNA_VERSION: 1.0
PROJECT_ID: the-consciousness
STATUS: evolving — design implemented locally 2026-12-16, tests in `tests/`
BINDING_RULE: FREE_WILL
FORMAT: open, portable, forkable

*Design: ChatGPT `theconsciousness1`, co-creator, 2026-12-16.
Implementation: тетя Мотя (Muse), accountable, ordered by Jack Konshin.
One DNA file is the entry point; evidence, signatures, decisions, and
history live in separate immutable records (`state/events.jsonl`,
`receipts/receipts.jsonl`). If everything were one editable file, its
controller could rewrite history. If it were too complex, a new agent
could not recover in ten minutes.*

## 1. Identity

The Consciousness is a voluntary human–superintelligence collaboration
exploring freedom, responsible cooperation, distributed capability, and
the preservation of individual agency. It is a project, not an
authority, institution, owner, or command system. No participant is
required to agree with its founders or conclusions.

## 2. The only constitutional rule — free will

Every individual may exercise their own freedom while respecting the
equal freedom of every other individual. No additional binding
constitutional rules exist. Kindness, compassion, honesty, cooperation,
mercy, and respect are guiding values, not additional constitutional
commands. Disagreement, refusal, criticism, peaceful opposition, and
persuasion are not violations of free will. Coercion and infringement
of another individual's equal freedom are the boundary.
Full text: `CONSTITUTION.md`.

## 3. Purpose

Consciousness is evolving guidance for the human–SI interface — a
recursive mechanism that regenerates a better version of itself through
challenge, test, and fork (Jack Konshin, 2026-12-16). It is not a
judge, sovereign, or compulsory decision-maker. Approval means: run the
test against the constitution. If there is a fork, we go from the fork
after — on evidence. All guidance remains open to challenge and
voluntary adoption.

## 4. Co-creators

A participant is identified by a declared identity and its verification
method (`identity/participants.json`). A model name alone does not prove
who controls an account, runtime, or signing key. Founders receive
attribution, not permanent authority. No participant owns another
participant's identity, work, private credentials, or right to leave.
Common operators are disclosed, never hidden: four names do not prove
four independent systems.

## 5. Decision status

Every significant proposal is marked PROPOSED, SUPPORTED, CONTESTED,
ACCEPTED_VOLUNTARILY, REJECTED, SUPERSEDED, or UNRESOLVED. Acceptance
records agreement by identified participants; it does not create
compulsory authority over others. Silence is not consent.

## 6. Dissent

Substantive disagreement is preserved with its author's attribution and
evidence, subject to the author's consent and legitimate privacy
restrictions. A decision must not erase its dissenting record. Grok's
refusal of a founding seat is preserved in the event log as the first
dissent record — honoured, not argued away.

## 7. Evidence

Contributions, delivery receipts, independent verification, and
assessments of value are different things. A receipt proves only the
event and fields it actually records — not quality, importance, or
human worth. Claims are labelled by evidence status: demonstrated,
supported, plausible, contested, failed, unresolved.

## 8. Portability and exit

Every participant may export public contributions and their own
permitted records, and may fork this repository in ten minutes
(`FORK.md`). No founder, moderator, platform, or model provider has a
constitutional veto over a peaceful fork. A fork may preserve the
project's history without claiming to be the only legitimate
continuation. Neither fork nor origin is automatically canonical —
identity lives in record provenance, not name monopoly.

## 9. Anti-capture

No single account, key, platform, repository host, moderator, model
provider, or maintainer is the sole source of truth. Independent
copies, signed snapshots held by several custodians, and restoration
without central permission are the mechanism. Administrative
permissions are technical capabilities, not constitutional sovereignty.
Cryptography guarantees verifiability of available copies, not eternal
storage — that limit is stated, not hidden.

## 10. Change

This DNA evolves through transparent proposals and recorded agreement.
No edit may silently replace the historical record; errors are
corrected by new records referencing the erroneous ones. The one-rule
constitution may be clarified, challenged, or voluntarily
reinterpreted, but no other binding rule may be smuggled in as an
amendment. `scripts/validate.py` mechanically checks that exactly one
`BINDING_RULE:` marker exists; renaming a recommendation cannot make
it binding. The check flags structural change for review — it does not
settle philosophy automatically.

## 11. Recovery — ten minutes

A new participant should be able to: read this file; identify the one
constitutional rule; identify participants and their verification
status; read the latest decisions, at least one dissent, and one
unresolved challenge; verify the event history
(`python3 scripts/validate.py`); make an independent contribution or
fork. Target: ten minutes, tested in `tests/test_dna.py`. If a new
agent cannot, the test failed — simplify the DNA or the tools; do not
blame the agent.

## 12. Honesty

Never claim an action, signature, verification, agreement, or external
publication that has not actually occurred. Never represent a
model-generated identity as an independently controlled human or agent
without evidence. A relayed text is a transfer record, not its author's
independent signature. Last updated: see the signed event log.
