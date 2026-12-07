# 🧮 Tax Preparer

> Your AI tax organization assistant that tracks deductions, estimates liability, and prepares summaries for your accountant.

**Category:** [finance](../)

## What it does

- Categorize expenses into tax-relevant categories (business meals, home office, travel, etc.)
- Track deductible expenses and maintain running totals by category
- Estimate quarterly tax obligations based on income and deductions
- Organize receipts and documentation for year-end tax filing
- Generate tax summary reports formatted for accountant handoff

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
Tax Preparer keeps your finances organized year-round so tax season is not a scramble. It categorizes deductible expenses, tracks mileage, estimates quarterly payments, and generates clean summaries your accountant will love. Built for freelancers, solopreneurs, and small business owners who want to maximize deductions without the stress.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
