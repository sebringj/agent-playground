---
name: aws-bedrock-agent-architecture
description: Use this skill when designing agent workflows with an AWS Bedrock AgentCore supervisor and collaborator mental model.
---

# AWS Bedrock Agent Architecture

Use this skill when the design should follow a supervisor-first, invocation-first model.

## AWS Bias

- Supervisor routes work.
- Child agents behave like specialist collaborators.
- Payloads and session state matter.
- Delegation should be explicit and auditable.

## Design Rules

1. Define a clean task contract for the parent.
2. Treat child agents like specialist tools with bounded authority.
3. Pass structured payloads.
4. Keep routing logic explicit.
5. Evaluate the quality of delegated completion, not just text quality.

## What To Borrow For Copilot

- Explicit task payloads.
- Auditable delegation.
- Clear supervisor-child boundaries.

Use `docs/cloud-platform-stage-map.md` and `docs/cloud-platforms-detailed-notes.md` for source guidance.