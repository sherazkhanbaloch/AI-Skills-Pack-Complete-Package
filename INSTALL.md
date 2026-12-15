# Installation — Muse AI, Claude, ChatGPT and other agents

## Get the repository

```bash
git clone https://github.com/sherazkhanbaloch/AI-Skills-Pack-Complete-Package.git
cd AI-Skills-Pack-Complete-Package
```

## Select a skill or agent

Browse [ORIGINAL-CATALOG.md](ORIGINAL-CATALOG.md). Every original skill lives at `skills/<name>/SKILL.md`; every coordinating agent lives at `agents/<name>/SKILL.md`. Copy **only the chosen directory** into the destination platform's supported skills directory or import interface.

## Claude Code

In configurations supporting project skills under `.claude/skills/`, run from the repository root:

```bash
mkdir -p /path/to/project/.claude/skills
cp -R skills/seo-site-audit /path/to/project/.claude/skills/
```

Replace the example project path and selected skill. For other Claude products, follow their supported skill import interface.

## ChatGPT

Where custom skill upload is supported, package a single selected skill folder and import through the available Skills or plugin interface. Availability varies by environment. A repository link is not an automatic installer.

## Muse AI

Muse AI needs a runtime-specific skill loader. Configure it to index `skills/*/SKILL.md` and `agents/*/SKILL.md`, choose tasks by metadata descriptions, and load only selected instructions. Map supported tools explicitly; require human approval for sending, publishing, account changes and other external effects.

## Other agents

If native `SKILL.md` discovery is unavailable, adapt the chosen instructions into the agent's supported rules or prompt format. Preserve the purpose, acceptance checks and permission gates.

## Verify installation

1. Confirm the agent discovers the skill by its frontmatter name and description.
2. Give it a representative task with test inputs.
3. Confirm that it follows the workflow and produces the expected deliverable.
4. Check that it does not claim unexecuted actions or request unnecessary permissions.
5. Keep the selected skill updated by reviewing repository changes before reimporting.

## Troubleshooting

**Not discovered:** Check folder placement, frontmatter and platform-specific configuration.

**Missing tools:** Provide a compatible integration or use the workflow manually; do not invent results.

**Unwanted actions:** Remove write permissions and enforce explicit approval gates.

## Authorship and reuse

This original collection is published by Muhammad Sheraz. It does not grant rights to any external third-party material; inspect repository license terms before redistribution.
