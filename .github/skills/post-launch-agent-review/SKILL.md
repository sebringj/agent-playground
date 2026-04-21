---
name: post-launch-agent-review
description: Use this skill after an agent or skill is built to review data quality, workflow drift, authority creep, review burden, and evaluation quality.
---

# Post-Launch Agent Review

Use this skill when reviewing whether a shipped agent is still trustworthy after launch.

## Review Cadence

Check the system at:

1. Day 1.
2. Day 7.
3. Day 30.
4. Ongoing monthly review.

## Review Areas

- Data integrity.
- Workflow drift.
- Review load.
- Authority creep.
- Evaluation quality.

## Warning Signals

- The chat output is trusted more than the underlying data.
- Humans are silently patching gaps.
- No one can explain what context was used.
- One skill is doing end-to-end orchestration work.
- Permissions keep expanding to compensate for design problems.

## Output Format

Return:

1. `Operational status`: stable, drifting, or unsafe.
2. `Observed risks`.
3. `Evidence needed`.
4. `Recommended refactors`.
5. `Next review checkpoint`.

Use `docs/nate-post-build-follow-up.md` as the source document.