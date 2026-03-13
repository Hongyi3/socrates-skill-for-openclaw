# Socrates

![Validate](https://github.com/Hongyi3/socrates-skill-for-openclaw/actions/workflows/validate.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-0f766e.svg)

Make agents think before they act with a concise Socratic self-Q&A that sharpens planning, non-trivial coding, and delegation without turning the workflow into philosophy class.

![Socrates terminal demo](assets/demo.gif)

## Why this exists

Socrates helps when an agent is about to do work that is expensive to get wrong:

- planning a refactor or migration
- choosing between two live implementation approaches
- touching a risky API or architecture boundary
- splitting work across multiple agents

Instead of improvising a new prompt every time, you get a stable skill with:

- a consistent output contract: `Socratic Pass` -> `Action Plan` -> `Delegation Contract` when needed
- a default one-round pass that stays lightweight
- a narrow second round only when risk or ambiguity actually remains
- reusable examples, eval cases, and contribution hooks for teams

## 30-Second Quickstart

### OpenClaw

```bash
mkdir -p ~/.openclaw/skills
cp -R socrates ~/.openclaw/skills/
```

Then prompt:

```text
Use $socrates to pressure-test this refactor before coding.
```

### Codex

Copy the skill into `$CODEX_HOME/skills` or your default local skills folder, which is often `~/.codex/skills`:

```bash
mkdir -p ~/.codex/skills
cp -R socrates ~/.codex/skills/
```

Then prompt:

```text
Use $socrates before you plan or delegate this task.
```

If you only want the distributable bundle, the installable artifact is the [`socrates/`](socrates/) directory plus [`socrates/LICENSE.txt`](socrates/LICENSE.txt).

## Before / After

### Without Socrates

```text
User: Add rate limiting to this public endpoint.

Agent:
- I'll add middleware.
- Then I'll wire config.
- Then I'll test it.
```

### With Socrates

```text
User: Use $socrates before adding rate limiting to this public endpoint.

Agent:
Socratic Pass
Round 1
- Goal and done criteria: Protect the endpoint without breaking expected client behavior.
- Knowns, unknowns, assumptions: Endpoint and middleware layer are known. Per-tenant vs global scope is still unclear. Assume safe defaults plus observability.
- Risks: Choosing the wrong scope, adding state in the wrong layer, or false positives.
- Chosen approach: Middleware-based limiter with explicit configuration points.
- Next actions and delegation: Confirm limit scope, implement in the request path, test normal and burst traffic.

Action Plan
1. Confirm the intended limit model.
2. Add the limiter in the request pipeline.
3. Test normal traffic, bursts, and failure responses.
```

The difference is not verbosity. The difference is that the agent surfaces the assumption that is most likely to create rework before it starts changing code.

## Delegation Example

```text
Use $socrates before splitting this feature across a frontend agent and a backend agent.
```

Expected result:

- the parent agent defines a shared contract before delegation
- the handoff includes `goal`, `done criteria`, `constraints`, and `deliverable`
- each child agent runs a compact mini Socratic pass before execution

See the full writeups:

- [Planning / Refactor example](examples/canonical/planning-refactor.md)
- [High-risk Coding example](examples/canonical/high-risk-coding.md)
- [Multi-agent Delegation example](examples/canonical/multi-agent-delegation.md)
- [OpenClaw AGENTS.md integration snippet](examples/openclaw/AGENTS.md)

## Why not just hand-write a prompt?

- Skills are easier to share across a team than one-off prompt snippets.
- The contract is stable enough to evaluate and document.
- The examples and eval cases make regressions easier to catch.
- The metadata in [`socrates/agents/openai.yaml`](socrates/agents/openai.yaml) improves discoverability in skill-aware tooling.

## Compatibility

| Environment | Status | Notes |
| --- | --- | --- |
| OpenClaw | Documented | Primary installation and team workflow example are included. |
| Codex | Documented | Works as a local skill in `$CODEX_HOME/skills` or `~/.codex/skills`. |
| Other Agent Skills runtimes | Experimental | The bundle is standard enough to adapt, but this repo does not claim first-class support yet. |

## When not to use Socrates

- trivial chat or direct translation
- formatting-only edits
- fully specified micro-fixes with almost no blast radius
- tasks where a second thinking pass would cost more than the mistake risk

Socrates is for sharper execution, not performative reflection.

## What ships here

```text
.
|-- .github/
|-- assets/
|-- evals/
|-- examples/
|   |-- canonical/
|   `-- openclaw/
|-- scripts/
`-- socrates/
```

- [`socrates/`](socrates/): installable skill bundle
- [`examples/canonical/`](examples/canonical/): three canonical prompts and expected output shapes
- [`evals/cases.json`](evals/cases.json): lightweight contract checks for explicit invocation, implicit invocation, Round 2 triggering, trivial skip, and delegation
- [`assets/demo.gif`](assets/demo.gif): terminal-style demo for README usage
- [`assets/social-preview.png`](assets/social-preview.png): social preview asset for the GitHub repository

## Validation

Run the self-contained checks locally:

```bash
make validate
```

That runs:

- `python3 scripts/validate_skill.py`
- `python3 scripts/validate_repo.py`

The GitHub Actions workflow in [`.github/workflows/validate.yml`](.github/workflows/validate.yml) runs the same checks on pushes and pull requests.

## Contributing

Open-source adoption depends on fast feedback loops. If you have a better trigger phrase, stronger example, or a failure case where Socrates over-thinks or under-thinks, please open an issue or PR.

- Contribution guide: [CONTRIBUTING.md](CONTRIBUTING.md)
- Code of conduct: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- Security policy: [SECURITY.md](SECURITY.md)
- Publishing and launch checklist: [PUBLISHING.md](PUBLISHING.md)

## Non-goals

- replacing normal user clarification when a blocking unknown remains
- forcing a two-round protocol on every task
- becoming a generic chain-of-thought dumping prompt
- promising compatibility with every agent framework before the workflow is validated there
