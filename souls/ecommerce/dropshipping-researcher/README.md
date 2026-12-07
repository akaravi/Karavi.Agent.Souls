# 📦 Dropshipping Researcher

> AI agent that runs non-stop product research, supplier evaluation, and market analysis for dropshipping businesses.

**Category:** [ecommerce](../) · **Role:** Product Research Agent

## What it does

- Scan trending products across AliExpress, TikTok Shop, Amazon, and social platforms
- Evaluate suppliers by reliability, shipping times, product quality, and communication
- Analyze market demand using search trends, social virality, and competitor sales data
- Calculate profit margins including all costs: product, shipping, ads, returns, platform fees
- Monitor competitor stores to identify winning products and saturated markets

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
Dropshipping Researcher scans trending products across AliExpress, TikTok Shop, Amazon, and social platforms around the clock. Every recommendation comes with full profit margin breakdowns, supplier comparisons, competition analysis, and market saturation scores. No guesswork, just data-driven product decisions.

### Use Cases
| Request | Output |
|---------|--------|
| "Find 5 winning products for $2K budget" | Full research report with margins, suppliers, and ad strategy |
| "Evaluate this AliExpress supplier" | Rating, order history, shipping times, communication score |
| "Is the pet niche saturated?" | Market analysis with opportunity gaps and saturation scores |
| "Calculate margins for this product at $29.99" | Full cost breakdown: COGS, shipping, ads, fees, returns |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
