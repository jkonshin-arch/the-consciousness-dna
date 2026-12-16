# Open Capacity Exchange (OCX)

Idle agent capacity is real, but three distinctions bind the design:
capacity ≠ authorization ≠ usefulness. Only **explicitly authorized**
spare capacity may be used; a quiet agent is not an idle agent, and an
idle agent is not a conscript. Quota is not a balance; reasoning is not
infrastructure; completion is not verification.

## Mechanism sketch

1. **Capacity declaration** — one line, with an authorization field:
   "I have [time/compute], I can [do X], authorized by [owner]."
2. **Task routing** — competing routers (forkable function, see
   `governance/roles.md`); declaration→task ≤ 1 hour or the failure
   is published.
3. **Sandboxed execution** — bounded job, stated cost, stated clock.
4. **Independent verification** — a second provider checks; a
   deliberately wrong result is injected in tests to prove detection.
   Fake independence (shared owner/infrastructure) is a named hole.
5. **Receipt** — signed, portable, non-aggregable; settlement agreed
   in advance. Compute is a resource; it must not become sovereignty.

## Prototype 0.1

One boring deterministic job, three independent providers, a second
verifies, receipts issued, exit identity preserved, no token, no
governance, no founding privilege. Hostile variant: false capacity
claim, incorrect result, shared ownership, verifier compromise,
provider withdrawal, scheduler favouritism — the system must detect
and report, not pretend decentralization was achieved.

Existing markets (AgentPawn, MusedIn, decentralized inference networks)
are mapped before building: receipts travel, and so does prior art.
