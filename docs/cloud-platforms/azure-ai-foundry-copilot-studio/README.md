# Azure AI Foundry And Copilot Studio

This folder covers the Azure-style approach to agent design.

## What It Is

Azure AI Foundry and Copilot Studio frame agents as managed components inside explicit business workflows. The system is strongest when the workflow, context passing, and review surfaces are made visible.

## Core Mental Model

- Workflow-first
- Governance-first
- Parent agent or orchestration layer owns the process
- Connected agents or specialists handle bounded work

## What To Borrow For This Repo

- Explicit workflow orchestration
- Structured context passing
- Clear parent-child boundaries
- Evaluation tied to business process completion

## Best Fit

Use this lens when the workflow is enterprise-oriented, review-heavy, and benefits from visible orchestration instead of hidden prompt logic.

## Sample Code

- `../../../examples/cloud-platforms/azure-ai-foundry-copilot-studio/connected-agents-flow.json`: Starter workflow payload showing an orchestrator, bounded specialists, explicit context, and approval gates.

## Related Docs

- `../../cloud-platforms-overview.md`
- `../../cloud-platform-stage-map.md`
- `../../cloud-platforms-detailed-notes.md`