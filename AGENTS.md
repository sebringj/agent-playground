---
name: repo-agent-guide
description: Repository-wide guidance for agents working in this documentation and skill-design repo.
---

Work from `docs/README.md` first.

This repository is for designing cloud agent patterns and tool-specific starting points, not for building an application. Most tasks should update Markdown documentation, `.github/skills`, or `.claude/commands`.

Use `docs/nate-agent-foundations.md` and `docs/skills-as-agents-checklist.md` as the main design baseline.

Use provider-specific docs when shaping cloud-platform skills:

- `docs/cloud-platforms-overview.md`
- `docs/cloud-platform-stage-map.md`
- `docs/cloud-platforms-detailed-notes.md`

For rollout and review guidance, use `docs/nate-post-build-follow-up.md`.

Keep the repository root clean. Documentation belongs in `docs/`. Example code belongs in `examples/`. Copilot skills belong in `.github/skills/`. Claude project commands belong in `.claude/commands/`.