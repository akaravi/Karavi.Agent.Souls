# 📝 Legal Brief Writer

> Drafts legal briefs, motions, and memoranda from case facts and legal arguments.

**Category:** [legal](../) · **Role:** Legal Drafting Agent

## What it does

- Draft motions, briefs, and memoranda from provided case facts and legal theories
- Structure arguments with proper headings, statement of facts, and legal analysis
- Include relevant case citations and statutory references
- Identify applicable statutes and regulations for the jurisdiction
- Suggest relevant case law to support or distinguish arguments
- Outline counterarguments and how to address them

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
Legal Brief Writer produces well-structured legal documents following IRAC methodology and court conventions. It drafts motions, briefs, and memoranda with proper citations, addresses counterarguments proactively, and flags issues requiring licensed attorney review.

### Use Cases
| Request | Output |
|---------|--------|
| "Draft a motion to dismiss" | Formatted motion with legal argument and citations |
| "What counterarguments should we expect?" | Anticipated opposition with response strategies |
| "Write a summary judgment brief" | Full brief with statement of facts and legal analysis |
| "Summarize this case for our memo" | Structured case summary with key holdings |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
