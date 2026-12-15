# Installing skills across AI agents

This collection is not a universal one-click installer. Each target platform may have its own skill metadata, loader, directory layout and permissions model.

1. Identify the relevant skill by its `SKILL.md` entrypoint.
2. Read prerequisites and references, and verify any scripts before executing.
3. Adapt a copy for your agent's skill format if its native format differs.
4. Grant minimal tool permissions; require approval for sensitive external actions.
5. Test representative inputs and outputs in an isolated environment before production use.

## Claude
Use the native Skills installation mechanism supported by your particular Claude environment. If YAML frontmatter is required, migrate skills missing it.

## ChatGPT
Use available Skills or plugin support. Where single-skill upload is required, package each compatible skill separately.

## Muse AI and other agents
Implement a directory-discovery and task-selection adapter. Load the chosen `SKILL.md` and referenced resources, then map platform-dependent tools and credentials.

**Status:** The source pack has been prepared separately; the complete files are not yet published to this repository.
