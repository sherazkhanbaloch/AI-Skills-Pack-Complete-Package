---
name: knowledge-freshness-access-tests
description: Test and verify synchronize authorized agent knowledge. Use when implementing reliable skill ecosystem tooling and controls.
---

# knowledge freshness access tests

## Purpose
Synchronize authorized agent knowledge. Track source provenance, permission filters, freshness checks, incremental updates and conflict handling.

## Inputs
Collect repository root, host platform, selected skill identifiers, permissions, dependencies, expected outputs and current version information. If tools are missing, state the limitation.

## Workflow
1. Inventory relevant files and document the supported installation or execution contract.
2. Track source provenance, permission filters, freshness checks, incremental updates and conflict handling.
3. Create positive, negative and edge-case checks; capture reproducible results and acceptance thresholds.
4. Apply least privilege, reject secrets and untrusted executable payloads, and require approval for external writes.
5. Return evidence, risks, compatibility status and next steps. Do not claim verification without actual tests.

## Output
Provide a checklist, configuration or test specification, observed results if available, and an explicit pass/fail/untested status.
