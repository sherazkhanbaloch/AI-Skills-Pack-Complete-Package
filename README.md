# AI Skills Pack — Original AI Agents and Skills

**349 independently authored AI skills and agent workflows for ChatGPT, Claude, Muse AI and other assistants.**

Maintained and published by **[Muhammad Sheraz (@sherazkhanbaloch)](https://github.com/sherazkhanbaloch)**.

## Repository contents

- **246 skills** in [skills/](skills/)
- **103 coordinating agents** in [agents/](agents/)
- [Eight ecosystem management agents](ECOSYSTEM-AGENTS.md)
- [Previous specialist agents](SPECIALIST-AGENTS-CATALOG.md)
- [Agent directory](AGENT-DIRECTORY.md)
- [Installation guide](INSTALL.md)

## Quality infrastructure

- [Static validator](tools/validate_skills.py): checks skill names, metadata and local links.
- [Catalog generator](tools/build_catalog.py): builds a searchable JSON manifest.
- [GitHub Actions](.github/workflows/validate-skills.yml): validates on pushes and pull requests, runs smoke tests, and uploads a generated catalog artifact.
- [Smoke tests](tests/test_repository.py): checks basic catalog metadata integrity.

The validation workflow is newly added and has **not yet been observed passing in GitHub Actions**. It performs structural checks, not full security certification or runtime compatibility testing. A one-command cross-platform installer is not yet implemented.

## Quick start

```bash
git clone https://github.com/sherazkhanbaloch/AI-Skills-Pack-Complete-Package.git
cd AI-Skills-Pack-Complete-Package
python tools/validate_skills.py
python tools/build_catalog.py
```

Choose a `skills/<name>/SKILL.md` or `agents/<name>/SKILL.md` and import using the host platform's supported method. Cloning alone does not install skills.

## Provenance

The instructions are independently authored workflow templates based on broad subject categories in the supplied archive, not copies of third-party source files. Platform integrations, tool permissions and runtime behavior require separate verification.
