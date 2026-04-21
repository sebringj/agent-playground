# Cloud Provider Agent Stage Map

This document maps the same agent-building stages across the major cloud platforms. The point is not that each platform changes the sequence. The point is that each platform emphasizes different parts of the same sequence.

## The Shared Stages

1. Intent.
2. Workflow.
3. Data.
4. Skill decomposition.
5. Deterministic rails.
6. Authority and tools.
7. Observability.
8. Evaluation.
9. Post-launch follow-up.

## Azure AI Foundry + Copilot Studio

- Intent: Define the business process and outcome clearly.
- Workflow: Model the flow explicitly with orchestration and connected agents.
- Data: Treat business systems and structured context as first-class.
- Skill decomposition: Use connected agents or bounded actions inside the wider flow.
- Deterministic rails: Keep the business workflow explicit and governed.
- Authority and tools: Use platform controls and workflow roles.
- Observability: Expect enterprise traceability and managed orchestration.
- Evaluation: Tie outcomes to business process completion.
- Post-launch: Focus on governed rollout, review, and operational trust.

## AWS Bedrock AgentCore

- Intent: Define the task contract for the supervisor.
- Workflow: Frame orchestration as routing among collaborators.
- Data: Pass structured payloads and session state.
- Skill decomposition: Treat specialists like agent-tools or collaborators.
- Deterministic rails: Keep routing and invocation logic explicit.
- Authority and tools: Scope each collaborator by function.
- Observability: Audit the invocation path and payload chain.
- Evaluation: Judge the quality of delegated completion.
- Post-launch: Watch supervisor routing quality and collaborator drift.

## Google Vertex AI With ADK

- Intent: Define the agent role in code-oriented terms.
- Workflow: Build hierarchy through formal handoff patterns.
- Data: Pass state as objects rather than conversational residue.
- Skill decomposition: Break work into clean child agent responsibilities.
- Deterministic rails: Keep interfaces and state transitions disciplined.
- Authority and tools: Assign capability by agent boundary.
- Observability: Instrument the hierarchy and handoff behavior.
- Evaluation: Validate the correctness of child outputs and parent coordination.
- Post-launch: Refine interfaces and decomposition boundaries.

## Anthropic Claude Managed Agents

- Intent: Start with the high-level task and decomposition logic.
- Workflow: Break the task into scoped sub-problems.
- Data: Pass only the context each specialist needs.
- Skill decomposition: Build narrow specialists rather than giant generalists.
- Deterministic rails: Add external control for anything operationally sensitive.
- Authority and tools: Keep child scope narrow and task-specific.
- Observability: Track how scoped delegation affects outcomes.
- Evaluation: Check whether decomposition produced better results.
- Post-launch: Watch for context bloat and uncontrolled expansion.

## OpenAI Swarm / Assistants

- Intent: Start with a minimal routing problem.
- Workflow: Keep handoffs simple.
- Data: Pass lightweight context variables.
- Skill decomposition: Move quickly from one narrow agent to another.
- Deterministic rails: Add them yourself because the platform model is light.
- Authority and tools: Keep capabilities slim by design.
- Observability: Build explicit tracing around the handoffs.
- Evaluation: Focus on whether the minimal handoff model is sufficient.
- Post-launch: Watch for complexity outgrowing the simple handoff pattern.

## Salesforce Agentforce

- Intent: Start from a CRM or service objective.
- Workflow: Anchor the flow in business process and record state.
- Data: Use business objects as the core context.
- Skill decomposition: Delegate within sales, service, or CRM-native tasks.
- Deterministic rails: Keep operational logic tied to business records.
- Authority and tools: Respect data and business-role boundaries.
- Observability: Review work through business process outcomes.
- Evaluation: Measure downstream CRM quality, not just agent text quality.
- Post-launch: Watch for record quality, operational fit, and user trust.

## NVIDIA Agent Platform

- Intent: Frame the system as production infrastructure.
- Workflow: Compose specialized services or components.
- Data: Treat runtime payloads and pipeline state seriously.
- Skill decomposition: Break the system by capability, performance, or modality.
- Deterministic rails: Engineer them as infrastructure.
- Authority and tools: Scope by service and runtime boundary.
- Observability: Treat tracing and performance as core system concerns.
- Evaluation: Measure throughput, correctness, and production behavior.
- Post-launch: Optimize reliability, performance, and scaling behavior.

## Design Guidance For This Repo

1. Use Azure's workflow discipline.
2. Use AWS and Google's explicit delegation contracts.
3. Use Anthropic's scoped-context principle.
4. Use Salesforce's source-of-truth grounding.
5. Use NVIDIA's production mindset for anything high-stakes.
6. Use OpenAI's lightweight handoff style only when the workflow is actually simple.