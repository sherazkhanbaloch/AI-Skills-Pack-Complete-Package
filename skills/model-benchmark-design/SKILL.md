---
name: model-benchmark-design
description: Plan and design model benchmark design. Use when a user needs a documented, evidence-based workflow for compare ai model behavior against task requirements.
---

# model benchmark design

## Objective
Compare AI model behavior against task requirements. Use representative datasets, evidence rubrics and error analysis.

## Inputs
Collect the current environment, objective, authorized data sources, baseline behavior, constraints, stakeholder and success metric. Do not invent missing access or results.

## Procedure
1. Record the exact scope, risks and acceptance criteria.
2. Use representative datasets, evidence rubrics and error analysis. Translate this into an actionable design specification with decision points.
3. Identify dependencies, privacy and rights boundaries, and the owner of each external action.
4. Provide a staged rollout with a reversible pilot and measurable checkpoints.
5. Summarize findings, unresolved questions, confidence, and next actions.

## Deliverables
A concise brief, an actionable table of tasks and owners, a risk register, and reproducible validation steps. Distinguish confirmed facts from hypotheses.

## Guardrails
Use only tools available in the host agent. Require explicit authorization before external writes, publication, messages or sensitive-data access. Do not claim successful execution without proof.
