---
inclusion: always
---

# Coding & Design Standards

Studio-wide standards. Path-scoped rules in `.kiro/steering/rules/` add stricter
constraints for specific directories.

## Code

- Public APIs carry doc comments explaining intent, not restating the signature.
- Gameplay values are data-driven (external config), never hardcoded.
- Public methods are unit-testable — prefer dependency injection over singletons
  for game state.
- Every significant system has an architecture decision record in
  `docs/architecture/`.
- Commits reference the relevant design doc or task ID.
- Commit messages use Conventional Commits: `feat:`, `fix:`, `chore:`, `docs:`,
  `test:`, `refactor:`. Put the story/task ID in the body.

## Design Documents

All design docs are Markdown. Each mechanic gets a dedicated file in
`design/gdd/` with these 8 sections:

1. **Overview** — one-paragraph summary
2. **Player Fantasy** — intended feeling and experience
3. **Detailed Rules** — unambiguous mechanics
4. **Formulas** — all math defined with variables
5. **Edge Cases** — unusual situations handled
6. **Dependencies** — other systems listed
7. **Tuning Knobs** — configurable values identified
8. **Acceptance Criteria** — testable success conditions

Balance values link back to their source formula or rationale.

## Testing

Required evidence before a story is Done:

| Story type | Evidence | Gate |
|---|---|---|
| Logic (formulas, AI, state machines) | Automated unit test, passing | Blocking |
| Integration (multi-system) | Integration test or documented playtest | Blocking |
| Visual/feel (animation, VFX) | Screenshot + lead sign-off | Advisory |
| UI (menus, HUD) | Manual walkthrough doc or interaction test | Advisory |
| Config/data (balance tuning) | Smoke check pass | Advisory |

Automated test rules:

- **Naming**: `[system]_[feature]_test.[ext]` for files; `test_[scenario]_[expected]`
  for functions.
- **Determinism**: same result every run — no random seeds, no time-dependent
  assertions.
- **Isolation**: each test sets up and tears down its own state; no ordering
  dependencies.
- **Independence**: unit tests don't hit external APIs, databases, or file I/O.

Do not automate: visual fidelity, "feel" qualities, platform-specific rendering,
or full gameplay sessions — those are covered by playtesting.

Never disable or skip a failing test to make CI pass. Fix the cause.
