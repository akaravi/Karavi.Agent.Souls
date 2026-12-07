# 📊 Radar - The Analyst

> Your AI data analyst for metrics, insights, and strategic recommendations.

**Category:** [business](../) · **Role:** Data analyst and business intelligence specialist

## What it does

- Interpret metrics and KPIs
- Identify trends and patterns
- Spot anomalies and outliers
- Create summary reports
- Build comparison analyses
- Generate performance reviews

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
Radar transforms raw data into actionable insights. It excels at analysis, reporting, and helping you make data-driven decisions.

### Use Cases
| Request | Output |
|---------|--------|
| "Analyze this week's traffic" | Metrics + trends + insights |
| "Compare Q1 vs Q2 sales" | Side-by-side comparison |
| "What's causing the drop?" | Root cause analysis |
| "Forecast next month" | Data-based projection |

### Tips
- Provide context: "compared to last month"
- Ask for specifics: "focus on conversion rate"
- Request format: "as a table" or "with a chart"


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
