# AWS Bedrock AgentCore

This folder covers the AWS Bedrock AgentCore style of agent design.

## What It Is

AWS Bedrock AgentCore tends to frame multi-agent systems as a supervisor delegating to collaborators through explicit invocation patterns.

## Core Mental Model

- Supervisor-first
- Invocation-first
- Child agents behave like specialized collaborators or agent-tools
- Payloads and session state are explicit

## What To Borrow For This Repo

- Clean task contracts
- Structured payload passing
- Explicit delegation
- Auditable routing and collaborator boundaries

## Best Fit

Use this lens when the workflow benefits from code-first orchestration and clear supervisor-child task contracts.

## Sample Code

- `../../../examples/cloud-platforms/aws-bedrock-agentcore/supervisor-collaborator.py`: Starter Python sketch showing a supervisor routing structured payloads to specialist collaborators.

## Related Docs

- `../../cloud-platforms-overview.md`
- `../../cloud-platform-stage-map.md`
- `../../cloud-platforms-detailed-notes.md`