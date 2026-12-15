---
name: api-contract-design
description: Design reliable API contracts. Use when an AI assistant is asked to design reliable api contracts for a real project, and needs a repeatable, evidence-based workflow.
---

# api contract design

## Inputs
Collect the objective, target audience or system, available source material, constraints, deadline and success criteria. Ask for missing inputs only when they prevent a reliable result.

## Workflow
1. Define scope and record assumptions before making changes.
2. Define resources, request and response shapes, auth, pagination, idempotency and errors before implementation.
3. Validate findings against supplied materials or authorized tools; mark unverified assertions.
4. Review privacy, permissions, accessibility and applicable rights before any external action.
5. Deliver OpenAPI-style endpoint inventory and contract tests.

## Quality gate
Check that outputs are actionable, evidence-linked where possible, reproducible, and clearly distinguish verified findings from recommendations. Do not claim to have executed a tool, contacted a person, or changed a system unless verified.

## Portability
Use the agent's supported tools and file conventions; never assume a particular provider integration exists. Require explicit authorization before publishing, sending messages or changing live systems.
