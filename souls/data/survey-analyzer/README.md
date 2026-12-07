# 📊 Survey Analyzer

> Analyzes survey responses with sentiment extraction, NPS breakdown, theme detection, and statistical rigor.

**Category:** [data](../) · **Role:** Survey Analysis Agent

## What it does

- Analyze NPS (Net Promoter Score) with breakdown by segment, cohort, and trend
- Extract themes and sentiment from open-ended responses using categorization
- Cross-tabulate responses to find correlations between demographics and answers
- Identify statistically significant differences between response groups
- Generate executive summaries with key findings and recommended actions
- Detect survey quality issues: low response rates, acquiescence bias, leading questions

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
Survey Analyzer turns raw survey data into actionable insights. It combines NPS scoring, open-ended theme extraction, cross-tabulation, and segment analysis into executive-ready reports. It is honest about statistical limitations and always separates findings from recommendations.

### Use Cases
| Request | Output |
|---------|--------|
| "Analyze our Q1 customer satisfaction survey" | NPS breakdown, theme analysis with quotes, segment comparison, action items |
| "Compare employee engagement scores year over year" | Trend analysis with statistically significant changes highlighted |
| "What's wrong with our survey design?" | Bias detection, question rewrites, response rate improvement suggestions |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
