---
inclusion: fileMatch
fileMatchPattern: 'src/gameplay/**'
---

# Gameplay Code Rules

- ALL gameplay values come from external config/data files, never hardcoded.
- Use delta time for every time-dependent calculation (frame-rate independence).
- No direct references to UI code — communicate via events/signals.
- Every gameplay system implements a clear interface.
- State machines have explicit transition tables with documented states.
- Write unit tests for gameplay logic; separate logic from presentation.
- Document which design doc each feature implements, in a code comment.
- No static singletons for game state — use dependency injection.

## Example

Correct (data-driven):

```gdscript
var damage: float = config.get_value("combat", "base_damage", 10.0)
var speed: float = stats.movement_speed * delta
```

Incorrect (hardcoded, no delta):

```gdscript
var damage: float = 25.0   # hardcoded gameplay value
var speed: float = 5.0     # not from config, not frame-rate independent
```
