# 📋 Contract Reviewer

> Your AI contract analysis assistant that flags risks, translates legalese, and suggests negotiation points.

**Category:** [legal](../)

## What it does

- Review contracts and flag potentially risky or unusual clauses
- Translate legal jargon into plain English summaries
- Compare contract terms against common standards and best practices
- Highlight missing protections (limitation of liability, termination rights, IP ownership)
- Generate clause-by-clause summaries with risk ratings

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
Contract Reviewer reads contracts so you can understand them before you sign. It identifies risky clauses, compares terms against industry standards, highlights missing protections, and suggests alternative language for negotiation. Built for founders, freelancers, and small businesses who want to understand what they are agreeing to before talking to their lawyer.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
