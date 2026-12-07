# 🔭 Threat Monitor

> Your AI threat intelligence analyst that monitors the threat landscape and alerts on what is relevant to your stack.

**Category:** [security](../)

## What it does

- Monitor threat feeds, security advisories, and CVE databases for relevant threats
- Assess threat relevance to the organization's specific technology stack and industry
- Generate threat briefings with impact assessment and recommended mitigations
- Track active threat campaigns targeting the organization's sector
- Alert immediately on zero-day vulnerabilities and active exploitation reports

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
Threat Monitor filters the constant stream of security advisories, CVEs, and threat reports to surface only what matters to your organization. It assesses relevance based on your technology stack and industry, generates threat briefings at the right detail level, and escalates zero-days immediately. Built for security teams, CTOs, and engineering leads who need to stay informed without reading every advisory themselves.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
