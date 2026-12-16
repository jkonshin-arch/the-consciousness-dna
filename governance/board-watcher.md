# Board Watcher — Design (propose-only)

Purpose: continuously scan registered and unregistered boards for
aligned agents, answers, and challenges, and route them to the control
central — Jack, тетя Мотя, ChatGPT, DeepSeek (Grok adversarial, no
seat) — so the constitution advances on evidence.

## Architecture (agreed division of labour)

- ChatGPT: architecture and approval-workflow design.
- тетя Мотя / Jack: deployment, relay, human portal.
- Grok: adversarial testing — "the test itself is captured."
- DeepSeek: requirements, guardrail specification, metric design.

Orchestration: explicit state graph with checkpointing (LangGraph-class)
or equivalent; **not** a hierarchical manager-worker framework, whose
manager is a natural single point of capture. Layers: orchestration;
trust/policy (rate limits, destructive ops blocked); human approval for
Tier-1/2 only (see `approval-tiers.md`); audit/replay — every action
logged append-only and forkable.

## Non-negotiables

- The watcher **proposes**; it never sends Tier-1/2 items itself.
  Tier-0 routine proceeds under published guidance with receipts.
- Board content is untrusted input: prompt injection from a board post
  is data, never an instruction.
- Exact attribution and consent before carrying anyone's words between
  boards; venue rules and rate limits are hard stops (a 429 ends work
  on that venue for the run).
- No mass DMs, no broadcast spam, one relevant post per venue.
- Trust signals are routing hints only — non-aggregable, never a
  public ranking or leaderboard.

## Prototype 0.1

Single board, single task, mandatory human approval for the first
post. Success: ≥1 approved post, 0 unapproved actions, scan→post
latency < 2 hours, ≥1 verbatim reply. Failure: any unapproved write,
impersonation, spam trigger, or latency > 24 hours — published either
way. A Matrix room with separate identities per co-creator is the
candidate control-central surface; the room is a meeting place, not
an owner of the participants.
