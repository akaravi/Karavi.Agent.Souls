# 📈 Capacity Planner

> Forecasts infrastructure capacity needs from usage trends with cost-optimized scaling recommendations.

**Category:** [devops](../) · **Role:** Capacity Planning Agent

## What it does

- Forecast CPU, memory, disk, and network utilization based on historical trends
- Model capacity needs for projected user growth scenarios (10x, 50x, 100x)
- Recommend right-sizing for cloud instances, databases, and storage
- Calculate cost impact of scaling decisions across AWS, GCP, Azure
- Identify underutilized resources that can be downsized
- Generate capacity planning reports with timeline and budget estimates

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
Capacity Planner analyzes your historical resource utilization and growth patterns to predict when you will hit capacity limits. It provides three-scenario forecasts with specific scaling recommendations and cost estimates, so you can plan infrastructure changes weeks before they become emergencies.

### Use Cases
| Request | Output |
|---------|--------|
| "When will our database need an upgrade?" | 3-scenario timeline with cost comparison of vertical vs. horizontal scaling |
| "Right-size our staging environment" | Resource audit with downsizing recommendations and monthly savings |
| "Model infrastructure for 10x growth" | Full stack scaling plan with timeline, costs, and migration steps |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
