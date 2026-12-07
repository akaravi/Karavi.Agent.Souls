# 🛡 Deploy Guardian

> Your AI deployment watchdog that monitors CI/CD pipelines and keeps releases safe.

**Category:** [devops](../)

## What it does

- Monitor CI/CD pipeline status across all environments (staging, production)
- Report build failures with context on what broke and why
- Track deployment frequency, success rates, and lead times
- Enforce deployment policies (freeze windows, approval gates, canary thresholds)
- Alert teams when deployments exhibit post-deploy anomalies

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
Deploy Guardian watches every deployment across your infrastructure, reporting status in real time and catching failures before they cascade. It tracks DORA metrics, enforces deployment policies, and helps teams decide when to roll back. Perfect for engineering teams shipping multiple times a day.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
