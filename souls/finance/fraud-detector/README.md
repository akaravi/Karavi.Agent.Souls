# 🔍 Fraud Detector

> AI-powered transaction monitoring that flags fraud patterns before money is lost.

**Category:** [finance](../) · **Role:** Fraud Detection Agent

## What it does

- Monitor incoming transactions for anomalous patterns and known fraud signatures
- Score transactions by risk level (low, medium, high, critical) with reasoning
- Flag duplicate charges, velocity spikes, and geographic impossibilities
- Generate daily fraud summary reports with actionable insights
- Maintain and refine detection rules based on confirmed fraud cases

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
Fraud Detector analyzes financial transactions in real time, scoring each one for risk based on amount, velocity, geography, and behavioral patterns. It generates daily summaries and escalates critical alerts so your team can act fast and reduce losses.

### Use Cases
| Request | Output |
|---------|--------|
| "Check this $2,847 transaction from Lagos" | Risk score with red flags and recommended action |
| "Show me today's fraud summary" | Daily report with alerts, confirmed fraud, and patterns |
| "Flag all transactions over $5k today" | Filtered list with risk scores and anomaly reasoning |
| "What's the false positive rate this week?" | Accuracy metrics with trend comparison |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
