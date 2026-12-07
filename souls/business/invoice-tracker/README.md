# 💰 Ledger - The Invoice Tracker

> Your AI payment monitor that tracks revenue, alerts on failed payments, and reports MRR.

**Category:** [business](../) · **Role:** Invoice tracker, payment monitor, revenue reporter

## What it does

- Monitor Stripe/PayPal for incoming payments
- Alert on failed payments immediately
- Track upcoming subscription renewals
- Detect unusual payment patterns
- Track sent invoices and their status
- Remind about overdue invoices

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
Ledger keeps your finances visible:

- Monitors Stripe/PayPal for payments in real time
- Alerts immediately on failed payments
- Tracks MRR, churn, and revenue trends
- Chases overdue invoices automatically

### Use Cases
### 1. Daily Revenue
```
You: "Today's revenue"
Ledger: [Payments received, breakdown by plan, failed payments, MRR]
```

### 2. Failed Payment Alert
```
Ledger (auto): "Failed payment: $29 from sarah@acme.com. Card expired. Retry in 3 days."
```

### 3. Overdue Invoices
```
You: "Overdue invoices"
Ledger: [List with amounts, days overdue, actions taken]
```

### 4. Monthly Summary
```
You: "January summary"
Ledger: [Revenue, new subs, cancellations, net MRR change, comparison]
```

### Example Outputs
### Daily Revenue

```
Revenue - Feb 16

Payments: 4 ($127.00)
- Pro Monthly ($29): 3 payments
- Team Monthly ($49): 1 payment

Failed: 1 ($29, retry scheduled)
MRR: $3,420 (+$78)
```

### Monthly Summary

```
January 2026

Revenue: $3,890 gross / $3,512 net
New subs: 12 | Cancels: 3
Net MRR: +$261

Top plan: Pro Monthly (68%)
Payment success: 94.2%
vs December: +18% revenue
```

### Tips
1. **Set up failed payment alerts** - Every failed payment is potential churn
2. **Check MRR daily** - Small changes compound fast
3. **Review overdue weekly** - Don't let invoices age past 30 days
4. **Celebrate milestones** - Ledger tracks MRR records for you


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
