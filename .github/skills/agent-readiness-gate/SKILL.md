---
name: agent-readiness-gate
description: Use this skill when deciding whether a proposed workflow slice is ready to become a skill, an orchestrating agent, or should stay in design.
---

# Agent Readiness Gate

Use this skill before proposing or writing a new agent or skill.

## Core Rule

Do not move into implementation until the workflow, data, authority, and evaluation model are clear.

## Decision Sequence

1. Check intent.
2. Check the real workflow.
3. Check data readiness.
4. Separate workflow logic from skill logic.
5. Check deterministic rails.
6. Check permissions and tool scope.
7. Check evaluation.
8. Check observability.
9. Check human review load.

## Output Format

When using this skill, return:

1. `Readiness verdict`: ready, partially ready, or not ready.
2. `Blocking gaps`: the concrete missing pieces.
3. `Recommended build unit`: skill, orchestrating agent, deterministic workflow logic, or defer.
4. `Required artifacts before build`: mission statement, workflow map, schema notes, permission matrix, evaluation plan, observability plan, and human review plan.

## Decision Rules

- If intent is vague, stop.
- If the workflow is not mapped, stop.
- If the data model is unclear, stop.
- If evaluation cannot be defined, stop.
- If the task is narrow and bounded, prefer a skill.
- If multiple bounded skills need coordination, prefer an orchestrating agent.
- If the step is deterministic, keep it outside the model.

Use `docs/skills-as-agents-checklist.md` for the full source checklist.