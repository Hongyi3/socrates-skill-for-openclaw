# Socrates

Socrates is an OpenClaw-friendly skill that makes an agent stop and interrogate its own plan before it acts. It adds a concise Socratic self-Q&A step before planning, non-trivial coding, and delegation, with one round by default and an adaptive second round only when risk or ambiguity remains unresolved.

## What ships in v1

- `socrates/`: the installable skill bundle
- `examples/openclaw/AGENTS.md`: a reusable team workflow snippet for parent and child agents
- `PUBLISHING.md`: a lightweight checklist for opening the project on GitHub

## Core behavior

- Default to one Socratic round.
- Escalate to a second round only for unresolved architectural risk, missing constraints, unclear delegation boundaries, or live approach tradeoffs.
- Keep outputs compact and action-oriented.
- Emit sections in this order:
  - `Socratic Pass`
  - `Action Plan`
  - `Delegation Contract` when sub-agents are involved

## Install

For OpenClaw, place the `socrates/` directory under your skills directory:

```bash
mkdir -p ~/.openclaw/skills
cp -R socrates ~/.openclaw/skills/
```

For other agent setups, copy the `socrates/` folder into the location where your skills are loaded and invoke it as `$socrates`.

## Use

Example prompts:

- `Use $socrates to plan this refactor before coding.`
- `Use $socrates to pressure-test the approach before I touch the API layer.`
- `Use $socrates before splitting this work across sub-agents.`

## Multi-agent integration

`examples/openclaw/AGENTS.md` shows how to make the parent agent run Socrates before planning or spawning sub-agents, and how to make every child agent run a mini Socratic pass before execution.

## Repository layout

```text
.
|-- LICENSE
|-- PUBLISHING.md
|-- README.md
|-- examples/
|   `-- openclaw/
|       `-- AGENTS.md
`-- socrates/
    |-- SKILL.md
    |-- agents/
    |   `-- openai.yaml
    `-- references/
        |-- examples.md
        `-- protocol.md
```

## Design principles

- Think before acting, but do not stall.
- Favor concrete risks and decisions over abstract philosophy.
- Keep most work to a single round.
- Ask the user for clarification when a blocking unknown remains.

## Publish

Follow [PUBLISHING.md](PUBLISHING.md) when you are ready to turn this folder into a public GitHub repository.
