---
applyTo: ".github/skills/**/*.md"
---

When editing skill files:

- `SKILL.md` must include YAML frontmatter with `name` and `description`.
- Skill names must be lowercase and use hyphens.
- Keep each skill narrow and explicit about when Copilot should use it.
- Prefer checklists, decision rules, and ordered steps over abstract advice.
- Do not let a skill stand in for an entire business workflow unless it is explicitly an orchestrator skill.
- Keep references aligned with the source docs in `docs/`.
- If a skill needs broad workflow context, move that context into the docs and keep the skill focused on execution behavior.
- Provider-specific skills should explain the platform mental model, what to borrow, and what not to assume.