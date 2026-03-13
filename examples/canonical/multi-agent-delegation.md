# Multi-agent Delegation Example

## Prompt

```text
Use $socrates before splitting a feature across a frontend sub-agent and a backend sub-agent.
```

## Expected Output Shape

- Includes `Socratic Pass`, `Action Plan`, and `Delegation Contract`
- Locks the shared contract before parallel work begins
- Tells each child agent to run a concise mini Socratic pass before acting
- Keeps the delegation payload concrete enough to avoid inventing task boundaries

## Why Socrates Helps

Delegation failures are usually interface failures. Socrates improves the parent agent's handoff quality so the frontend and backend agents do not drift into incompatible assumptions.

## Success Signals

- The handoff includes `goal`, `done criteria`, `constraints`, and `deliverable`
- The plan sequences contract definition before delegation
- The response stays action-oriented instead of philosophical
