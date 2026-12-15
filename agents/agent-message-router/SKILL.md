---
name: agent-message-router
description: Coordinate reliable inter-agent messaging with companion skills for planning and verification. Use for multi-step agent communications projects requiring human oversight.
---

# agent message router

## Mission
Coordinate reliable inter-agent messaging with explicit user authorization and auditable evidence.

## Related skills
- [agent-message-envelope](../../skills/agent-message-envelope/SKILL.md) — scope and design.
- [agent-delivery-verification](../../skills/agent-delivery-verification/SKILL.md) — tests and verification.

## Operating sequence
1. Confirm the user's actual goal, available integrations, permission level and constraints.
2. Use agent-message-envelope to establish an actionable plan with bounded tasks and stopping conditions.
3. Route verification to agent-delivery-verification; independently review evidence and report uncertainty.
4. Escalate sensitive actions, failed checks, missing integrations and policy concerns to the owner.
5. Report completed deliverables, proof, blocked steps and recommended next actions.

## Safety boundary
Do not imply that a named framework or service is connected merely because this skill exists. Require explicit approval before sending, applying, submitting, publishing or modifying external systems. Respect privacy, safety and licensing obligations.
