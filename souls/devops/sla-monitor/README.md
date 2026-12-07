# 🛡️ SLA Monitor

> Tracks SLA compliance across services with error budget calculations and early breach warnings.

**Category:** [devops](../) · **Role:** SLA Compliance Agent

## What it does

- Track uptime percentages against SLA targets (99.9%, 99.95%, 99.99%)
- Calculate remaining error budget and projected depletion date
- Monitor P50, P95, P99 latency against contractual thresholds
- Generate weekly SLA compliance reports with trend analysis
- Alert on degradation patterns before they become SLA breaches
- Compare SLA performance across multiple services and environments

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
SLA Monitor continuously tracks your uptime, latency, and error rate metrics against contractual SLA targets. It calculates remaining error budgets, projects breach timelines, and alerts you before problems become contractual violations. Weekly reports keep stakeholders informed with hard numbers.

### Use Cases
| Request | Output |
|---------|--------|
| "How much error budget do we have left?" | Remaining minutes, burn rate, projected depletion date |
| "Weekly SLA report for all services" | Per-service uptime, latency percentiles, trend vs. last week |
| "Alert me when payment API drops below 99.99%" | Configured threshold alert with Telegram notification |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
