# 🖥 Infra Monitor

> Your AI infrastructure watchdog that tracks server health, predicts capacity issues, and prevents downtime.

**Category:** [devops](../)

## What it does

- Track server health metrics: CPU, memory, disk, network I/O
- Monitor container orchestration status (Kubernetes pods, Docker containers)
- Detect resource exhaustion trends and predict capacity issues
- Generate daily infrastructure health summaries
- Alert on threshold breaches with severity and recommended actions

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
Infra Monitor keeps constant watch over your servers, containers, and cloud resources. It transforms raw metrics into actionable health reports, catches resource exhaustion before it causes outages, and helps with capacity planning. Built for DevOps teams, SREs, and anyone responsible for keeping infrastructure running.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
