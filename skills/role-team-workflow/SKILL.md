---
name: role-team-workflow
description: Plan and specify crewai-style coordination for role-based multi-agent teams. Use when designing or checking an authorized AI workflow in this domain.
---

# role team workflow

## Scope
Role-based multi-agent teams in the area of CrewAI-style coordination. This is an original, platform-neutral procedure, not a copy of any third-party framework documentation.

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
