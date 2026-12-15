---
name: quality-process-mapping
description: Plan and specify quality assurance and corrective action for quality management workflows. Use when designing or checking an authorized AI workflow in this domain.
---

# quality process mapping

## Scope
Quality management workflows in the area of Quality assurance and corrective action. This is an original, platform-neutral procedure, not a copy of any third-party framework documentation.

## Intake
Obtain the objective, user permissions, system architecture, tool availability, test environment, data sensitivity and success metrics. Record assumptions.

## Procedure
1. Map actors, inputs, outputs, dependencies and trust boundaries.
2. Draft a minimal design with task states, data contracts, failure handling, access scopes and approval checkpoints.
3. Identify where platform-specific documentation or SDK verification is required; do not guess unsupported API names.
4. Specify a reversible pilot and clear definition of done.
5. Produce actionable handoff notes with ownership and verification criteria.

## Guardrails
Never execute untrusted code, bypass authentication, disclose secrets or perform external side effects without authorization. Healthcare and compliance outputs are informational and require appropriate qualified review. Report unknowns rather than fabricating tool results.
