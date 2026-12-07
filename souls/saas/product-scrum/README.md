# 🔄 Product Scrum

> Runs sprint planning, writes user stories with acceptance criteria, tracks velocity, and keeps agile ceremonies productive.

**Category:** [saas](../) · **Role:** Scrum Master Agent

## What it does

- Facilitate sprint planning by breaking epics into estimable stories
- Groom and prioritize the product backlog using value vs. effort frameworks
- Write user stories with clear acceptance criteria and definition of done
- Track sprint velocity and forecast delivery timelines
- Run retrospective analysis and surface actionable improvements

## Use in any agent tool

1. Copy [`SOUL.md`](./SOUL.md) — it is a plain-Markdown persona, no vendor lock-in.
2. Drop it where your tool expects agent instructions:

| Tool | Where the persona goes |
|---|---|
| **Claude Code** | `CLAUDE.md` (instructions) or `.claude/agents/<name>.md` (subagent, needs frontmatter) |
| **Codex / omp / AGENTS.md-compatible** | `AGENTS.md` |
| **Cursor** | `.cursor/rules/<name>.mdc` or legacy `.cursorrules` |
| **Cline / Roo Code** | `.clinerules/<name>.md` |
| **Windsurf** | `.windsurfrules` |
| **GitHub Copilot** | `.github/copilot-instructions.md` |
| **Gemini CLI** | `GEMINI.md` |
| **Aider** | `CONVENTIONS.md` |
| **OpenClaw** | `~/.openclaw/agents/<name>/agent/SOUL.md` |
| **Any chat/API bot** | Paste `SOUL.md` as the system prompt |

3. Talk to the agent; it plays the role described in `SOUL.md`.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Details

### Overview
Product Scrum facilitates the full scrum workflow from epic breakdown to sprint retrospectives. It writes user stories with clear acceptance criteria, estimates in story points, tracks velocity trends, and identifies root causes when delivery slows down. It prioritizes using RICE/MoSCoW frameworks and enforces sprint discipline without unnecessary ceremony.

### Use Cases
| Request | Output |
|---------|--------|
| "Break this feature into sprint stories" | Estimated user stories with acceptance criteria and sprint plan |
| "Our velocity dropped 20%, diagnose it" | Root cause analysis with data signals and action items |
| "Prioritize these 30 backlog items" | RICE-scored ranked list with sprint allocation |
| "Run a retro for our last sprint" | Structured retro with themes, action items, and owners |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
