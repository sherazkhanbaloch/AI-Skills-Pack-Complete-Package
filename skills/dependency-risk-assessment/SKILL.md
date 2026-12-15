---
name: dependency-risk-assessment
description: Test and verify audit skills and dependencies for security risks. Use when implementing reliable skill ecosystem tooling and controls.
---

# dependency risk assessment

## Purpose
Audit skills and dependencies for security risks. Scan for exposed secrets, unsafe commands, malicious instruction patterns and unpinned dependencies.

## Inputs
Collect repository root, host platform, selected skill identifiers, permissions, dependencies, expected outputs and current version information. If tools are missing, state the limitation.

## Workflow
1. Inventory relevant files and document the supported installation or execution contract.
2. Scan for exposed secrets, unsafe commands, malicious instruction patterns and unpinned dependencies.
3. Create positive, negative and edge-case checks; capture reproducible results and acceptance thresholds.
4. Apply least privilege, reject secrets and untrusted executable payloads, and require approval for external writes.
5. Return evidence, risks, compatibility status and next steps. Do not claim verification without actual tests.

## Output
Provide a checklist, configuration or test specification, observed results if available, and an explicit pass/fail/untested status.
