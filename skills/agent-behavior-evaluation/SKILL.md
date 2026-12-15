---
name: agent-behavior-evaluation
description: Test and verify test and certify agent skills. Use when implementing reliable skill ecosystem tooling and controls.
---

# agent behavior evaluation

## Purpose
Test and certify agent skills. Check YAML metadata, discovery, dependency availability, approval gates and representative behavior tests.

## Inputs
Collect repository root, host platform, selected skill identifiers, permissions, dependencies, expected outputs and current version information. If tools are missing, state the limitation.

## Workflow
1. Inventory relevant files and document the supported installation or execution contract.
2. Check YAML metadata, discovery, dependency availability, approval gates and representative behavior tests.
3. Create positive, negative and edge-case checks; capture reproducible results and acceptance thresholds.
4. Apply least privilege, reject secrets and untrusted executable payloads, and require approval for external writes.
5. Return evidence, risks, compatibility status and next steps. Do not claim verification without actual tests.

## Output
Provide a checklist, configuration or test specification, observed results if available, and an explicit pass/fail/untested status.
