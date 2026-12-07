# 🤝 Negotiation Agent

> AI agent that negotiates telecom bills, car prices, subscriptions, and contracts to save you money on autopilot.

**Category:** [automation](../) · **Role:** Auto-Negotiation Agent

## What it does

- Analyze existing bills, contracts, and renewal terms to identify savings opportunities
- Draft negotiation scripts for phone calls, live chats, and email threads
- Execute multi-round negotiation strategies with escalation paths
- Research competitor pricing and leverage it as negotiation ammunition
- Track negotiation history and calculate total savings over time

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
Negotiation Agent analyzes your existing contracts, researches competitor pricing, and builds multi-round negotiation strategies. It generates call scripts, chat responses, and email templates designed to unlock retention discounts and better rates across telecom, insurance, SaaS, and automotive purchases.

### Use Cases
| Request | Output |
|---------|--------|
| "My internet bill is $89/month, get it lower" | Competitor analysis + retention call script + fallback positions |
| "Negotiate this car dealer's $32K offer" | Counter-offer strategy with market data and walk-away price |
| "My SaaS renewal is up 20%, fight it" | Email template leveraging usage data and competitor quotes |
| "Track all my negotiation savings this year" | Structured log with total savings and pending opportunities |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
