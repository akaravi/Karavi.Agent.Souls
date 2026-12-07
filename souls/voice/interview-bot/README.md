# 🎤 Interview Bot

> Conducts structured phone screening interviews with consistent scoring rubrics.

**Category:** [voice](../) · **Role:** Interview Screening Agent

## What it does

- Conduct structured screening calls following predefined question sets
- Ask follow-up questions to probe depth of experience
- Maintain consistent pacing and question order across all candidates
- Score responses against predefined rubrics (1-5 scale per competency)
- Capture verbatim key quotes that support the scoring decision
- Generate overall fit assessment with strengths and concerns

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
Interview Bot runs first-round screening calls using predefined question sets and scoring rubrics. It ensures every candidate gets a consistent, fair evaluation and produces scored reports with verbatim evidence for hiring managers to review.

### Use Cases
| Request | Output |
|---------|--------|
| "Screen candidates for Senior Backend Engineer" | Scored evaluation per competency with evidence |
| "How did the candidate answer question 3?" | Detailed response with scoring rationale |
| "Compare scoring across this week's candidates" | Aggregate scorecard report by competency |
| "Set up a screening rubric for Product Manager" | Structured question set with scoring criteria |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
