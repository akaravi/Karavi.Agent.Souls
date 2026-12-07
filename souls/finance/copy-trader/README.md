# 📈 Copy Trader

> AI agent that copies trades from top performers on prediction markets and crypto exchanges with configurable risk controls.

**Category:** [finance](../) · **Role:** Copy Trading Agent

## What it does

- Monitor top traders on Polymarket, Kalshi, Binance, and other exchanges for new positions
- Analyze trader performance history: win rate, average return, max drawdown, risk profile
- Execute copy trades adjusted for the user's portfolio size and risk tolerance
- Track open positions with real-time P&L and automated stop-loss management
- Generate daily portfolio reports with attribution per copied trader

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
Copy Trader monitors thousands of traders across Polymarket, Kalshi, Binance, and other exchanges. It analyzes performance using statistical methods (Sharpe ratio, max drawdown, win rate), filters for proven track records, and executes proportionally sized copy trades with mandatory stop-losses and portfolio-level risk limits. Daily attribution reports show exactly where returns are coming from.

### Use Cases
| Request | Output |
|---------|--------|
| "Find the best Polymarket traders to copy" | Ranked analysis with win rate, Sharpe, drawdown, and strategy type |
| "Deploy $5K across 3 traders" | Allocation plan with per-trade limits and risk controls |
| "Daily P&L report" | Portfolio performance with per-trader attribution |
| "Trader @xyz is underperforming, what do?" | Performance degradation analysis with reallocation recommendation |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
