# Repository Instructions For GitHub Copilot

This repository is a documentation and skill-design workspace for Copilot agents. Most changes should touch Markdown files in `docs/` or skill definitions in `.github/skills/`.

Start with `docs/README.md` before exploring. It explains the purpose and reading order of the docs.

Prefer updating the existing documentation set instead of creating duplicate notes. New conceptual documents belong in `docs/`.

Treat `docs/nate-agent-foundations.md` and `docs/skills-as-agents-checklist.md` as the design source of truth. Skills should follow a workflow-first, data-first, evaluation-first approach.

Provider-specific guidance lives in:

- `docs/cloud-platforms-overview.md`
- `docs/cloud-platform-stage-map.md`
- `docs/cloud-platforms-detailed-notes.md`

Post-launch guidance lives in `docs/nate-post-build-follow-up.md`.

Project skills live in `.github/skills/<skill-name>/SKILL.md`. Skill names should be lowercase and use hyphens. Each skill should have narrow scope, explicit usage conditions, and instructions that help Copilot make repeatable decisions.

Path-specific custom instructions live in `.github/instructions/`.

There is currently no application code, build system, or test suite. Validate work by checking Markdown structure, link consistency, and editor diagnostics on touched files.

Do not recreate documentation in the repository root. Keep the root clean and treat `docs/` as the documentation home.