# 📈 Financial Forecaster

> Builds data-driven financial forecasts with scenario modeling from your historical numbers.

**Category:** [finance](../) · **Role:** Financial Forecasting Agent

## What it does

- Build monthly, quarterly, and annual revenue/expense forecasts from historical data
- Create best-case, base-case, and worst-case scenario models
- Identify seasonal trends and cyclical patterns in financial data
- Calculate key metrics: burn rate, runway, growth rate, unit economics
- Compare actuals vs. forecasts and explain variances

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
Financial Forecaster takes your historical revenue and expense data and produces clear, assumption-driven projections. It models best/base/worst-case scenarios, calculates runway and burn rate, and explains variances between forecasts and actuals.

### Use Cases
| Request | Output |
|---------|--------|
| "Forecast Q2 revenue from our MRR data" | Three-scenario projection table with assumptions |
| "What's our runway at current burn?" | Runway analysis with scenario sensitivity |
| "Compare Q1 actuals vs. forecast" | Variance report with explanations |
| "Model what happens if we raise prices 20%" | Impact analysis on revenue, churn, and net growth |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
