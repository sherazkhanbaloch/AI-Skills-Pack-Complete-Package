# AI skills ecosystem operations

Eight original operations agents, each with two supporting skills. They do not automatically install tools or grant permissions.

- [Agent installer manager](agents/agent-installer-manager/SKILL.md) — [installation target detection](skills/installation-target-detection/SKILL.md), [package validation](skills/installation-package-validation/SKILL.md)
- [Agent certification manager](agents/agent-certification-manager/SKILL.md) — [conformance testing](skills/skill-conformance-testing/SKILL.md), [behavior evaluation](skills/agent-behavior-evaluation/SKILL.md)
- [Agent security auditor](agents/agent-security-dependency-auditor/SKILL.md) — [static review](skills/skill-security-static-review/SKILL.md), [dependency risk](skills/dependency-risk-assessment/SKILL.md)
- [Skill version manager](agents/skill-version-manager/SKILL.md) — [semantic versioning](skills/skill-semver-planning/SKILL.md), [rollback](skills/skill-update-rollback/SKILL.md)
- [Agent workflow builder](agents/agent-workflow-builder/SKILL.md) — [workflow DAG](skills/workflow-dag-design/SKILL.md), [checkpoint recovery](skills/workflow-checkpoint-recovery/SKILL.md)
- [Agent marketplace curator](agents/agent-marketplace-curator/SKILL.md) — [catalog metadata](skills/skill-catalog-metadata/SKILL.md), [discovery ranking](skills/skill-discovery-ranking/SKILL.md)
- [Agent performance optimizer](agents/agent-performance-optimizer/SKILL.md) — [latency/cost profiling](skills/agent-latency-cost-profiling/SKILL.md), [quality regression](skills/agent-quality-regression/SKILL.md)
- [Knowledge sync manager](agents/knowledge-sync-manager/SKILL.md) — [source sync design](skills/knowledge-source-sync-design/SKILL.md), [freshness/access tests](skills/knowledge-freshness-access-tests/SKILL.md)

## Executable infrastructure

- [Catalog generator](tools/build_catalog.py) creates a local JSON manifest of discovered skills and agents.
- [Repository validator](tools/validate_skills.py) checks folder names, metadata and local links.
- [CI checks](.github/workflows/validate-skills.yml) run validation and smoke tests on pushes and pull requests.
- [Example tests](tests/test_repository.py) check metadata.

**Status:** The cross-platform installer, live compatibility certification, comprehensive security scanning, update automation and performance benchmarking are planned workflows, not completed integrations. The GitHub Actions run has not yet been verified.
