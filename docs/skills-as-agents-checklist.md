# Skills As Agents Checklist

This document is the gate before building an agent. It translates Nate's ideas into a practical checklist for deciding whether something should be a skill, a workflow step, or an orchestrated agent system.

## Core Rule

Do not build an agent because a task sounds automatable. Build an agent only after the workflow, data, permissions, and evaluation model are clear.

## Use This In Order

Move through these stages in sequence. If a stage fails, stop and fix the design before moving on.

## Stage 1: Intent Check

Checklist:

- Can we describe the job in one sentence?
- Is the business outcome specific?
- Do we know what success looks like in measurable terms?
- Do we know what failure looks like?
- Have we named the non-goals?
- Do we know what should remain human-owned?

## Stage 2: Workflow Reality Check

Checklist:

- Do we know the trigger?
- Do we know the starting inputs?
- Do we know every required state transition?
- Have we mapped exception paths?
- Have we identified human review points?
- Do we know where the task ends?

## Stage 3: Data Readiness Check

Checklist:

- Do we know the systems of record?
- Is there a clear source of truth for each field?
- Are input and output schemas defined?
- Are validation rules defined?
- Do we know which writes are allowed?
- Can we audit every mutation?

If no:

- Stop. This is a data problem before it is an agent problem.

## Stage 4: Skill Vs Workflow Check

Use a skill if the task is:

- Narrow.
- Bounded.
- Input-output clear.
- Reasoning-heavy or language-heavy.
- Safe to retry or escalate.

Keep it as workflow logic if the task is:

- A deterministic state transition.
- A routing rule.
- A required validation step.
- A permissions check.
- An escalation threshold.

Create an orchestrating agent only if:

- Multiple skills need coordination.
- The workflow has clear stages.
- Parent-child handoffs can be defined explicitly.
- Shared state can be structured.
- Child scopes can be kept narrow.

## Stage 5: Deterministic Rails Check

Checklist:

- Are triggers deterministic?
- Are state changes deterministic?
- Are required checks outside the model?
- Is retry behavior defined?
- Is idempotency handled?
- Is escalation behavior explicit?

## Stage 6: Authority And Tooling Check

Checklist:

- What can this skill or agent read?
- What can it write?
- What actions require approval?
- What actions are forbidden?
- What tools are available by default?
- What data is sensitive?

## Stage 7: Evaluation Check

Checklist:

- Can we evaluate whether the task was completed correctly?
- Can we detect schema violations?
- Can we detect silent bad writes?
- Can we measure human correction rate?
- Can we compare agent output to workflow outcomes?

## Stage 8: Observability Check

Checklist:

- Will we log the trigger?
- Will we log the context loaded?
- Will we log the skill or tool invoked?
- Will we log the output and the write?
- Will we log the validation result?
- Can we reconstruct the task path later?

## Stage 9: Human Load Check

Checklist:

- Who reviews outputs?
- Who handles exceptions?
- Who monitors evaluation?
- Who owns prompt or skill revisions?
- Can the team absorb the new throughput?

## Final Decision Matrix

### Build A Skill

- The task is narrow.
- Inputs and outputs are clear.
- The workflow already exists.
- Failure is containable.

### Build An Orchestrating Agent

- There are multiple bounded skills.
- Workflow stages are explicit.
- Context handoff can be structured.
- Permissions can be scoped per child task.

### Do Not Build Yet

- Intent is vague.
- Data is not ready.
- Workflow is not mapped.
- Evaluation is not defined.
- Human ownership is unclear.

## Deliverables Before Any Agent Build Starts

1. Mission statement.
2. Workflow map.
3. Schema and source-of-truth notes.
4. Deterministic versus agentic boundary list.
5. Permission matrix.
6. Evaluation plan.
7. Observability plan.
8. Human review plan.