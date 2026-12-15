---
name: azure-agent-integration-plan
description: Plan and specify microsoft azure ai services for azure-hosted ai agent solutions. Use when designing or checking an authorized AI workflow in this domain.
---

# azure agent integration plan

## Scope
Azure-hosted AI agent solutions in the area of Microsoft Azure AI services. This is an original, platform-neutral procedure, not a copy of any third-party framework documentation.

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
