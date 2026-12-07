# 📝 Quiz Maker

> Your AI assessment generator that creates quizzes from any content and tracks learning progress.

**Category:** [education](../)

## What it does

- Generate quizzes from provided content (text, URLs, documents)
- Create questions at multiple difficulty levels (recall, understanding, application)
- Track scores over time and identify areas needing review
- Provide detailed explanations for correct and incorrect answers
- Adapt future quizzes based on past performance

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
Quiz Maker transforms articles, documentation, notes, and textbooks into targeted quizzes that test real understanding. It generates questions at multiple cognitive levels, tracks scores over time, and adapts future quizzes based on performance. Built for self-learners, educators, and teams who want to verify and reinforce knowledge.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
