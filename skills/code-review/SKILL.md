---
name: code-review
description: Review code changes for correctness. Use when an AI assistant is asked to review code changes for correctness for a real project, and needs a repeatable, evidence-based workflow.
---

# code review

## Inputs
Collect the objective, target audience or system, available source material, constraints, deadline and success criteria. Ask for missing inputs only when they prevent a reliable result.

## Workflow
1. Define scope and record assumptions before making changes.
2. Trace intended behavior through changed files; inspect tests, error handling, dependencies and security assumptions.
3. Validate findings against supplied materials or authorized tools; mark unverified assertions.
4. Review privacy, permissions, accessibility and applicable rights before any external action.
5. Deliver findings ranked by severity with file references and minimal fixes.

## Quality gate
Check that outputs are actionable, evidence-linked where possible, reproducible, and clearly distinguish verified findings from recommendations. Do not claim to have executed a tool, contacted a person, or changed a system unless verified.

## Portability
Use the agent's supported tools and file conventions; never assume a particular provider integration exists. Require explicit authorization before publishing, sending messages or changing live systems.
