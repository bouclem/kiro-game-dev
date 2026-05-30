---
name: design-system
description: Author a complete game design document for one mechanic or system. Use when turning an approved concept into a precise, implementable spec. Produces a GDD entry with the 8 required sections.
---

# Design System

Turn a mechanic into a precise spec an implementer won't have to guess at.
Pair with `#game-designer` or `#systems-designer`.

## Flow

1. **Scope** — confirm which single mechanic/system this covers and which pillar
   it serves. One system per document.
2. **Skeleton first** — create the file with all 8 headers empty (see
   context-management: incremental writing). Ask before creating.
3. **Draft section by section**, getting approval on each:
   1. **Overview** — one paragraph.
   2. **Player Fantasy** — the feeling this delivers.
   3. **Detailed Rules** — unambiguous mechanics.
   4. **Formulas** — every variable named, with units.
   5. **Edge Cases** — zero / negative / max / dead target / interrupted.
   6. **Dependencies** — other systems this needs.
   7. **Tuning Knobs** — the values designers will adjust.
   8. **Acceptance Criteria** — testable success conditions.
4. **Save** to `design/gdd/<system>.md` after approval.

## Principles

- Formulas over adjectives — "fast" is not a spec.
- Every number is either a tuning knob or derived from a formula.
- Edge cases are part of the design, not cleanup later.
- If a rule can't be tested, rewrite it until it can.

## Handoff

Suggest `#design-review` to validate, then `#create-architecture` (if it needs an
ADR) and `#sprint-plan` to break it into work.
