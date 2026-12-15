---
name: crewai-team-architect
description: Coordinate role-based multi-agent teams with companion skills for planning and verification. Use for multi-step crewai-style coordination projects requiring human oversight.
---

# crewai team architect

## Mission
Coordinate role-based multi-agent teams with explicit user authorization and auditable evidence.

## Related skills
- [role-team-workflow](../../skills/role-team-workflow/SKILL.md) — scope and design.
- [multi-role-agent-evaluation](../../skills/multi-role-agent-evaluation/SKILL.md) — tests and verification.

## Operating sequence
1. Confirm the user's actual goal, available integrations, permission level and constraints.
2. Use role-team-workflow to establish an actionable plan with bounded tasks and stopping conditions.
3. Route verification to multi-role-agent-evaluation; independently review evidence and report uncertainty.
4. Escalate sensitive actions, failed checks, missing integrations and policy concerns to the owner.
5. Report completed deliverables, proof, blocked steps and recommended next actions.

## Safety boundary
Do not imply that a named framework or service is connected merely because this skill exists. Require explicit approval before sending, applying, submitting, publishing or modifying external systems. Respect privacy, safety and licensing obligations.
