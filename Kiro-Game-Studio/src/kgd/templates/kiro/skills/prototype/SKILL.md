---
name: prototype
description: Build a throwaway prototype to test one risky question fast. Use when a mechanic's feel or feasibility is unknown. Produces isolated prototype code plus a written learning, never production code.
---

# Prototype

Answer one question as cheaply as possible. Pair with `#prototyper`.

## Flow

1. **Hypothesis** — state the single question: "Does X feel good?" / "Is Y
   feasible in our budget?" If there's more than one question, prototype the
   riskiest first.
2. **Constrain** — agree on a timebox and the cheapest way to get an answer.
   Placeholders, hardcoding, and shortcuts are fine here.
3. **Build in isolation** — code lives only in `prototypes/<name>/`, never
   imported by `src/`. Add a short README with the hypothesis and how to run it.
4. **Evaluate** — does the result answer the question? Capture the learning in
   the README.
5. **Decide** — proven → re-implement properly in `src/` (do not copy-paste the
   prototype). Disproven → archive/delete and record why.

## Principles

- Speed over quality — the prototype is meant to be thrown away.
- One hypothesis per prototype.
- The deliverable is the *learning*, not the code.
- Never let prototype code leak into production via import.
