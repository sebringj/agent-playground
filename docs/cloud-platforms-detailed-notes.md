# Cloud Agent Platforms: Detailed Notes For Agent Design

This document expands the comparison into design-oriented notes. The focus is not feature completeness. The focus is how each platform thinks about multi-agent systems so we can borrow the right ideas for Copilot skills and agents.

## Common Pattern Across All Platforms

Most serious cloud agent systems converge on the same architecture:

1. A parent or supervisor agent owns the top-level task.
2. Specialist sub-agents handle bounded work.
3. Context is passed as structured state, not vague memory.
4. Tools and permissions are scoped per agent.
5. Evaluation and orchestration sit outside the agent's freeform reasoning.

## Provider Takeaways

### Azure AI Foundry + Copilot Studio

- Think orchestrator first, agent second.
- Use explicit flows, connected agents, and business-safe context passing.
- Borrow structured handoff and workflow discipline.

### AWS Bedrock AgentCore

- Think supervisor plus collaborators.
- Model child agents like explicit tools with payload contracts.
- Borrow auditable delegation and clear invocation boundaries.

### Google Vertex AI With ADK

- Think hierarchy as a formal development pattern.
- Treat handoff as an interface, not an improvised prompt.
- Borrow clean separation between parent and child roles.

### Anthropic Claude Managed Agents

- Think decomposition-first and scoped-context-first.
- Give specialists only the context they need.
- Borrow narrow specialists over giant generalist prompts.

### OpenAI Swarm / Assistants

- Think lightweight handoff and minimal state transfer.
- Keep simple workflows simple.
- Borrow the simplicity, but not at the expense of governance.

### Salesforce Agentforce

- Think business-record-first and CRM-process-first.
- Pull context from systems of record.
- Borrow grounding in real business objects and downstream outcomes.

### NVIDIA Agent Platform

- Think infrastructure-first and performance-first.
- Treat orchestration as production architecture.
- Borrow clean component boundaries for high-stakes systems.

## Cross-Platform Design Lessons

### Parent Agents Need Real Authority Boundaries

The parent should own routing, task breakdown, and approval boundaries. It should not be just a chat wrapper around a bigger prompt.

### Child Agents Need Narrow Missions

Specialist agents work best when their job is tightly scoped, their inputs are explicit, and their output contract is well defined.

### Context Passing Should Be Structured

The winning pattern is not “give the sub-agent the whole conversation.” The winning pattern is “pass the exact task object and only the supporting context required.”

### Workflow State Should Live Outside Freeform Chat

Production systems need structured state, logs, traces, permissions, and deterministic rails.

## Best Reference Models For Us

1. Azure for governed orchestration and explicit context passing.
2. Anthropic for scoped sub-agent context and decomposition.
3. AWS or Google for code-first parent-child delegation patterns.