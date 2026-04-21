# CLAUDE.md

## What This Repo Is

This repository is a documentation and skill-design workspace for agent architecture, not an application codebase.

The main outputs in this repo are:

- Documentation in `docs/`
- Copilot skills in `.github/skills/`
- Claude project commands in `.claude/commands/`

## Start Here

Read `docs/README.md` first. It defines the reading order and explains how the docs fit together.

The primary design sources are:

- `docs/nate-agent-foundations.md`
- `docs/skills-as-agents-checklist.md`

Provider guidance lives in:

- `docs/cloud-platforms-overview.md`
- `docs/cloud-platform-stage-map.md`
- `docs/cloud-platforms-detailed-notes.md`

Post-build review guidance lives in:

- `docs/nate-post-build-follow-up.md`

## Working Rules

1. Keep `docs/` as the source of truth.
2. Do not recreate documentation in the repository root.
3. Prefer updating an existing doc over creating overlapping notes.
4. Keep guidance practical, workflow-first, and architecture-focused.
5. Treat agent design as intent -> workflow -> data -> deterministic rails -> permissions -> observability -> evaluation -> rollout.
6. Do not design from prompts first. Design from workflows first.

## Tool-Specific Layout

### Copilot

- Repository instructions: `.github/copilot-instructions.md`
- Path instructions: `.github/instructions/`
- Skills: `.github/skills/`

### Claude Code

- Project guidance: `CLAUDE.md`
- Project commands: `.claude/commands/`

The docs in `docs/` are shared across both tools.

## Validation

There is no application build or test suite in this repo.

Validate changes by:

- Checking Markdown structure and clarity
- Checking editor diagnostics for touched files
- Preserving the intended documentation and skill layout

## What Good Work Looks Like Here

- Narrow, reusable skills
- Explicit workflow ownership
- Clear provider tradeoffs
- Strong evaluation and observability guidance
- Minimal duplication between Copilot-specific and Claude-specific setup