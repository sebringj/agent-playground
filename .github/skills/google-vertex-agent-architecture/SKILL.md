---
name: google-vertex-agent-architecture
description: Use this skill when designing agent workflows with a Google Vertex AI ADK interface-first hierarchy model.
---

# Google Vertex Agent Architecture

Use this skill when the design should follow a framework-first, interface-first model.

## Google Bias

- Parent-child handoffs are formal interfaces.
- Shared state is explicit.
- Hierarchy is a first-class development pattern.

## Design Rules

1. Define parent and child interfaces clearly.
2. Treat handoff as a contract.
3. Keep state outside conversational residue.
4. Validate both child output correctness and parent coordination.
5. Refine decomposition boundaries as the workflow matures.

## What To Borrow For Copilot

- Formal handoff contracts.
- Clear separation of responsibilities.
- Explicit state objects.

Use `docs/cloud-platform-stage-map.md` and `docs/cloud-platforms-detailed-notes.md` for source guidance.