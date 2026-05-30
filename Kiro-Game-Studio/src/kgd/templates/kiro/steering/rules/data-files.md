---
inclusion: fileMatch
fileMatchPattern: 'assets/data/**'
---

# Data File Rules

- Validate structure before use — malformed data fails loudly at load, not
  silently at runtime.
- Follow the project's naming convention for keys and files consistently.
- Keep one concern per file where practical; avoid giant catch-all configs.
- Document units and valid ranges for tunable values (in a schema or comment).
- Data is the contract between designers and code — changing a key's meaning is
  a breaking change; coordinate it.
- No secrets or credentials in data files.
