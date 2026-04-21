# Anthropic Claude Managed Agents

This folder covers the Claude-style managed agent approach.

## What It Is

Anthropic's managed agent model emphasizes task decomposition, narrow specialists, and aggressively scoped context for sub-agents.

## Core Mental Model

- Decomposition-first
- Scoped-context-first
- Specialists get only the context they need
- Operationally sensitive controls should live outside freeform reasoning

## What To Borrow For This Repo

- Narrow specialist agents
- Reduced context handoff
- Strong task decomposition
- Avoiding giant generalist prompts

## Best Fit

Use this lens when the design benefits from specialist child agents with minimal shared context.

## Sample Code

- `../../../examples/cloud-platforms/anthropic-claude-managed-agents/scoped-delegation.py`: Starter example showing a parent agent handing reduced context to narrow specialists.

## Related Docs

- `../../cloud-platforms-overview.md`
- `../../cloud-platform-stage-map.md`
- `../../cloud-platforms-detailed-notes.md`