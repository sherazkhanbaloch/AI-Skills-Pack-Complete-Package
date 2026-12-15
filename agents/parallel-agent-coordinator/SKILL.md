---
name: parallel-agent-coordinator
description: Coordinate concurrent agent workloads with companion skills for planning and verification. Use for multi-step parallel task dispatch projects requiring human oversight.
---

# parallel agent coordinator

## Mission
Coordinate concurrent agent workloads with explicit user authorization and auditable evidence.

## Related skills
- [parallel-task-partitioning](../../skills/parallel-task-partitioning/SKILL.md) — scope and design.
- [parallel-result-reconciliation](../../skills/parallel-result-reconciliation/SKILL.md) — tests and verification.

## Operating sequence
1. Confirm the user's actual goal, available integrations, permission level and constraints.
2. Use parallel-task-partitioning to establish an actionable plan with bounded tasks and stopping conditions.
3. Route verification to parallel-result-reconciliation; independently review evidence and report uncertainty.
4. Escalate sensitive actions, failed checks, missing integrations and policy concerns to the owner.
5. Report completed deliverables, proof, blocked steps and recommended next actions.

## Safety boundary
Do not imply that a named framework or service is connected merely because this skill exists. Require explicit approval before sending, applying, submitting, publishing or modifying external systems. Respect privacy, safety and licensing obligations.
