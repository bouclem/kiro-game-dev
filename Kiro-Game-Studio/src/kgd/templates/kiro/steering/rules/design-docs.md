---
inclusion: fileMatch
fileMatchPattern: 'design/gdd/**'
---

# Design Document Rules

Every mechanic doc in `design/gdd/` must contain these 8 sections:

1. **Overview** — one-paragraph summary
2. **Player Fantasy** — intended feeling and experience
3. **Detailed Rules** — unambiguous mechanics
4. **Formulas** — all math defined with named variables
5. **Edge Cases** — unusual situations and how they resolve
6. **Dependencies** — other systems this relies on
7. **Tuning Knobs** — the configurable values
8. **Acceptance Criteria** — testable success conditions

Rules:

- Formulas state every variable and its unit. No bare numbers without meaning.
- Balance values link to their source formula or rationale.
- Edge cases are explicit — "what happens when the value is zero / negative /
  maxed / the target is dead?"
- Acceptance criteria are testable, not aspirational.
