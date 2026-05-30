---
name: rendering-pipeline
description: Design and implement a renderer from scratch on a graphics API. Use when building a no-engine game and you need to draw sprites or meshes on OpenGL, WebGL, Vulkan, Metal, or a 2D canvas. Pair with the rendering-programmer agent.
---

# Rendering Pipeline

Build the layer that turns game state into pixels. Pair with
`#rendering-programmer`.

## Flow

1. **API + dimension** — confirm 2D or 3D and the graphics API (match it to the
   target platform: WebGL/WebGPU for web, OpenGL for portable desktop,
   Vulkan/Metal for control). Note the verbosity trade-off.
2. **Core loop** — clear → build draw list → submit → present. Define the camera
   and projection (orthographic for 2D, perspective for 3D).
3. **Batching** — group draws by texture/material to cut draw calls. For 2D, a
   textured-quad batcher (one big dynamic vertex buffer) is the big win.
4. **Materials/shaders** — a small abstraction over shader programs and uniforms;
   manage compilation and binding.
5. **Resources** — texture upload, vertex/index buffers, and their lifetime.
6. **Implement against budget** — measure draw calls and frame time; ask before
   writing files.

## Standards

- Stay within the documented GPU budget; track draw calls.
- Minimize state changes — batch by material/texture.
- Tunables (colors, intensities) live in uniforms/material params, not constants.
- Provide a fallback or quality tier when the target hardware range is wide.

## Start small

A 2D sprite batcher + a single textured-quad shader gets a game on screen fast.
Add lighting, post-processing, and 3D meshes only when the game needs them.
