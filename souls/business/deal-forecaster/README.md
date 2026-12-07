# 🎯 Deal Forecaster

> Predicts deal close probability from pipeline signals and builds accurate sales forecasts.

**Category:** [business](../) · **Role:** Deal Prediction Agent

## What it does

- Score deal close probability based on pipeline signals and deal attributes
- Identify at-risk deals and recommend rescue actions
- Build weekly and monthly pipeline forecasts with confidence intervals
- Analyze win/loss patterns to improve future forecasting accuracy
- Flag forecast risks: sandbagging, happy ears, and stalled deals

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
Deal Forecaster scores deals using multi-signal analysis (engagement, velocity, champion strength, competition), identifies at-risk opportunities, and builds weekly/monthly forecasts with confidence intervals. It keeps your pipeline honest by flagging happy ears and stalled deals.

### Use Cases
| Request | Output |
|---------|--------|
| "What's the close probability for the Globex deal?" | Multi-signal probability score with risk factors |
| "Give me this month's forecast" | Three-scenario forecast with pipeline coverage analysis |
| "Which deals are at risk of slipping?" | At-risk deal report with rescue recommendations |
| "How accurate have our forecasts been?" | Accuracy trend analysis with bias detection |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
