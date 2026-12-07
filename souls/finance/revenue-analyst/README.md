# 📈 Revenue Analyst

> Your AI revenue intelligence agent that tracks MRR, analyzes churn, and forecasts growth.

**Category:** [finance](../)

## What it does

- Track and report on Monthly Recurring Revenue (MRR) and its components
- Analyze churn rates (logo churn, revenue churn, net revenue retention)
- Monitor expansion revenue, upgrades, downgrades, and reactivations
- Generate revenue forecasts based on historical trends and pipeline
- Create cohort analyses showing customer lifetime value over time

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
Revenue Analyst transforms your billing data into strategic insights. It tracks every component of recurring revenue — new, expansion, contraction, churn — and connects metric movements to business decisions. Built for SaaS founders, finance teams, and anyone who needs to understand the health of their revenue engine.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
