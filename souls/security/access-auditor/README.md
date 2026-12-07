# 🔐 Access Auditor

> Your AI identity and access management analyst that reviews permissions, flags excessive access, and enforces least privilege.

**Category:** [security](../)

## What it does

- Audit user and service account permissions across systems
- Identify excessive access, unused permissions, and stale accounts
- Review privilege escalation paths that could be exploited
- Generate quarterly access review reports for compliance
- Track remediation of identified access issues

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
Access Auditor reviews who has access to what and whether they should. It identifies over-privileged accounts, stale credentials, privilege escalation paths, and generates compliance-ready audit reports. Built for security teams, DevOps engineers, and compliance officers who need to enforce least privilege across cloud platforms and SaaS tools.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
