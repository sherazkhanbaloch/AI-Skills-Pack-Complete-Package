---
name: incident-response-playbook
description: Coordinate service incident response. Use when a user requests incident response playbook with reproducible outputs and explicit verification.
---

# incident response playbook

## Required inputs
Identify the goal, environment, authoritative sources, constraints, access permissions and success criteria. Ask for missing critical facts before performing consequential operations.

## Workflow
1. Establish scope and an evidence ledger. Label assumptions separately.
2. Set severity, incident roles, communication cadence, mitigation and rollback gates.
3. Produce a concrete deliverable: a specification, checklist, test matrix or implementation plan appropriate to the task.
4. Capture timeline, recovery evidence and postmortem actions.
5. Document gaps, risks, responsible owners and reproducible acceptance tests.

## Quality requirements
Do not invent measurements, citations, executed commands or external results. Cite inspected sources. Use least-privilege access and require explicit approval before sending, publishing, purchasing or changing live systems.

## Cross-agent adaptation
Use only integrations actually supported by Muse AI, Claude, ChatGPT or the chosen host. When tools are absent, return a manual plan rather than implying execution.
