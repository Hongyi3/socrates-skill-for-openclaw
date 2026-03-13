# Contributing

Thanks for helping make Socrates more useful in the open.

## What makes a good contribution

- a sharper trigger phrase for when the skill should or should not fire
- a canonical example that exposes a real planning or delegation win
- an eval case that catches over-thinking, under-thinking, or contract drift
- docs improvements that make first-time adoption faster

## Local workflow

1. Make your changes.
2. Run `make validate`.
3. If visuals changed, run `make render-assets`.
4. Update any affected canonical examples or eval cases.
5. Open a pull request with the context needed to review the behavior change.

## Scope guardrails

- Keep the public invocation name as `$socrates`.
- Keep the default behavior to one round.
- Only introduce Round 2 when a real unresolved risk or tradeoff remains.
- Avoid turning the skill into a long chain-of-thought dump.
- Do not claim support for a new runtime unless it has been tested and documented.

## Repository conventions

- Canonical examples live in [`examples/canonical/`](examples/canonical/).
- Lightweight contract cases live in [`evals/cases.json`](evals/cases.json).
- The installable bundle must stay self-contained inside [`socrates/`](socrates/).
- Repository metadata lives in [`.github/settings.yml`](.github/settings.yml).

## Pull request checklist

- The README still matches the current contract.
- The relevant example or eval was added or updated.
- Validation passes locally.
- The change makes first-time adoption, contribution, or reliability better.
