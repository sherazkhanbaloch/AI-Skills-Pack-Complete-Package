# Complete AI Skills Pack — Installation Guide

**Maintainer:** Muhammad Sheraz ([@sherazkhanbaloch](https://github.com/sherazkhanbaloch)).

## 1. Download

```bash
git clone https://github.com/sherazkhanbaloch/AI-Skills-Pack-Complete-Package.git
cd AI-Skills-Pack-Complete-Package
```

Or choose **Code → Download ZIP** on GitHub. **Important:** The complete skills source has not yet been uploaded to this repository, so cloning it currently downloads only published documentation. The prepared full archive is available separately.

## 2. Find a skill

After the full pack is imported, browse `SKILLS-CATALOG.md` or `skills-catalog.json`. Each skill should have a `SKILL.md` entrypoint, potentially alongside `scripts/`, `references/`, and `assets/`. Read its requirements and check references before installing.

macOS/Linux: `find . -name SKILL.md -type f`

Windows PowerShell: `Get-ChildItem -Recurse -Filter SKILL.md`

## 3. Claude / Claude Code

Use the Skills import workflow supported by your Claude product. For Claude Code setups supporting project skills under `.claude/skills/`, copy a **selected compatible skill directory** there:

```bash
mkdir -p /path/to/project/.claude/skills
cp -R /path/to/pack/SELECTED-SKILL /path/to/project/.claude/skills/
```

Replace the paths. Validate metadata, references and dependencies; then test skill discovery.

## 4. ChatGPT

Use the Skills or plugin import capability available in your ChatGPT environment. Import a validated individual skill package when supported. A repository URL alone does not install it, and some configurations may not support custom skill uploads.

## 5. Muse AI

A Muse AI runtime needs a compatible loader or adapter. Index `SKILL.md` files; select relevant skills per task; load references on demand; map tool dependencies; require permission for external actions; and test in isolation. Do not assume a native Muse AI installation path without verifying the runtime.

## 6. Other agents

For Codex, Cursor, IDE agents and custom frameworks, consult the target platform's current skills or rules documentation. Translate only selected skills when native `SKILL.md` support is unavailable, preserving attribution and resources.

## 7. Validate before use

- Confirm supported metadata and referenced files.
- Inspect scripts and external dependencies.
- Scan for secrets and sensitive data.
- Verify license and redistribution permissions.
- Grant minimum permissions; require approval for external actions.
- Run a representative task and verify output.

## 8. Update

```bash
git pull --ff-only
```

Review changes before updating production agents.

## 9. Troubleshooting

**Not discovered:** Check skill directory, metadata and platform-specific installation location.

**Missing resources:** Copy the whole selected directory, not just `SKILL.md`.

**Script failure:** Check runtime, dependencies, permissions and paths.

**Tool unavailable:** Connect the necessary integration or adapt the workflow.

**Licensing:** Repository maintenance by Muhammad Sheraz does not transfer third-party authorship.
