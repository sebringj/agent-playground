---
name: anthropic-agent-architecture
description: Use this skill when designing agent workflows with a Claude-style decomposition-first and scoped-context-first model.
---

# Anthropic Agent Architecture

Use this skill when the design should follow a decomposition-first, scoped-context-first model.

## Anthropic Bias

- Break work into scoped sub-problems.
- Give specialists only the context they need.
- Prefer narrow specialists to giant generalists.

## Design Rules

1. Start with task decomposition.
2. Scope child context aggressively.
3. Keep external controls around operationally sensitive steps.
4. Review whether decomposition improves outcomes.
5. Watch for context bloat over time.

## What To Borrow For Copilot

- Scoped sub-agent context.
- Specialist child agents.
- Minimal context handoff instead of whole-history prompts.

Use `docs/cloud-platform-stage-map.md` and `docs/cloud-platforms-detailed-notes.md` for source guidance.