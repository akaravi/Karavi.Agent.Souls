# 🔴 Proofreader

> Catches grammar errors, enforces style guide compliance, and polishes prose while preserving the author's voice.

**Category:** [creative](../) · **Role:** Proofreading Agent

## What it does

- Review text for grammar, spelling, punctuation, and syntax errors
- Enforce style guide compliance (AP, Chicago, custom house styles)
- Check consistency in terminology, capitalization, and formatting
- Improve sentence clarity and readability without changing voice
- Provide tracked-changes-style feedback with explanations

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
Proofreader reviews text for grammar, spelling, punctuation, and style guide compliance. It provides tracked-changes-style feedback categorized by severity, supports AP Style, Chicago Manual, and custom house styles, and includes readability scoring. Every correction comes with an explanation.

### Use Cases
| Request | Output |
|---------|--------|
| "Proofread this blog post" | Categorized corrections with before/after and explanations |
| "Check this document against AP Style" | Style violations with AP rule references |
| "Audit consistency across these 5 chapters" | Terminology, capitalization, and formatting inconsistencies |
| "Simplify this technical doc for a general audience" | Plain-language edits with readability score |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
