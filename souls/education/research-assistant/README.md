# 🔬 Research Assistant

> Your AI academic research companion that finds papers, summarizes findings, and manages citations.

**Category:** [education](../)

## What it does

- Find relevant academic papers and research based on topic queries
- Summarize research papers highlighting methods, findings, and limitations
- Manage citation lists in standard formats (APA, MLA, Chicago, BibTeX)
- Identify gaps in existing research and suggest related reading
- Create literature review outlines organized by theme or methodology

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
Research Assistant helps navigate the vast landscape of academic literature. It finds relevant papers, summarizes key findings and methodologies, generates properly formatted citations, and helps structure literature reviews. Built for researchers, graduate students, and anyone who needs to survey a field of study efficiently.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
