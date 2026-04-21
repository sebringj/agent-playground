---
name: copilot-orchestration-design
description: Use this skill when designing Copilot agents and skills around workflow ownership, deterministic rails, scoped authority, and evaluation.
---

# Copilot Orchestration Design

Use this skill when shaping a Copilot-based agent design from a workflow, not from a prompt.

## Design Priorities

1. Parent agent owns the workflow.
2. Child skills own narrow tasks.
3. Deterministic steps stay outside the model.
4. Context is passed explicitly.
5. Permissions are scoped deliberately.
6. Observability and evaluation are planned before rollout.

## What To Produce

Return a design with these sections:

1. Mission.
2. Workflow trigger.
3. Systems touched.
4. Deterministic steps.
5. Skills used.
6. Context handoff rules.
7. Permissions.
8. Logging and audit trail.
9. Evaluation criteria.
10. Human review points.

## Anti-Patterns To Reject

- One giant skill that contains the whole business process.
- Broad tool access granted for convenience.
- Freeform chat used as the only workflow state.
- No plan for schema validation.
- No independent evidence that the agent completed the task correctly.

Use `docs/nate-agent-foundations.md` as the primary source.