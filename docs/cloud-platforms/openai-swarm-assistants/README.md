# OpenAI Swarm And Assistants

This folder covers the lightweight OpenAI-style handoff approach.

## What It Is

OpenAI Swarm and Assistants are useful references for simple multi-agent routing where context is passed as lightweight state and handoffs are intentionally minimal.

## Core Mental Model

- Handoff-first
- Lightweight-state-first
- Minimal routing layer
- Deterministic rails often need to be added externally

## What To Borrow For This Repo

- Simple handoff patterns
- Small state objects
- Clean routing boundaries for simple workflows

## Best Fit

Use this lens when the workflow is truly simple and does not need heavy orchestration or governance.

## Sample Code

- `../../../examples/cloud-platforms/openai-swarm-assistants/handoff-pattern.py`: Starter example showing a lightweight handoff with small shared state.

## Related Docs

- `../../cloud-platforms-overview.md`
- `../../cloud-platform-stage-map.md`
- `../../cloud-platforms-detailed-notes.md`