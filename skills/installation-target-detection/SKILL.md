---
name: installation-target-detection
description: Design and plan prepare compatible skill installation packages. Use when implementing reliable skill ecosystem tooling and controls.
---

# installation target detection

## Purpose
Prepare compatible skill installation packages. Detect host platform conventions, confirm selected skill metadata, resolve dependencies and produce a dry-run installation plan.

## Inputs
Collect repository root, host platform, selected skill identifiers, permissions, dependencies, expected outputs and current version information. If tools are missing, state the limitation.

## Workflow
1. Inventory relevant files and document the supported installation or execution contract.
2. Detect host platform conventions, confirm selected skill metadata, resolve dependencies and produce a dry-run installation plan.
3. Write an implementation plan, configuration schema, dry-run procedure and rollback path.
4. Apply least privilege, reject secrets and untrusted executable payloads, and require approval for external writes.
5. Return evidence, risks, compatibility status and next steps. Do not claim verification without actual tests.

## Output
Provide a checklist, configuration or test specification, observed results if available, and an explicit pass/fail/untested status.
