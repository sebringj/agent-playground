# Nate Post-Build Follow-Up

This document covers the work that starts after an agent or skill is built. It is based on Nate's main warning: the dangerous failures show up after launch, when teams confuse a working demo with a stable operating system.

## Core Rule

Do not judge an agent by whether it looked impressive on day one. Judge it by whether it remains legible, accurate, and operationally useful on day 30 and beyond.

## What To Check Immediately After Build

Before broad rollout, verify:

- The workflow runs on explicit rails.
- Every write is inspectable.
- Every skill invocation is logged.
- Human review points are active.
- Permissions are constrained.
- Failure and escalation paths work.
- Evaluation metrics are being collected.

## Day 1 Review

- Did the system execute the intended workflow?
- Were any silent writes or side effects surprising?
- Did any step depend on hidden human cleanup?
- Did the agent exceed or misuse its authority?
- Did the outputs look plausible but fail the real task?

## Day 7 Review

- Are exception paths increasing?
- Is human correction rate higher than expected?
- Are people creating workarounds outside the system?
- Is the review burden acceptable?
- Are data records staying clean?

## Day 30 Review

- Is the agent still operating within the original intent?
- Has context usage drifted or bloated?
- Has the workflow become dependent on undocumented behavior?
- Are humans now overloaded by downstream review work?
- Are there duplicate, inconsistent, or low-trust records?
- Is the cost per correct task still acceptable?

## Ongoing Monthly Review

Review these areas continuously:

- Data integrity.
- Workflow drift.
- Review load.
- Authority creep.
- Evaluation quality.

## Signals That The Design Needs Rework

- People trust the chat response more than the underlying data.
- The system works only because humans silently patch the gaps.
- No one can explain what context the agent used.
- One skill has become a disguised end-to-end workflow.
- Permissions keep expanding to fix design mistakes.
- Outputs increased but operational quality decreased.

## Nate-Style Operating Rule

Audit before you automate, and audit again after you automate.