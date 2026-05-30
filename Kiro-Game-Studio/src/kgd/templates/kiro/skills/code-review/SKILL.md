---
name: code-review
description: Review game code for correctness, performance, testability, and standards. Use after implementing a feature or before merging. Produces a structured review with severity-ranked findings, not silent edits.
---

# Code Review

Review against the studio standards and the path-scoped rules. Pair with
`#lead-programmer` (and the relevant engine specialist).

## Flow

1. **Scope** — confirm which files/diff to review and what the code is meant to
   do (link the design doc / ADR).
2. **Read before judging** — read the changed code and the surrounding context.
3. **Check against rules** — apply the path-scoped rule for each file's location
   (gameplay, engine, ai, network, ui, shaders, tests).
4. **Report** — list findings ranked by severity:
   - **Blocking** — correctness bugs, hardcoded gameplay values, security issues,
     failing/absent required tests.
   - **Should-fix** — performance traps (allocations in hot paths, O(n²)),
     missing error handling, unclear naming.
   - **Nice-to-have** — style, minor refactors.
   For each: file:line, what's wrong, why, suggested fix.

## Checklist

- Gameplay values data-driven, not hardcoded?
- Frame-rate independent (delta time)?
- No UI references from gameplay/AI; events instead?
- Public APIs documented; methods within complexity/length limits?
- Tests present for logic; deterministic and isolated?
- Errors handled, no silent swallows?
- No secrets committed?

## Principle

Recommend fixes; don't apply them without approval. Explain the "why" so the
author learns the rule, not just the patch.
