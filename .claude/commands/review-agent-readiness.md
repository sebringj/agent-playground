---
description: Review whether a proposed skill or agent is ready to build using the repo's readiness checklist.
---

Use `docs/skills-as-agents-checklist.md` as the gate.

Return:

1. Readiness verdict: ready, partially ready, or not ready.
2. Blocking gaps.
3. Recommended build unit: skill, orchestrating agent, deterministic workflow logic, or defer.
4. Required artifacts before build.

Check for:

- Clarity of intent
- Real workflow mapping
- Data readiness
- Skill versus workflow boundary
- Deterministic rails
- Permissions
- Evaluation
- Observability
- Human review load