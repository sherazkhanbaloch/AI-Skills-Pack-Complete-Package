---
name: capability-permission-audit
description: Evaluate and verify agent capability extensions for manage agent capabilities and permissions. Use when designing or checking an authorized AI workflow in this domain.
---

# capability permission audit

## Scope
Manage agent capabilities and permissions in the area of Agent capability extensions. This is an original, platform-neutral procedure, not a copy of any third-party framework documentation.

## Intake
Obtain the objective, user permissions, system architecture, tool availability, test environment, data sensitivity and success metrics. Record assumptions.

## Procedure
1. Map actors, inputs, outputs, dependencies and trust boundaries.
2. Define a representative test matrix covering success, missing data, failures, duplicate actions, unauthorized access and recovery.
3. Identify where platform-specific documentation or SDK verification is required; do not guess unsupported API names.
4. Record evidence, expected versus observed results, remaining risks and rollback triggers.
5. Produce actionable handoff notes with ownership and verification criteria.

## Guardrails
Never execute untrusted code, bypass authentication, disclose secrets or perform external side effects without authorization. Healthcare and compliance outputs are informational and require appropriate qualified review. Report unknowns rather than fabricating tool results.
