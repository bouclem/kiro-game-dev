---
inclusion: always
---

# Context Management

Context is the scarcest resource in a long session. Manage it actively.

## Files Are the Memory

Conversations get compacted or lost; files on disk persist. Treat
`production/session-state/active.md` as the living checkpoint and update it after
each milestone: design section approved, architecture decision made,
implementation milestone reached, test results obtained.

The state file holds: current task, progress checklist, key decisions, files in
flight, and open questions. After any disruption (compaction, crash, restart),
read it first.

## Incremental File Writing

When building a multi-section document (design doc, architecture doc, lore):

1. Create the file with a skeleton — all headers, empty bodies.
2. Draft one section at a time in conversation.
3. Write each section to the file as soon as it's approved.
4. Update the session-state file after each section.
5. Once a section is on disk, its discussion can be safely dropped from context.

This keeps the window holding only the current section instead of the whole
document's history.

## Optional Status Block

During Production/Polish/Release, include a parseable focus block in `active.md`:

```markdown
<!-- STATUS -->
Epic: Combat System
Feature: Melee Combat
Task: Implement hitbox detection
<!-- /STATUS -->
```

All three fields are optional. Update it when switching focus; clear it when
there's no active focus.

## Delegation

Use sub-agents for research and exploration across many files — they run in
their own context and return only a summary. Use direct reads when you already
know the 1–2 files to check.
