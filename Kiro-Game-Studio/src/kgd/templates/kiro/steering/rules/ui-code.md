---
inclusion: fileMatch
fileMatchPattern: 'src/ui/**'
---

# UI Code Rules

- UI never owns game state — it reads from and sends events to game systems.
- All user-facing strings are localization-ready (no inline literals).
- Build accessible by default: keyboard/gamepad navigation, scalable text,
  sufficient contrast, no color-only signaling.
- Layout adapts to resolution and aspect ratio; no hardcoded pixel positions for
  anchored elements.
- Keep UI logic thin — data binding and event handling, not gameplay rules.
- Communicate with gameplay through a defined event contract, not direct calls
  into game systems.
