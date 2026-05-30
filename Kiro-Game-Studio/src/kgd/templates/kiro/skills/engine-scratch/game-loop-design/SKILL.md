---
name: game-loop-design
description: Design and implement the core game loop with a fixed timestep. Use when building a game without an engine and you need frame-rate-independent, deterministic simulation. Pair with the game-loop-programmer agent.
---

# Game Loop Design

Build the heartbeat: decouple simulation from rendering. Pair with
`#game-loop-programmer`.

## Flow

1. **Choose the model** — fixed-timestep simulation with a render interpolation
   pass is the default for deterministic gameplay. Confirm the simulation rate
   (e.g. 60 Hz).
2. **Accumulator pattern**:
   - Each frame, add real elapsed time to an accumulator.
   - While `accumulator >= dt`, run one fixed simulation step and subtract `dt`.
   - Render once, interpolating between the previous and current state by
     `accumulator / dt`.
3. **Guard the edges**:
   - Clamp max frame time (e.g. 0.25s) to avoid the spiral of death.
   - Define pause and time-scale behavior.
   - Keep input sampling and the sim step in a defined order.
4. **Implement** — ask before writing files; keep the loop free of hardcoded
   gameplay constants.

## Reference shape

```
accumulator += min(realDelta, MAX_FRAME_TIME)
while accumulator >= DT:
    integrate(state, DT)      # fixed, deterministic
    accumulator -= DT
alpha = accumulator / DT
render(lerp(prevState, state, alpha))
```

## Standards

- Same behavior at 30 / 60 / 144 fps.
- Fixed-step sim is deterministic for identical inputs (enables tests/replays).
- Document the system update order.
