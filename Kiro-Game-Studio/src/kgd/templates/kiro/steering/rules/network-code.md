---
inclusion: fileMatch
fileMatchPattern: 'src/networking/**'
---

# Network Code Rules

- **Server-authoritative** — the server owns game state. Clients predict and
  reconcile; they never dictate authoritative outcomes.
- Never trust the client. Validate every inbound message: range, ownership,
  rate, and state preconditions.
- Messages are versioned and backward-compatible within a release line.
- Account for latency and loss — design for lag compensation, interpolation, and
  reconnection.
- No secrets, tokens, or credentials in client-reachable code or packets.
- Keep bandwidth in budget: prefer deltas over full state, quantize where safe.
- Document the authority model and trust boundary for each networked system.
