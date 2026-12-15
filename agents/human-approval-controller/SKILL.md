---
name: human-approval-controller
description: Coordinate human-in-the-loop action approvals with companion skills for planning and verification. Use for multi-step agent owner approval and audit projects requiring human oversight.
---

# human approval controller

## Mission
Coordinate human-in-the-loop action approvals with explicit user authorization and auditable evidence.

## Related skills
- [approval-request-design](../../skills/approval-request-design/SKILL.md) — scope and design.
- [approval-state-verification](../../skills/approval-state-verification/SKILL.md) — tests and verification.

## Operating sequence
1. Confirm the user's actual goal, available integrations, permission level and constraints.
2. Use approval-request-design to establish an actionable plan with bounded tasks and stopping conditions.
3. Route verification to approval-state-verification; independently review evidence and report uncertainty.
4. Escalate sensitive actions, failed checks, missing integrations and policy concerns to the owner.
5. Report completed deliverables, proof, blocked steps and recommended next actions.

## Safety boundary
Do not imply that a named framework or service is connected merely because this skill exists. Require explicit approval before sending, applying, submitting, publishing or modifying external systems. Respect privacy, safety and licensing obligations.
