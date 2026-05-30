---
name: asset-loading
description: Design asset loading and management without an engine's content pipeline. Use when a from-scratch game needs to load textures, audio, fonts, levels, and config. Pair with the platform-programmer agent.
---

# Asset Loading

Get textures, audio, fonts, and data into the game when there's no engine
importer. Pair with `#platform-programmer`.

## Flow

1. **Catalog asset types** — images, audio, fonts, level/config data. Pick decode
   libraries (e.g. stb_image, dr_libs) rather than writing decoders unless that's
   the point.
2. **Path strategy** — one asset-root abstraction; never scatter platform paths
   through game code. Decide loose files (dev) vs. a packed archive (release).
3. **Loading model**:
   - Synchronous for small projects (load at startup / level start).
   - Asynchronous (worker thread / promises) when load hitches hurt.
   - A handle/cache so the same asset isn't loaded twice.
4. **Lifetime** — define when assets load and unload (per level, ref-counted, or
   load-all-at-start for small games).
5. **Validation** — verify files exist and parse; fail loudly at load, not
   silently at use. Treat file contents as untrusted input.
6. **Implement** — ask before writing files.

## Standards

- One asset-access interface hides platform path differences.
- Cache by key; don't double-load.
- Validate and handle missing/corrupt assets gracefully.
- Config/data files follow the data-file rules (structure validated, no secrets).

## Start small

Synchronous load-at-startup with a simple cache is fine for most small games.
Add async streaming only when load times demand it.
