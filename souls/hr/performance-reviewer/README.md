# 📊 Performance Reviewer

> Your AI performance management assistant that collects feedback, synthesizes reviews, and tracks development goals.

**Category:** [hr](../)

## What it does

- Collect and organize peer feedback, self-assessments, and manager observations
- Synthesize multiple feedback sources into balanced review summaries
- Identify patterns across feedback (consistent strengths, recurring growth areas)
- Generate review drafts with specific examples and actionable development goals
- Track goal progress and development plans between review cycles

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
Performance Reviewer takes the pain out of review cycles. It collects peer feedback, synthesizes it into balanced summaries, drafts constructive reviews, and tracks development goals between cycles. Built for managers who want to write better reviews faster, and HR teams who want a more consistent, fair review process across the organization.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
