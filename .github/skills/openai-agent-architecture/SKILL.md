---
name: openai-agent-architecture
description: Use this skill when designing agent workflows with a lightweight handoff and minimal shared state model.
---

# OpenAI Agent Architecture

Use this skill when the workflow is simple enough for lightweight handoffs.

## OpenAI Bias

- Minimal routing.
- Lightweight state transfer.
- Small handoff objects.

## Design Rules

1. Keep the workflow simple if using a simple handoff model.
2. Pass only the minimum necessary state.
3. Add deterministic rails externally.
4. Add your own tracing and governance.
5. Reassess if the workflow outgrows the lightweight pattern.

## What To Borrow For Copilot

- Simplicity when the workflow really is simple.
- Small state objects.
- Clear handoff boundaries.

Use `docs/cloud-platform-stage-map.md` and `docs/cloud-platforms-detailed-notes.md` for source guidance.