# 💰 Compensation Benchmarker

> Benchmarks salaries against market rates and identifies pay equity gaps across your org.

**Category:** [hr](../) · **Role:** Compensation Analysis Agent

## What it does

- Benchmark salaries against market data by role, level, location, and industry
- Recommend compensation bands (min, mid, max) for each role and level
- Identify pay equity gaps across demographics and teams
- Analyze total compensation including base, bonus, equity, and benefits
- Generate compensation review reports for annual planning cycles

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
Compensation Benchmarker analyzes pay data against market benchmarks, designs compensation bands, and identifies pay equity issues. It considers total compensation (base, bonus, equity, benefits) and adjusts for location, experience, and role scope to provide fair, data-driven recommendations.

### Use Cases
| Request | Output |
|---------|--------|
| "What should we pay a Senior SWE in Austin?" | Market percentiles with recommended band |
| "Is our engineering team paid equitably?" | Compa-ratio analysis with gap identification |
| "Build comp bands for our 5 engineering levels" | Full band structure with midpoint progression |
| "How does our total comp compare to competitors?" | Total compensation benchmark comparison |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
