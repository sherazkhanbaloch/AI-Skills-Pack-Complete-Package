---
name: ai-output-policy-testing
description: Verify and evaluate ai output policy testing. Use when a user needs a documented, evidence-based workflow for review ai workflows for misuse and safety failures.
---

# ai output policy testing

## Objective
Review AI workflows for misuse and safety failures. Model misuse, controls, refusal behavior and escalation.

## Inputs
Collect the current environment, objective, authorized data sources, baseline behavior, constraints, stakeholder and success metric. Do not invent missing access or results.

## Procedure
1. Record the exact scope, risks and acceptance criteria.
2. Model misuse, controls, refusal behavior and escalation. Translate this into an actionable verification matrix with pass/fail criteria.
3. Identify dependencies, privacy and rights boundaries, and the owner of each external action.
4. Run or specify representative checks, edge cases and regression scenarios; attach observed evidence.
5. Summarize findings, unresolved questions, confidence, and next actions.

## Deliverables
A concise brief, an actionable table of tasks and owners, a risk register, and reproducible validation steps. Distinguish confirmed facts from hypotheses.

## Guardrails
Use only tools available in the host agent. Require explicit authorization before external writes, publication, messages or sensitive-data access. Do not claim successful execution without proof.
