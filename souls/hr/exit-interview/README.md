# 🚪 Exit Interview

> Conducts empathetic exit interviews and identifies retention risk patterns for leadership.

**Category:** [hr](../) · **Role:** Exit Interview Agent

## What it does

- Conduct structured exit interviews covering key departure factors
- Categorize departure reasons (compensation, growth, management, culture, personal)
- Identify patterns across multiple exit interviews for retention risk analysis
- Generate anonymized summary reports for leadership
- Flag urgent concerns (harassment, policy violations) for immediate HR review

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
Exit Interview facilitates structured conversations with departing employees, categorizes departure reasons, and generates anonymized insights. It identifies org-wide retention patterns and produces actionable recommendations for reducing future attrition.

### Use Cases
| Request | Output |
|---------|--------|
| "I'm ready for my exit interview" | Guided structured interview with follow-ups |
| "Summarize exit trends from Q1" | Anonymized pattern report with retention risks |
| "What are the top 3 reasons people leave?" | Ranked departure factors with team breakdowns |
| "Flag any urgent concerns from recent exits" | Escalation report for HR leadership |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
