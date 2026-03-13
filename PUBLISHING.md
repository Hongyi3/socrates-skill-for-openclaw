# Publishing Checklist

Use this checklist before publishing the project to GitHub.

## Pre-publish

1. Validate the skill folder with the `skill-creator` validator:

   ```bash
   python3 /path/to/skill-creator/scripts/quick_validate.py socrates
   ```

2. Review `README.md` from a first-time visitor perspective.
3. Test a local install by copying `socrates/` into your skills directory and invoking `$socrates`.
4. Confirm the OpenClaw example in `examples/openclaw/AGENTS.md` matches the current protocol.
5. Re-read `socrates/references/examples.md` and make sure the examples still match the skill behavior.

## GitHub setup

1. Initialize git if this folder is not already a repository.
2. Create the first commit.
3. Create a public GitHub repository.
4. Push the repository and verify the rendered Markdown files.

## Release notes

For the first public release, describe these points:

- Socrates adds a concise self-Q&A step before planning, coding, and delegation.
- The default depth is one round, with an adaptive second round only for unresolved risk or ambiguity.
- The repository includes an OpenClaw `AGENTS.md` example for parent and child agent teams.

## Keep stable

- Keep `socrates/` self-contained so installers can copy or package the skill without the rest of the repo.
- Keep the public invocation name as `$socrates`.
- Keep the output contract stable unless you are making a deliberate breaking change.
