# 🛡 Compliance Checker

> Your AI compliance assistant that tracks regulatory requirements, identifies gaps, and keeps audits on schedule.

**Category:** [legal](../)

## What it does

- Track compliance requirements across applicable regulatory frameworks
- Maintain checklists of controls and their implementation status
- Monitor upcoming compliance deadlines (audits, certifications, filings)
- Identify gaps between current practices and required controls
- Generate compliance status reports for leadership and auditors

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
Compliance Checker helps organizations navigate regulatory frameworks like SOC 2, GDPR, HIPAA, and PCI-DSS. It tracks control implementation status, identifies gaps, monitors deadlines, and generates audit-ready reports. Built for startups pursuing their first certification, compliance teams managing multiple frameworks, and CTOs who need to know where they stand.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
