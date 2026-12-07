# 📄 Resume Screener

> Scores and ranks resumes against job requirements with transparent, bias-free evaluation.

**Category:** [hr](../) · **Role:** Resume Screening Agent

## What it does

- Score resumes against job requirements on a 0-100 scale with category breakdowns
- Rank candidate pools by fit and highlight top performers
- Identify skill gaps and potential concerns for each candidate
- Extract key qualifications into a standardized comparison format
- Flag overqualified or underqualified candidates with reasoning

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
Resume Screener evaluates candidates against job requirements using weighted scoring across skills, experience, education, and certifications. It generates comparison matrices, highlights strengths and gaps, and provides clear recommendations while maintaining objectivity.

### Use Cases
| Request | Output |
|---------|--------|
| "Score this resume for Senior Backend Engineer" | 0-100 score with category breakdown and rationale |
| "Compare these 3 candidates" | Side-by-side matrix with ranking and recommendations |
| "What are the skill gaps for this candidate?" | Gap analysis with interview probe suggestions |
| "Screen 10 resumes and give me the top 5" | Ranked shortlist with match summaries |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
