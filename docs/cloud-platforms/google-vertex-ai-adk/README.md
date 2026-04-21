# Google Vertex AI ADK

This folder covers the Google Vertex AI ADK style of agent design.

## What It Is

Google Vertex AI with ADK treats hierarchical agents as a development framework with explicit handoff contracts, clean interfaces, and structured state.

## Core Mental Model

- Framework-first
- Interface-first
- Parent-child handoffs are formal
- Shared state is explicit

## What To Borrow For This Repo

- Formal handoff contracts
- Parent and child role separation
- Explicit state objects
- Cleaner decomposition boundaries

## Best Fit

Use this lens when the workflow should be modeled like software interfaces rather than informal prompt chaining.

## Sample Code

- `../../../examples/cloud-platforms/google-vertex-ai-adk/adk-parent-child.py`: Starter parent-child handoff example with explicit state and output contracts.

## Related Docs

- `../../cloud-platforms-overview.md`
- `../../cloud-platform-stage-map.md`
- `../../cloud-platforms-detailed-notes.md`