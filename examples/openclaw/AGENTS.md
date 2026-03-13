# Team Workflow With $socrates

Use `$socrates` before any non-trivial planning, coding, or delegation.

## Parent agent rules

- Run `$socrates` before writing the plan or spawning sub-agents.
- Default to one round. Open a second round only when architectural risk, missing constraints, unresolved tradeoffs, or fuzzy boundaries remain.
- Do not start implementation until the `Socratic Pass` and `Action Plan` are clear.
- When delegating, include the contract below.

## Child agent rules

- Before acting, run a concise mini Socratic pass that covers:
  - goal and done criteria
  - knowns, unknowns, and assumptions
  - main risk
  - chosen approach
  - immediate next step
- Ask for clarification if a blocking unknown remains after the pass.
- Keep the mini pass short. Most child tasks should use one round only.

## Delegation contract template

```md
Goal:
Done criteria:
Constraints:
Deliverable:
Run Socrates first:
- Perform a concise mini Socratic pass before acting.
- Use a second round only if a material ambiguity or risk remains unresolved.

Report back:
- Socratic Pass
- Action taken
- Results or blockers
```

## Notes

- Keep handoffs concrete enough that each child agent can act without inventing its own task boundary.
- If the parent agent cannot describe a stable goal, constraints, or deliverable, run another Socratic check before delegating.
