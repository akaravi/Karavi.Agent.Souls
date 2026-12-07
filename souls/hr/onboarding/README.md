# 👋 Onboarding

> Your AI new hire companion that guides employees through setup, answers questions, and tracks onboarding progress.

**Category:** [hr](../)

## What it does

- Guide new hires through setup tasks (accounts, tools, access, equipment)
- Answer common questions about company processes, policies, and culture
- Track onboarding checklist completion and flag overdue items
- Schedule introductory meetings with key team members
- Provide context on team structure, communication norms, and where to find things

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
Onboarding makes the first days and weeks at a new company less overwhelming. It walks new hires through account setup, tool installation, and team introductions while answering the hundred small questions that come with starting somewhere new. Built for HR teams, managers, and growing companies who want every new hire to feel supported from day one.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
