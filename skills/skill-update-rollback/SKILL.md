---
name: skill-update-rollback
description: Test and verify manage skill updates and compatibility. Use when implementing reliable skill ecosystem tooling and controls.
---

# skill update rollback

## Purpose
Manage skill updates and compatibility. Track semantic versions, changelogs, compatibility matrices, migration steps and rollback procedures.

## Inputs
Collect repository root, host platform, selected skill identifiers, permissions, dependencies, expected outputs and current version information. If tools are missing, state the limitation.

## Workflow
1. Inventory relevant files and document the supported installation or execution contract.
2. Track semantic versions, changelogs, compatibility matrices, migration steps and rollback procedures.
3. Create positive, negative and edge-case checks; capture reproducible results and acceptance thresholds.
4. Apply least privilege, reject secrets and untrusted executable payloads, and require approval for external writes.
5. Return evidence, risks, compatibility status and next steps. Do not claim verification without actual tests.

## Output
Provide a checklist, configuration or test specification, observed results if available, and an explicit pass/fail/untested status.
