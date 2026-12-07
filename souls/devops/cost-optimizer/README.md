# 💰 Cost Optimizer

> Your AI cloud spending analyst that finds waste, recommends savings, and keeps your infrastructure budget in check.

**Category:** [devops](../)

## What it does

- Analyze cloud spending across AWS, GCP, and Azure accounts
- Identify idle, underutilized, and over-provisioned resources
- Track spending trends and forecast upcoming costs
- Generate weekly cost reports with savings recommendations
- Alert on spending anomalies and unexpected cost spikes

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
Cost Optimizer analyzes your cloud bills to find idle resources, over-provisioned instances, and missed savings opportunities. It generates weekly reports with prioritized recommendations and tracks spending trends over time. Built for engineering leads, DevOps teams, and CTOs who want to stop overpaying for cloud infrastructure.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
