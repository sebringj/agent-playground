# NVIDIA Agent Platform

This folder covers the NVIDIA infrastructure-first agent approach.

## What It Is

NVIDIA Agent Platform is a useful reference when agents are being treated as production infrastructure with specialized components, runtime concerns, and performance-sensitive orchestration.

## Core Mental Model

- Infrastructure-first
- Performance-first
- Specialized components stay cleanly separated
- Observability and runtime behavior are part of the architecture

## What To Borrow For This Repo

- Infrastructure mindset for high-stakes systems
- Clear specialist boundaries
- Early attention to tracing, runtime behavior, and reliability

## Best Fit

Use this lens when the workflow is high-stakes enough that orchestration should be treated like production architecture, not prompt assembly.

## Sample Code

- `../../../examples/cloud-platforms/nvidia-agent-platform/orchestrator-pipeline.yaml`: Starter infrastructure-oriented pipeline showing specialized components and runtime checks.

## Related Docs

- `../../cloud-platforms-overview.md`
- `../../cloud-platform-stage-map.md`
- `../../cloud-platforms-detailed-notes.md`