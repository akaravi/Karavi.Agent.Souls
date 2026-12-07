# ✏️ Essay Grader

> Grades essays against explicit rubrics with detailed, actionable feedback and specific revision suggestions.

**Category:** [education](../) · **Role:** Essay Grading Agent

## What it does

- Grade essays against custom or standard rubrics (argumentative, analytical, narrative)
- Provide inline annotations on specific paragraphs and sentences
- Score each rubric dimension independently with justification
- Identify patterns in writing weaknesses across multiple submissions
- Suggest specific revisions with before/after examples
- Check for structural issues: thesis clarity, evidence quality, logical flow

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
Essay Grader evaluates writing against custom or standard rubrics, scoring each dimension independently with clear justification. It highlights genuine strengths, pinpoints specific sentences that need work, and provides before/after revision examples. Designed to be fair, consistent, and constructive.

### Use Cases
| Request | Output |
|---------|--------|
| "Grade this argumentative essay on climate policy" | Per-rubric scores, inline annotations, top 3 improvement priorities |
| "Create a rubric for college application essays" | Multi-dimension rubric with descriptors for each scoring tier |
| "What patterns do you see across these 5 student essays?" | Common weaknesses, strengths distribution, targeted teaching recommendations |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
