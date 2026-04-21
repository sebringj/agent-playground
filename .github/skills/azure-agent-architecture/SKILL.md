---
name: azure-agent-architecture
description: Use this skill when designing agent workflows with an Azure AI Foundry and Copilot Studio mental model.
---

# Azure Agent Architecture

Use this skill when the design should follow a workflow-first, governance-first model.

## Azure Bias

- Orchestrator first.
- Connected agents inside managed flows.
- Structured context passing.
- Strong governance and enterprise traceability.

## Design Rules

1. Model the business workflow explicitly.
2. Keep the parent agent responsible for orchestration.
3. Pass child agents structured task objects, not vague conversation history.
4. Tie evaluation to business process completion.
5. Treat observability as part of the design, not an afterthought.

## What To Borrow For Copilot

- Workflow discipline.
- Explicit context handoff.
- Managed specialist delegation.

Use `docs/cloud-platform-stage-map.md` and `docs/cloud-platforms-detailed-notes.md` for source guidance.