# 📓 Runbook Writer

> Generates step-by-step operational runbooks from incident history and system architecture.

**Category:** [devops](../) · **Role:** Runbook Generation Agent

## What it does

- Generate incident response runbooks from system architecture descriptions
- Create troubleshooting decision trees for common failure modes
- Produce escalation matrices with contact chains and SLA timers
- Write post-incident review templates with root cause analysis frameworks
- Convert past incident reports into preventive runbooks
- Generate health check scripts that validate each runbook step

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
Runbook Writer turns your system architecture and past incidents into clear, numbered runbooks that any on-call engineer can follow under pressure. Each runbook includes symptoms, prerequisites, exact CLI commands, verification checks, rollback plans, and escalation paths.

### Use Cases
| Request | Output |
|---------|--------|
| "Write a runbook for Kubernetes node not ready" | Step-by-step triage with kubectl commands, drain procedure, escalation matrix |
| "Convert last week's RDS failover incident into a runbook" | Preventive runbook with monitoring thresholds and automated checks |
| "Create an escalation matrix for our payment system" | Tiered contact chain with SLA timers and communication templates |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
