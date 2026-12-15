---
name: agent-quality-regression
description: Test and verify measure and optimize agent performance. Use when implementing reliable skill ecosystem tooling and controls.
---

# agent quality regression

## Purpose
Measure and optimize agent performance. Profile latency, token cost, tool reliability and accuracy without sacrificing safety.

## Inputs
Collect repository root, host platform, selected skill identifiers, permissions, dependencies, expected outputs and current version information. If tools are missing, state the limitation.

## Workflow
1. Inventory relevant files and document the supported installation or execution contract.
2. Profile latency, token cost, tool reliability and accuracy without sacrificing safety.
3. Create positive, negative and edge-case checks; capture reproducible results and acceptance thresholds.
4. Apply least privilege, reject secrets and untrusted executable payloads, and require approval for external writes.
5. Return evidence, risks, compatibility status and next steps. Do not claim verification without actual tests.

## Output
Provide a checklist, configuration or test specification, observed results if available, and an explicit pass/fail/untested status.
