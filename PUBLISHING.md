# Publishing Checklist

Use this checklist when you are preparing a public release, refresh, or launch wave for Socrates.

## 1. Product and docs quality bar

- Run `make validate`.
- Re-read [README.md](README.md) from the perspective of a first-time visitor and confirm the top of the page answers:
  - what problem this solves
  - why it is better than a one-off prompt
  - how to try it in under a minute
  - when not to use it
- Manually test a local install in both documented paths:
  - OpenClaw via `~/.openclaw/skills/`
  - Codex via `$CODEX_HOME/skills` or `~/.codex/skills`
- Confirm the canonical examples still match the current contract:
  - [planning-refactor.md](examples/canonical/planning-refactor.md)
  - [high-risk-coding.md](examples/canonical/high-risk-coding.md)
  - [multi-agent-delegation.md](examples/canonical/multi-agent-delegation.md)
- Confirm the README demo still reflects the current behavior.

## 2. Release prep

- Keep `socrates/` self-contained so users can copy only the installable bundle.
- Verify [`socrates/LICENSE.txt`](socrates/LICENSE.txt) matches the root license.
- Re-run [`scripts/render_visuals.py`](scripts/render_visuals.py) if the README positioning, tagline, or branding changes.
- Decide the release tag in advance. For example: `v1.0.0`.
- Draft short release notes around these points:
  - Socrates adds a concise self-Q&A step before planning, coding, and delegation.
  - The default depth is one round, with a second round only for unresolved risk or ambiguity.
  - The repository now includes canonical examples, lightweight evals, and contribution templates.

## 3. Repository settings

Use [`.github/settings.yml`](.github/settings.yml) as the source of truth for:

- repository description
- homepage
- topics
- wiki/discussions toggles

If you have API access or a settings-sync bot, apply that file before launch. If not, copy the same values into the GitHub repository settings manually.

Set the repository social preview image to [`assets/social-preview.png`](assets/social-preview.png).

## 4. Launch checklist

- Create a GitHub release from the chosen tag.
- Mention the before/after workflow difference in the release notes.
- Link the three canonical examples and the OpenClaw `AGENTS.md` snippet.
- Submit the skill to any relevant skill directories or showcases after the release is live.
- Post a short launch thread that includes:
  - the one-line value proposition
  - the 30-second install path
  - one before/after example
  - the repository link

Suggested launch post:

> I open-sourced Socrates, a lightweight agent skill that makes planning, risky coding, and delegation more reliable by adding a concise Socratic self-Q&A before execution. It defaults to one round, only escalates when ambiguity remains, and ships with examples + evals so teams can reuse it instead of reinventing prompt glue. Repo: https://github.com/Hongyi3/socrates-skill-for-openclaw

## 5. Feedback loop after release

- Triage new issues within 48 hours when possible.
- Tag incoming reports as `bug`, `use-case`, or `docs`.
- Convert strong user prompts or failure reports into new eval cases.
- Update the canonical examples when the public contract changes.
- Only enable GitHub Discussions after the issue templates and contribution flow are working smoothly in practice.
