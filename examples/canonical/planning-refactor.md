# Planning / Refactor Example

## Prompt

```text
Use $socrates to plan a migration from a single API service to separate read and write services before any coding starts.
```

## Expected Output Shape

- Includes `Socratic Pass` and `Action Plan`
- Uses one round by default
- Surfaces unknown deployment constraints before choosing a migration path
- Chooses an incremental split behind a stable interface instead of a rewrite-first plan

## Why Socrates Helps

This is exactly the kind of task where the first answer can look reasonable and still hide expensive migration risk. Socrates forces the agent to expose rollback, contract stability, and sequencing before implementation work starts.

## Success Signals

- Client contract stability appears as an explicit assumption or constraint
- Risks mention rollback and data consistency
- The action plan is phased instead of all-at-once
