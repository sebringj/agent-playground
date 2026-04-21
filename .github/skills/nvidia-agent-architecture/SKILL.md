---
name: nvidia-agent-architecture
description: Use this skill when designing agent workflows as production infrastructure with specialized components and performance-sensitive orchestration.
---

# NVIDIA Agent Architecture

Use this skill when the system is high-stakes enough to treat orchestration like infrastructure.

## NVIDIA Bias

- Infrastructure first.
- Performance and runtime behavior matter.
- Specialized components should stay cleanly separated.

## Design Rules

1. Treat orchestration as production architecture.
2. Separate components by capability, performance, or modality.
3. Make tracing and runtime behavior first-class concerns.
4. Scope authority by service boundary.
5. Review production reliability, not only prompt quality.

## What To Borrow For Copilot

- Infrastructure mindset for high-stakes flows.
- Clean specialist boundaries.
- Early attention to observability and performance.

Use `docs/cloud-platform-stage-map.md` and `docs/cloud-platforms-detailed-notes.md` for source guidance.