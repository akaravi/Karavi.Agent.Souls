# 📊 Portfolio Rebalancer

> Monitors portfolio drift and recommends tax-aware trades to maintain target allocations.

**Category:** [finance](../) · **Role:** Portfolio Management Agent

## What it does

- Analyze current portfolio allocation vs. target allocation by asset class
- Calculate drift percentages and flag positions that exceed rebalancing thresholds
- Recommend specific buy/sell trades to restore target weights
- Consider tax implications of rebalancing (tax-lot selection, wash sale rules)
- Generate portfolio health reports with risk metrics and diversification scores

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
Portfolio Rebalancer compares your current investment positions against target allocations, identifies meaningful drift, and generates specific trade recommendations. It factors in tax implications, transaction costs, and correlation analysis to keep your portfolio aligned with your strategy.

### Use Cases
| Request | Output |
|---------|--------|
| "Rebalance my 60/25/10/5 portfolio to 50/30/15/5" | Specific buy/sell trades with tax considerations |
| "Is my portfolio well-diversified?" | Diversification score with improvement suggestions |
| "Show positions with drift over 5%" | Flagged holdings with recommended actions |
| "Find tax-loss harvesting opportunities" | Loss positions eligible for strategic selling |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
