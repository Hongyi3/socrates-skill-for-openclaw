# Lightweight Evals

These evals are contract checks, not a heavyweight benchmark suite.

Each case in [cases.json](cases.json) captures a user prompt, the behavior Socrates should exhibit, and the sections that must appear or stay absent. Use them to regression-check prompt quality when the skill text, examples, or metadata changes.

## What is covered

- explicit invocation
- implicit invocation
- Round 2 triggering
- trivial-task skip behavior
- delegation contract emission

## How to use

1. Run the prompt with an agent that has the `socrates/` skill installed.
2. Compare the output to the required sections and behavior notes in `cases.json`.
3. Treat changes to those expectations as public contract changes and update:
   - the canonical examples
   - the README
   - this eval file

For CI, this repository currently validates the shape and completeness of the eval definitions rather than executing live model calls.
