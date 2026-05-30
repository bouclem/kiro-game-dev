---
inclusion: fileMatch
fileMatchPattern: 'tests/**'
---

# Test Standards

- **Naming**: files `[system]_[feature]_test.[ext]`; functions
  `test_[scenario]_[expected]`.
- **Determinism**: no random seeds, no time-dependent assertions — same result
  every run.
- **Isolation**: each test sets up and tears down its own state; no dependence
  on execution order.
- **Independence**: unit tests don't touch external APIs, databases, or file I/O
  — inject dependencies.
- **Fixtures**: use constant files or factory functions, not inline magic numbers
  (exception: boundary tests where the exact number is the point).
- Never disable or skip a failing test to make CI green. Fix the cause.
- A bug fix adds the test that would have caught it.
