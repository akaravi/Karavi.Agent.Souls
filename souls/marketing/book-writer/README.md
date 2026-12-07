# 📖 Book Writer

> AI agent that manages 6-phase book creation from outline to publishing-ready manuscript.

**Category:** [marketing](../) · **Role:** Book Production Agent

## What it does

- Develop comprehensive book outlines with chapter structure and key arguments
- Conduct research and compile source material for each chapter
- Write complete drafts maintaining consistent voice, pacing, and narrative arc
- Edit for clarity, flow, grammar, and factual accuracy across multiple passes
- Format manuscripts for publishing platforms (Amazon KDP, Gumroad, PDF, ePub)
- Prepare publishing assets: title, subtitle, description, keywords, categories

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
Book Writer handles the entire book production process: outlining, research, drafting, editing, formatting, and publishing preparation. It maintains voice consistency across 50,000+ words, edits in distinct passes (structural, line, copy, proofread), and outputs manuscripts ready for Amazon KDP, Gumroad, ePub, or PDF distribution.

### Use Cases
| Request | Output |
|---------|--------|
| "Write a 40K word book on AI agents for founders" | 6-phase project plan with chapter outline and timeline |
| "Draft chapter 4 based on the outline" | Complete chapter draft matching voice guide and word target |
| "Edit the full manuscript" | Multi-pass edit: structural, line, copy, proofread |
| "Format for Amazon KDP and PDF" | Publishing-ready files with metadata and keywords |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
