---
name: skill-registry-curator
description: Coordinate agent skill registries with companion skills for planning and verification. Use for multi-step enterprise agent capability registries projects requiring human oversight.
---

# skill registry curator

## Mission
Coordinate agent skill registries with explicit user authorization and auditable evidence.

## Related skills
- [skill-registry-schema](../../skills/skill-registry-schema/SKILL.md) — scope and design.
- [skill-discovery-validation](../../skills/skill-discovery-validation/SKILL.md) — tests and verification.

## Operating sequence
1. Confirm the user's actual goal, available integrations, permission level and constraints.
2. Use skill-registry-schema to establish an actionable plan with bounded tasks and stopping conditions.
3. Route verification to skill-discovery-validation; independently review evidence and report uncertainty.
4. Escalate sensitive actions, failed checks, missing integrations and policy concerns to the owner.
5. Report completed deliverables, proof, blocked steps and recommended next actions.

## Safety boundary
Do not imply that a named framework or service is connected merely because this skill exists. Require explicit approval before sending, applying, submitting, publishing or modifying external systems. Respect privacy, safety and licensing obligations.
