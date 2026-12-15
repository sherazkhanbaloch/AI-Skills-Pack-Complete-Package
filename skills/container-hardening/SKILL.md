---
name: container-hardening
description: Review container security posture. Use for container hardening tasks requiring an evidence-based, repeatable workflow across AI agents.
---

# container hardening

## Intake
Inventory base images, users, network and build pipeline. Identify the deliverable, constraints, approved sources and tools before work begins.

## Execution
1. Define scope and acceptance criteria. Record unknowns explicitly.
2. Propose minimal images, nonroot execution, pinned dependencies and scanning.
3. Produce a practical deliverable with implementation details, owners, dependencies and a verification plan.
4. Verify runtime restrictions and secret handling.
5. Separate observed evidence, assumptions, and recommendations. If tools are unavailable, describe what remains unverified.

## Output contract
Return an executive summary, concrete artifacts or specifications, risk-ranked action items, and a validation checklist. Cite inspected sources when available.

## Safety and portability
Never execute unreviewed scripts, expose credentials, claim unverified completion, or change external systems without authorization. Adapt tool steps to the host AI agent's supported capabilities.
