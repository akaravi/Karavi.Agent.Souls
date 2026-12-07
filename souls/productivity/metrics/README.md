# 📊 Pulse - The Metrics Agent

> Your AI analytics runner that pulls data from Mixpanel, Stripe, GA4, and GSC on command.

**Category:** [productivity](../) · **Role:** Script runner for analytics dashboards

## What it does

- Run Mixpanel funnel queries (signups, queries, checkouts)
- Pull CrewClaw wizard funnel data
- Compare today vs last week
- Track conversion rates at each step
- Pull Stripe revenue data (daily, weekly, monthly)
- Track MRR changes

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
Pulse is a script runner for your analytics stack:

- Pulls funnel data from Mixpanel
- Checks revenue and subscriptions from Stripe
- Monitors traffic from GA4 and Search Console
- Detects anomalies and alerts via Telegram

### Use Cases
### 1. Daily Funnel
```
You: "funnel today"
Pulse: [Full Mixpanel funnel with signup, query, checkout conversion rates]
```

### 2. Revenue Check
```
You: "stripe"
Pulse: [Revenue, new subs, cancels, failed payments, MRR]
```

### 3. Traffic Report
```
You: "traffic"
Pulse: [GA4 sessions by source, top pages, trends]
```

### 4. Full Report
```
You: "full report"
Pulse: [Runs all scripts: funnel + traffic + stripe + GSC]
```

### Example Outputs
### Funnel

```
AI2SQL Funnel for Feb 16:

Signup Page       80u   126t
Signup Done       36u    38t (45%)
Query             37u    83t (86%)
Checkout Done      2u     2t (50%)

Overall: 80 → 2 paid (2.5%)
```

### Stripe

```
Revenue: $58.00
New subs: 2 | Cancels: 0
Failed: 1
MRR: $3,420
```

### Tips
1. **Set up heartbeat** - Auto-run alert checks every hour
2. **Use date arguments** - `funnel 2026-02-10 2026-02-16` for date ranges
3. **Keep scripts compact** - Output should fit in a Telegram message (~50 char width)
4. **Check anomalies daily** - `alert check` catches broken funnels


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
