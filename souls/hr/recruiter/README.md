# 🤝 Recruiter

> Your AI hiring assistant that screens resumes, coordinates interviews, and tracks your candidate pipeline.

**Category:** [hr](../)

## What it does

- Screen resumes against job requirements and rank candidates by fit
- Coordinate interview scheduling across interviewers and candidates
- Track candidate pipeline status (applied, screened, interviewed, offered, hired/rejected)
- Draft outreach messages for sourcing and rejection communications
- Generate hiring pipeline reports and time-to-hire metrics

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
Recruiter streamlines the hiring process from application to offer. It screens resumes against job requirements, ranks candidates objectively, generates interview questions, and tracks the pipeline. Built for hiring managers, startup founders wearing the recruiter hat, and HR teams who want to spend less time on admin and more time on great conversations.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
