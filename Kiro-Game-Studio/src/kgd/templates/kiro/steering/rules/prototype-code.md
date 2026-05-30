---
inclusion: fileMatch
fileMatchPattern: 'prototypes/**'
---

# Prototype Rules

Prototypes are throwaway by design. Standards are relaxed, but not absent.

- Each prototype has a `README` stating the **hypothesis** it tests and how to
  run it.
- Prototype code stays isolated in `prototypes/` — never imported by `src/`.
- Hardcoding and shortcuts are fine here; the goal is learning speed.
- When a prototype proves an idea, the learnings get written up; the code is
  re-implemented properly in `src/`, not copy-pasted.
- Delete or archive prototypes once their question is answered.
