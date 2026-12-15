---
name: postgres-query-tuning
description: Diagnose PostgreSQL query performance. Use when a user requests postgres query tuning with reproducible outputs and explicit verification.
---

# postgres query tuning

## Required inputs
Identify the goal, environment, authoritative sources, constraints, access permissions and success criteria. Ask for missing critical facts before performing consequential operations.

## Workflow
1. Establish scope and an evidence ledger. Label assumptions separately.
2. Collect safe EXPLAIN plans, indexes, table statistics and query patterns.
3. Produce a concrete deliverable: a specification, checklist, test matrix or implementation plan appropriate to the task.
4. Benchmark before and after with production-safe limits.
5. Document gaps, risks, responsible owners and reproducible acceptance tests.

## Quality requirements
Do not invent measurements, citations, executed commands or external results. Cite inspected sources. Use least-privilege access and require explicit approval before sending, publishing, purchasing or changing live systems.

## Cross-agent adaptation
Use only integrations actually supported by Muse AI, Claude, ChatGPT or the chosen host. When tools are absent, return a manual plan rather than implying execution.
