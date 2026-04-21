# Agent Playground Docs

This repository is a documentation and starter-pattern workspace for designing cloud agent systems with a workflow-first approach.

The docs are shared across both GitHub Copilot and Claude Code. They are not Copilot-only docs.

## Reading Order

Use these docs in this order:

1. `nate-agent-foundations.md`
2. `skills-as-agents-checklist.md`
3. `cloud-platforms-overview.md`
4. `cloud-platform-stage-map.md`
5. `cloud-platforms-detailed-notes.md`
6. `cloud-platforms/`
7. `nate-post-build-follow-up.md`

Use `agent-design-plan.md` as the coordination note for why the docs are split this way.

## What Each Doc Does

- `nate-agent-foundations.md`: Core build order for designing agents and skills.
- `skills-as-agents-checklist.md`: Pre-build gate for deciding whether something should become a skill, workflow step, or orchestrating agent.
- `cloud-platforms-overview.md`: Fast comparison of major cloud agent platforms.
- `cloud-platform-stage-map.md`: Stage-by-stage map of how each platform tends to think.
- `cloud-platforms-detailed-notes.md`: Deeper architectural notes by provider.
- `cloud-platforms/`: One folder per provider with a local README and stable home.
- `nate-post-build-follow-up.md`: Day 1, day 7, day 30, and ongoing review guidance.
- `agent-design-plan.md`: Rationale and intended order of use.

## Repo Conventions

- Source documentation lives in `docs/`.
- GitHub Copilot repository instructions live in `.github/`.
- Agent skills live in `.github/skills/`.
- Claude Code project guidance lives in `CLAUDE.md` and `.claude/commands/`.
- Example artifacts live in `examples/`.
- Skills should follow the workflow-first rules in `docs/nate-agent-foundations.md` and `docs/skills-as-agents-checklist.md`.

## Tool Entry Points

- For GitHub Copilot, start with `.github/copilot-instructions.md`.
- For Claude Code, start with `CLAUDE.md`.
- For both tools, treat the docs in `docs/` as the shared source of truth.