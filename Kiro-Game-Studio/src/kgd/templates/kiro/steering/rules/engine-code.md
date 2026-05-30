---
inclusion: fileMatch
fileMatchPattern: 'src/core/**'
---

# Engine / Core Code Rules

Core systems are the foundation everything else depends on. Hold them to the
highest bar.

- Zero allocations in hot paths (per-frame update loops, render, physics step).
- Thread safety is explicit — document which systems are safe to call from which
  threads.
- Public APIs are stable and minimal. Breaking changes require a
  technical-director sign-off and an ADR.
- No gameplay logic in core — core provides capabilities, gameplay uses them.
- Profile before optimizing; document the measurement that justified the change.
- Prefer composition over deep inheritance for engine subsystems.
