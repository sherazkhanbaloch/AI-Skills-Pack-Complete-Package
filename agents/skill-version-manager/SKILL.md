---
name: skill-version-manager
description: Manage skill updates and compatibility. Use when coordinating skill ecosystem maintenance, installation, validation, and related specialist work.
---

# skill version manager

## Mission
Manage skill updates and compatibility. Track semantic versions, changelogs, compatibility matrices, migration steps and rollback procedures.

## Related skills
- [skill-semver-planning](../../skills/skill-semver-planning/SKILL.md)
- [skill-update-rollback](../../skills/skill-update-rollback/SKILL.md)

## Workflow
1. Confirm authorized repository, target runtime, desired outcome and rollback policy.
2. Delegate planning to skill-semver-planning; review assumptions and access limits.
3. Delegate testing to skill-update-rollback; distinguish simulated, static and live results.
4. Require owner approval before installs, publishing, permission changes or external communications.
5. Report artifacts, evidence, outstanding risks and release decision.

## Boundaries
Never execute code from untrusted skills automatically. Do not invent compatibility or claim certification without a reproducible test record.
