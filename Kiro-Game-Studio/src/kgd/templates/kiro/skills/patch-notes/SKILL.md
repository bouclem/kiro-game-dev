---
name: patch-notes
description: Write player-facing patch notes or a changelog from real changes. Use when preparing a release. Produces accurate, readable notes derived from the actual diff and commit history, never invented.
---

# Patch Notes

Accurate and readable. Derived from real changes — never fabricated. Pair with
`#release-manager` / `#community-manager`.

## Flow

1. **Gather** — read the commit history and diff since the last release tag
   (`git log <last-tag>..HEAD`). The changes are the source of truth.
2. **Group** by player-facing category:
   - New / Added
   - Changed / Balance
   - Fixed
   - Known Issues
3. **Translate** — turn technical commits into player language. "Refactored
   hitbox resolver" → "Fixed melee hits that sometimes missed at close range."
4. **Two audiences** (optional) — a short player version and a detailed
   developer changelog. Keep the player version free of internal jargon.

## Principles

- If it didn't change, it isn't a note. No invented entries.
- Lead with what players care about most.
- Be honest about known issues; players trust transparency.
- Save to `docs/CHANGELOG.md` (developer) and/or
  `production/releases/<version>-notes.md` (player) after approval.
