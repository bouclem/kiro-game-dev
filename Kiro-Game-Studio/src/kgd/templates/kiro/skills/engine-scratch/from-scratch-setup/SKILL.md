---
name: from-scratch-setup
description: Set up a game project built without a commercial engine. Use when building in raw code (C++/SDL, raylib, Rust, JS/Canvas/WebGL, pygame, LÖVE, or custom). Chooses language + framework and lays out the platform/engine/game architecture.
---

# From-Scratch Setup

Stand up a no-engine project and decide how much engine to actually build. Pair
with `#custom-engine-architect`.

## Flow

1. **Clarify intent** — is the goal to ship a game fast, or to learn engine
   internals? This changes how much to hand-roll vs. library-wrap.
2. **Pick the stack** against the target platform and team reach:
   - **C/C++ + SDL2 or raylib** — portable desktop, lots of control.
   - **Rust + macroquad / wgpu / Bevy-free** — safety, modern tooling.
   - **JS/TS + Canvas2D or WebGL** — instant web reach, easy distribution.
   - **Python + pygame** — fastest to prototype; weaker for shipping at scale.
   - **Lua + LÖVE** — quick 2D, batteries included.
3. **Decide the subsystem set** — only what the game needs: loop, rendering,
   input, audio, asset loading, math, collision. Defer the rest.
4. **Lay out layers** — platform → engine → game, dependencies pointing down.
   Map these to `src/` folders.
5. **Tooling** — build system (CMake/Cargo/npm), `.gitignore`, a test harness,
   and a run command.
6. **Record** — ask before writing `docs/tech-stack.md`.

## Principles

- Build the engine just-in-time, driven by what the game needs now.
- Wrap libraries for the un-fun parts unless learning them is the point.
- Establish the platform/engine/game boundary before writing gameplay.

## Handoff

`#game-loop-design`, then `#rendering-pipeline`, `#asset-loading`, `#build-ecs`
as the game demands them.
