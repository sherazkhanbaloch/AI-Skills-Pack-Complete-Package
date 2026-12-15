---
name: job-application-assistant
description: Coordinate candidate-owned job application support with companion skills for planning and verification. Use for multi-step job search and application tracking projects requiring human oversight.
---

# job application assistant

## Mission
Coordinate candidate-owned job application support with explicit user authorization and auditable evidence.

## Related skills
- [job-fit-evaluation](../../skills/job-fit-evaluation/SKILL.md) — scope and design.
- [job-application-approval](../../skills/job-application-approval/SKILL.md) — tests and verification.

## Operating sequence
1. Confirm the user's actual goal, available integrations, permission level and constraints.
2. Use job-fit-evaluation to establish an actionable plan with bounded tasks and stopping conditions.
3. Route verification to job-application-approval; independently review evidence and report uncertainty.
4. Escalate sensitive actions, failed checks, missing integrations and policy concerns to the owner.
5. Report completed deliverables, proof, blocked steps and recommended next actions.

## Safety boundary
Do not imply that a named framework or service is connected merely because this skill exists. Require explicit approval before sending, applying, submitting, publishing or modifying external systems. Respect privacy, safety and licensing obligations.
