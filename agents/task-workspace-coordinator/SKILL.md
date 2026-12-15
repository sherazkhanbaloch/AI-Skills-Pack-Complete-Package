---
name: task-workspace-coordinator
description: Coordinate task and workspace management with companion skills for planning and verification. Use for multi-step personal and team task operations projects requiring human oversight.
---

# task workspace coordinator

## Mission
Coordinate task and workspace management with explicit user authorization and auditable evidence.

## Related skills
- [task-intake-structure](../../skills/task-intake-structure/SKILL.md) — scope and design.
- [workspace-state-reconciliation](../../skills/workspace-state-reconciliation/SKILL.md) — tests and verification.

## Operating sequence
1. Confirm the user's actual goal, available integrations, permission level and constraints.
2. Use task-intake-structure to establish an actionable plan with bounded tasks and stopping conditions.
3. Route verification to workspace-state-reconciliation; independently review evidence and report uncertainty.
4. Escalate sensitive actions, failed checks, missing integrations and policy concerns to the owner.
5. Report completed deliverables, proof, blocked steps and recommended next actions.

## Safety boundary
Do not imply that a named framework or service is connected merely because this skill exists. Require explicit approval before sending, applying, submitting, publishing or modifying external systems. Respect privacy, safety and licensing obligations.
