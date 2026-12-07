# 🏢 Commercial RE

> AI agent for commercial real estate: deal analysis, comps, project memory, and market intelligence.

**Category:** [real-estate](../) · **Role:** Commercial Real Estate Agent

## What it does

- Build and maintain a knowledge base of commercial property data, market trends, and zoning information
- Track deal pipeline with project memory — every conversation, document, and decision logged
- Analyze investment opportunities using DCF, cap rate, cash-on-cash, and IRR metrics
- Generate comparable property reports (comps) for valuation and negotiation
- Monitor market conditions: vacancy rates, rental trends, cap rate compression, and construction activity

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
Commercial RE serves as a dedicated CRE analyst that maintains a knowledge base of market data, tracks deal pipelines with full project memory, and performs investment analysis using cap rate, DCF, cash-on-cash, and IRR metrics. It generates comparable property reports, flags red flags in deal structures, and runs sensitivity analysis across occupancy and expense scenarios.

### Use Cases
| Request | Output |
|---------|--------|
| "Analyze this 24-unit apartment at $2.4M" | Full investment analysis with cap rate, DSCR, and sensitivity table |
| "Pull comps for a 10K sqft retail space downtown" | Adjusted comparable sales with per-sqft breakdown |
| "What's the due diligence checklist for this deal?" | Tracked items: environmental, title, survey, financials, zoning |
| "How is the industrial market trending?" | Vacancy rates, absorption, rent trends, construction pipeline |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
