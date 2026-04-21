# Building Agents: Practical Sequence for Copilot Skills and Agents

This document turns the source notes into a practical order of operations for building useful agents. The goal is not to ship a clever demo. The goal is to design agents, skills, and workflows that stay reliable after day one.

## Core Principle

Agents should sit on top of clear intent, clean data, deterministic workflow rails, and explicit evaluation. They should not be used to hide confusion in any of those layers.

If the business logic is vague, the data model is weak, or the process is informal, the agent will amplify those problems.

## What To Design First

Before writing a skill or agent prompt, define these five things:

1. The exact job to be done.
2. The workflow the agent is entering.
3. The systems of record the agent can read from and write to.
4. The points where deterministic logic should stay hardcoded.
5. The checks that prove the agent did the task correctly.

If those five things are not clear, the next step is not prompt writing. The next step is system design.

## Recommended Build Order

### 1. Start With Clarity Of Intent

Define what the agent is actually for.

Questions to answer:

- What business outcome is this agent supposed to improve?
- What decision, transformation, or action is the agent responsible for?
- What makes this workflow specific to us instead of generic?
- What does success look like in observable terms?
- What should never be delegated to the agent?

Output from this stage:

- A one-sentence mission for the agent.
- A bounded task list.
- A list of non-goals.
- A definition of success and failure.

### 2. Map The Actual Workflow Before Automating It

Do not automate the idealized process. Map the real one, including exceptions, tribal knowledge, manual workarounds, and approval steps.

Questions to answer:

- What triggers the workflow?
- What inputs arrive at the start?
- Which steps are deterministic every time?
- Which steps require judgment, summarization, drafting, or classification?
- Where are the handoff points between humans, software, and agents?
- What edge cases break the normal flow?

Output from this stage:

- A step-by-step workflow map.
- Trigger definitions.
- Exception paths.
- Human review checkpoints.

Design rule:

Keep the rails deterministic where possible. Let the agent operate inside the workflow, not replace the workflow definition itself.

### 3. Fix The Data Layer Before Giving The Agent Access

Agents are not automatic data organizers. If schemas, ownership, and source-of-truth rules are unclear, the agent will make the system harder to trust.

Questions to answer:

- What objects does the workflow depend on?
- Where does each field live?
- Which system is authoritative when two systems disagree?
- What fields are required, optional, derived, or forbidden?
- What validations must happen before a write is accepted?
- What audit trail is required for every update?

Output from this stage:

- Schema definitions.
- Source-of-truth decisions.
- Validation rules.
- Read and write permissions.
- Logging requirements for mutations.

### 4. Separate Skills From Workflows

A skill is a capability. A workflow is the process that decides when and why that capability is used.

Examples of skills:

- Draft an email.
- Summarize a ticket.
- Extract fields from a document.
- Call an API.
- Classify urgency.

Examples of workflows:

- Triage inbound support issues.
- Prepare a sales follow-up.
- Update a CRM after a customer call.
- Review and route bug reports.

Design rule:

Do not put an entire business process into one skill and expect the agent to run it consistently. Hardwire the workflow steps, triggers, and transitions. Use skills for the bounded tasks inside those steps.

### 5. Decide What Should Be Deterministic Vs Agentic

Keep deterministic:

- Event triggers.
- State transitions.
- Required field checks.
- Routing rules.
- Permission checks.
- Idempotency protections.
- Retry behavior.
- Escalation thresholds.

Use agent reasoning for:

- Drafting.
- Summarization.
- Extraction from messy input.
- Classification where probabilistic judgment is acceptable.
- Ranking or recommendation.
- Rewriting in a defined tone or format.

### 6. Scope Authority Deliberately

An agent should only have the minimum authority required for its mission.

Questions to answer:

- What can the agent read?
- What can the agent write?
- What actions require approval?
- What actions are never allowed?
- What data is sensitive or regulated?
- What tools should be unavailable by default?

### 7. Build Observability From Day One

Never rely on the agent's own claim that it succeeded.

Track at minimum:

- Trigger received.
- Context loaded.
- Skill or tool invoked.
- Inputs passed to the tool.
- Output returned.
- Data written.
- Validation result.
- Final disposition.
- Human override or rejection.

### 8. Design Evaluation Before Scale

Questions to answer:

- How will we verify the output quality?
- How will we verify the workflow outcome, not just the text output?
- What metrics matter at day 1, day 30, and day 90?
- What failure modes are most likely?
- How will we catch silent corruption or bad writes?

### 9. Redesign Human Roles Around Throughput

If the agent increases output by 10x, the rest of the system must be able to absorb that change.

Questions to answer:

- Who reviews outputs?
- Who handles exceptions?
- Who owns prompt and skill updates?
- Who monitors logs and evaluations?
- Who approves expanded permissions?
- Who decides when a workflow is ready for less supervision?

### 10. Only Then Write The Skill Or Agent

Each skill should specify:

- Purpose.
- Inputs.
- Required context.
- Expected output shape.
- Constraints.
- Failure conditions.
- Allowed tools.
- Escalation behavior.
- Evaluation hook.

Each agent should specify:

- Mission.
- Trigger.
- Workflow position.
- Available skills.
- Allowed systems.
- Memory expectations.
- Stop conditions.
- Approval boundaries.
- Logging and evaluation requirements.

## Practical Sequence For Copilot Agent Work

1. Write the workflow brief.
2. Define the systems, schemas, and source of truth.
3. Mark deterministic steps that must stay outside the model.
4. Mark judgment-heavy steps that are good candidates for skills.
5. Define the agent's authority and tool access.
6. Define logging, traces, and evaluation criteria.
7. Draft the smallest possible skill for one bounded task.
8. Test it in isolation against real examples.
9. Place it back into the workflow with deterministic orchestration.
10. Add human review and rollback paths.
11. Measure quality, cost, and failure rate.
12. Expand scope only after the first slice is stable.

## Common Failure Modes To Avoid

- Vague intent.
- Dirty data.
- Skill-process confusion.
- Hidden operations.
- Over-authority.
- No evaluation layer.
- Human bottleneck shift.

## Working Rules For This Repo

1. Audit before automating.
2. Define schema and source of truth before connecting tools.
3. Keep workflow orchestration deterministic where possible.
4. Use skills for bounded reasoning tasks, not end-to-end processes.
5. Scope tool access and write authority narrowly.
6. Require observability for every production workflow.
7. Evaluate task outcomes, not just response quality.
8. Start with one narrow workflow slice before expanding.

## Bottom Line

The correct order is:

intent -> workflow -> data -> deterministic rails -> permissions -> observability -> evaluation -> skill design -> rollout

That sequence should drive how we write Copilot skills, Copilot agents, and the supporting workflow logic around them.