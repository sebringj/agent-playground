# Agent Playground

This repository is a documentation and skill-design workspace for building agent systems that work well with both GitHub Copilot and Claude Code.

The project is centered on one idea: agent design should start from workflows, data, permissions, observability, and evaluation, not from prompts alone.

## What This Repo Contains

- Shared design docs in `docs/`
- GitHub Copilot repository instructions and skills in `.github/`
- Claude Code project guidance and commands in `.claude/` and `CLAUDE.md`

## What This Repo Is For

Use this repository to:

- Design workflow-first agents and skills
- Compare cloud agent platform approaches
- Create provider-specific starting points
- Define evaluation and post-launch review patterns
- Keep Copilot and Claude setup aligned without duplicating the core design guidance

## Start Here

Read these first:

1. `docs/README.md`
2. `docs/nate-agent-foundations.md`
3. `docs/skills-as-agents-checklist.md`

Then use the cloud platform material:

1. `docs/cloud-platforms-overview.md`
2. `docs/cloud-platform-stage-map.md`
3. `docs/cloud-platforms-detailed-notes.md`
4. `docs/cloud-platforms/`

## Tooling Layout

### GitHub Copilot

- Repository instructions: `.github/copilot-instructions.md`
- Path instructions: `.github/instructions/`
- Skills: `.github/skills/`

### Claude Code

- Project guidance: `CLAUDE.md`
- Project commands: `.claude/commands/`

## Documentation Layout

- `docs/nate-agent-foundations.md`: Core build order for agent design
- `docs/skills-as-agents-checklist.md`: Pre-build gate for skill or agent readiness
- `docs/cloud-platforms-overview.md`: Fast comparison of cloud agent platforms
- `docs/cloud-platform-stage-map.md`: Stage-by-stage provider framing
- `docs/cloud-platforms-detailed-notes.md`: Deeper provider notes
- `docs/cloud-platforms/`: One folder per provider with a local README
- `docs/nate-post-build-follow-up.md`: Post-launch review guidance

## Example Layout

- `examples/cloud-platforms/`: Non-Markdown sample files for each provider approach

Documentation stays in `docs/`. Example code and configuration stay in `examples/`.

## Working Principle

Keep `docs/` as the shared source of truth. Tool-specific files in `.github/` and `.claude/` should point back to the docs rather than re-explaining the whole system.