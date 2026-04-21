# Agent Design Plan

## Goal

Create a small set of working documents that turns Nate's ideas into a repeatable method for designing skills and agents, then maps the same stages onto the major cloud agent platforms.

## Why This Needs To Be Split

One document is not enough because there are three different jobs to do:

1. Gate whether something should become a skill or agent at all.
2. Explain how different cloud platforms think about each design stage.
3. Define the follow-up work after launch so the team does not confuse a day-one demo with a stable system.

## Planned Documents

### 1. Skills As Agents Checklist

Purpose:

- Decide whether a workflow slice is ready for a skill.
- Decide whether multiple skills should remain under one orchestrating agent.
- Prevent prompt-first design.

Core ideas to encode:

- Clarity of intent.
- Workflow mapping.
- Data readiness.
- Deterministic rails.
- Permission boundaries.
- Evaluation before rollout.

### 2. Cloud Provider Stage Map

Purpose:

- Show how Azure, AWS, Google, Anthropic, OpenAI, Salesforce, and NVIDIA tend to think at each stage of agent design.
- Help us borrow platform patterns without copying vendor assumptions blindly.

Core idea to encode:

- The stages stay the same, but each platform emphasizes different control points.

### 3. Nate Follow-Up After Build

Purpose:

- Operationalize Nate's warning that the real test happens after launch.
- Define the review work for day 1, day 7, day 30, and later.

Core ideas to encode:

- Observability.
- Data quality.
- Human review load.
- Workflow drift.
- Permission creep.
- Evaluation against real outcomes.

## Document Relationship

The intended order of use is:

1. Use the checklist before creating a skill or agent.
2. Use the cloud stage map when choosing how to structure the implementation.
3. Use the follow-up document after rollout to prove the system is holding up.

## Desired Outcome

These docs should become the base material for future Copilot skills, agents, and orchestration rules in this repo.