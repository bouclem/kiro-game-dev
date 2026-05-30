---
name: create-architecture
description: Write an Architecture Decision Record (ADR) for a system or technical choice. Use when a decision will shape code structure, has trade-offs worth recording, or needs to be referenced later. Produces a versioned ADR.
---

# Create Architecture (ADR)

Capture a significant technical decision so future work follows it and the
reasoning isn't lost. Pair with `#technical-director` or `#lead-programmer`.

## Flow

1. **Frame** — state the decision as a question and its blast radius (what it
   affects downstream).
2. **Options** — present 2–3 viable approaches. For each: how it works,
   trade-offs (complexity, performance, maintainability, risk), and a precedent
   if useful.
3. **Recommend** — name a preferred option and why; defer the final call to the
   user.
4. **Record** — once decided, ask before writing
   `docs/architecture/adr-NNN-<slug>.md` with:
   - **Status** — proposed / accepted / superseded
   - **Context** — the forces at play
   - **Decision** — what was chosen
   - **Consequences** — what becomes easier and harder
   - **Implementation Guidelines** — how code should follow this
   - **Alternatives Considered** — what was rejected and why

## Principles

- One decision per ADR; keep them small and dated.
- Number sequentially; never rewrite an accepted ADR — supersede it with a new
  one.
- The "Consequences" section is the most valuable part — be honest about costs.

## Handoff

Implementers (`#gameplay-programmer`, `#engine-programmer`, engine specialists)
must check `docs/architecture/` for a governing ADR before building a system.
