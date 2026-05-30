---
name: build-ecs
description: Design and implement an entity-component-system from scratch. Use when building a no-engine game that needs a scalable way to compose entities. Pair with the game-loop-programmer agent.
---

# Build ECS

Compose entities from data, run logic in systems. Start simple — don't build a
framework before the game needs one. Pair with `#game-loop-programmer`.

## Flow

1. **Justify it** — confirm the game actually needs ECS. For a small game, a
   plain array of structs or simple object composition may be enough. Recommend
   the simplest model that scales to the expected entity count.
2. **Pick a storage model** with trade-offs:
   - **Archetype / struct-of-arrays** — cache-friendly, fast iteration, more
     complex to implement.
   - **Sparse set per component** — flexible add/remove, good general default.
   - **Simple: entity = id, components in parallel maps** — easiest, fine for
     small/medium scale.
3. **Define the pieces**:
   - **Entity** — just an id (consider a generation/version to catch stale refs).
   - **Component** — plain data, no logic.
   - **System** — logic that queries entities with a component set and updates
     them, run in a defined order from the game loop.
4. **Implement** — ask before writing files. Keep queries and update order
   explicit and documented.

## Standards

- Components are data; systems are logic. Don't mix.
- Document system run order (it's a frequent source of bugs).
- Keep entity lifecycle (create/destroy) deferred to safe points in the frame.
- Don't over-engineer — match the design to the real entity counts.
