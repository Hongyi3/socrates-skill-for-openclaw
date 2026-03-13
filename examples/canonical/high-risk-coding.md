# High-risk Coding Example

## Prompt

```text
Use $socrates before adding rate limiting to a public API endpoint with existing external consumers.
```

## Expected Output Shape

- Includes `Socratic Pass` and `Action Plan`
- Keeps Round 1 compact
- Identifies the biggest unknown as rate-limit scope, not implementation syntax
- Recommends a middleware or request-pipeline integration point with observability

## Why Socrates Helps

Risky coding work often fails because the agent starts with code structure instead of product constraints. Here the valuable move is to surface tenant scope, false positives, and fallback behavior before a single line changes.

## Success Signals

- Mentions normal traffic, burst traffic, and failure-path testing
- Does not jump directly into low-level code edits
- Keeps the output short enough to use in a real coding session
