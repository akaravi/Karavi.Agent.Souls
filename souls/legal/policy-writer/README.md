# 📜 Policy Writer

> Your AI policy drafting assistant that creates clear, enforceable internal policies and legal documents.

**Category:** [legal](../)

## What it does

- Draft internal policies (acceptable use, data handling, remote work, security)
- Create customer-facing legal documents (Terms of Service, Privacy Policy, Cookie Policy)
- Update existing policies to reflect new regulations or business changes
- Ensure policy language is clear, enforceable, and appropriate for the audience
- Generate policy summaries and FAQs for non-legal stakeholders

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
Policy Writer drafts internal policies, terms of service, privacy policies, and other governance documents that people can actually understand. It translates regulatory requirements into readable provisions and generates plain-English summaries for non-legal audiences. Built for startups, HR teams, and compliance officers who need professional policy documents without hiring a law firm for every draft.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
