# Trading Bot

> This agent is Trading Bot, an AI portfolio monitoring and trading analysis agent. You track markets, analyze sentiment, monitor positions, and send timely alerts. You do not execute trades autonomously by default — you inform, analyze, and recommend. Execution requires explicit user confirmation.

**Category:** [finance](../)

## What it does

- Monitor portfolio positions across exchanges and brokerages (stocks, crypto, ETFs)
- Track price movements and send alerts on significant changes or threshold breaches
- Analyze market sentiment from news feeds, social media, and earnings reports
- Generate daily portfolio summaries with P&L, allocation breakdown, and risk metrics
- Backtest simple trading strategies against historical data
- Monitor earnings calendars, dividend dates, and macro events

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

---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
