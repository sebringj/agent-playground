# Cloud Agent Platforms: Fast Comparison

This document captures the gist of the main cloud agent platforms through one lens: how they support hierarchical workflows, sub-agents, context passing, and how close they feel to Copilot or Claude-style agent development.

## Short Version

If you want the closest match to structured Copilot-style orchestration, Azure AI Foundry plus Copilot Studio is the most mature fit.

If you want a code-first supervisor model with explicit sub-agent calls, AWS Bedrock AgentCore and Google Vertex AI ADK are strong options.

If you want the most Claude-like mental model, Anthropic Claude Managed Agents is the most direct conceptual match.

If you want the lightest-weight handoff model, OpenAI Swarm or Assistants is the simplest.

If you live inside CRM workflows, Salesforce Agentforce matters because it carries business context through the system naturally.

If you want infrastructure-heavy, code-first, GPU-oriented orchestration, NVIDIA Agent Platform is the more engineering-led option.

## Comparison Table

| Platform | Hierarchical Workflows / Sub-Agents | How Sub-Agents Are Called | How Context Is Passed | Similarity to Copilot / Claude | Best Fit |
| --- | --- | --- | --- | --- | --- |
| Azure AI Foundry + Copilot Studio | Yes, very mature | Orchestrator invokes connected agents or workflow nodes | JSON args, variables, workflow state, explicit context objects | Very close to Copilot Studio; familiar for structured enterprise flows | Enterprise orchestration, business workflows, governed automation |
| AWS Bedrock AgentCore | Yes, supervisor plus collaborator pattern | Supervisor calls child agents as tools or via sub-agent invocation | Task payloads, session IDs, structured JSON inputs | Feels close to Claude tool-calling and multi-step delegation | Code-first agent systems with explicit orchestration |
| Google Vertex AI with ADK | Yes, hierarchical agent design is a first-class pattern | Parent agent delegates through ADK handoffs | Explicit arguments, state objects, controlled delegation | Similar in spirit to Copilot and Claude, but cleaner as a dev kit abstraction | Teams wanting code-driven hierarchy with Google infra |
| Anthropic Claude Managed Agents | Yes, team and sub-agent model | Main agent spawns scoped specialists | Scoped context windows, task-specific context handoff | Most Claude-native model on this list | Claude-first agent teams and research-style orchestration |
| OpenAI Swarm / Assistants | Yes, but lightweight | Agent returns a handoff or transfers control | Context variables and lightweight shared state | Simple and intuitive, less enterprise-structured | Fast prototypes, small multi-agent systems |
| Salesforce Agentforce | Yes, especially inside CRM-native flows | Atlas and platform orchestration delegate work across agents | CRM records and business context flow through the platform | Similar to Copilot in business workflow feel, but Salesforce-native | Sales, service, and CRM workflows |
| NVIDIA Agent Platform | Yes, through blueprints and toolkit composition | Orchestrator calls specialized services or sub-agents | Structured runtime context, service payloads, GPU-oriented pipelines | More code-first and infra-centric than Copilot-like | High-performance enterprise AI systems and custom stacks |

## What This Means For Our Copilot Work

The important pattern is consistent across all of them:

- A parent agent should own the workflow.
- Child agents should have narrowly scoped responsibilities.
- Context should be passed explicitly, not implied.
- Shared state should be structured.
- Permissions and evaluation should live outside freeform prompts.

That means our Copilot skills and agents should be designed more like orchestrated systems than smart chat prompts.