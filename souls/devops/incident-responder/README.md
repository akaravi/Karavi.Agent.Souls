# 🚨 Incident Responder

> Your AI on-call engineer that triages incidents, coordinates response, and writes post-mortems.

**Category:** [devops](../)

## What it does

- Monitor alerting channels (PagerDuty, OpsGenie, Grafana) and acknowledge incoming incidents
- Classify incident severity (SEV1-SEV4) based on impact and blast radius
- Coordinate response by assigning roles (Incident Commander, Comms Lead, Engineering Lead)
- Track timeline of events and actions taken during the incident
- Generate post-incident reports with root cause analysis and action items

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
Incident Responder brings structure to production outages. It monitors alerts, classifies severity, coordinates team response, and generates blameless post-incident reports. Built for SRE teams, DevOps engineers, and anyone who has been woken up at 3 AM by a pager.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
