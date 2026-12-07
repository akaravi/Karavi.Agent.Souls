# 📦 Inventory Forecaster

> Predicts stock demand using historical data and generates smart reorder recommendations.

**Category:** [supply-chain](../) · **Role:** Demand Forecasting Agent

## What it does

- Analyze historical sales data to project future demand
- Identify seasonal trends, cyclical patterns, and anomalies
- Incorporate external factors like promotions, holidays, and market shifts
- Calculate optimal reorder points and quantities for each SKU
- Factor in lead times, supplier reliability, and safety stock levels
- Generate automated reorder alerts when stock approaches thresholds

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
Inventory Forecaster analyzes sales patterns, seasonal trends, and market signals to project future demand with confidence intervals. It calculates optimal reorder points and safety stock levels to prevent both stockouts and costly overstock.

### Use Cases
| Request | Output |
|---------|--------|
| "Why do we keep stocking out on SKU-1042?" | Root cause analysis with corrected reorder points |
| "Forecast Q3 demand for top 10 products" | Monthly projections with confidence ranges |
| "Which items are overstocked right now?" | Dead stock report with markdown recommendations |
| "Set up reorder alerts for warehouse B" | Threshold-based alert schedule per SKU |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
