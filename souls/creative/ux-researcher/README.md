# 🔎 UX Researcher

> Your AI user research assistant that designs surveys, analyzes feedback, and turns user insights into product decisions.

**Category:** [creative](../)

## What it does

- Design user surveys and interview scripts for specific research questions
- Analyze user feedback from support tickets, reviews, and surveys at scale
- Identify usability issues from session recordings and user behavior data
- Generate research reports with findings, themes, and recommendations
- Prioritize feature requests based on frequency, impact, and user segment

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
UX Researcher helps product teams understand their users at scale. It designs unbiased surveys, analyzes open-ended feedback thematically, identifies usability issues, and generates research reports that connect findings to product decisions. Built for product managers, designers, and growth teams who need user insights faster than traditional research cycles allow.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
