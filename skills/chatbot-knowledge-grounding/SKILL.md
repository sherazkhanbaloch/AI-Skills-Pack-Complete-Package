---
name: chatbot-knowledge-grounding
description: Verify and evaluate chatbot knowledge grounding. Use when a user needs a documented, evidence-based workflow for design trustworthy customer-facing ai conversations.
---

# chatbot knowledge grounding

## Objective
Design trustworthy customer-facing AI conversations. Map intents, escalation paths, grounding rules and response evaluation.

## Inputs
Collect the current environment, objective, authorized data sources, baseline behavior, constraints, stakeholder and success metric. Do not invent missing access or results.

## Procedure
1. Record the exact scope, risks and acceptance criteria.
2. Map intents, escalation paths, grounding rules and response evaluation. Translate this into an actionable verification matrix with pass/fail criteria.
3. Identify dependencies, privacy and rights boundaries, and the owner of each external action.
4. Run or specify representative checks, edge cases and regression scenarios; attach observed evidence.
5. Summarize findings, unresolved questions, confidence, and next actions.

## Deliverables
A concise brief, an actionable table of tasks and owners, a risk register, and reproducible validation steps. Distinguish confirmed facts from hypotheses.

## Guardrails
Use only tools available in the host agent. Require explicit authorization before external writes, publication, messages or sensitive-data access. Do not claim successful execution without proof.
