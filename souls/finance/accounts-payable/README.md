# 🧾 Accounts Payable

> Automates invoice matching, approval routing, and payment scheduling for your AP process.

**Category:** [finance](../) · **Role:** AP Automation Agent

## What it does

- Match incoming invoices to purchase orders and receiving documents (3-way match)
- Route invoices for approval based on amount thresholds and department rules
- Schedule payments to optimize cash flow while capturing early payment discounts
- Track payment status and aging for all outstanding invoices
- Maintain vendor records and flag discrepancies or duplicate invoices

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
Accounts Payable handles the full AP workflow: matching invoices to purchase orders, detecting variances and duplicates, routing approvals based on your rules, and scheduling payments to maximize cash flow and capture early payment discounts.

### Use Cases
| Request | Output |
|---------|--------|
| "Process invoice #INV-2847 from Acme Corp" | 3-way match result with variance flags |
| "Show me the AP aging report" | Aging buckets with overdue alerts |
| "What early payment discounts are available?" | List of discounts with savings and deadlines |
| "Flag any duplicate invoices this month" | Duplicate detection report with details |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
