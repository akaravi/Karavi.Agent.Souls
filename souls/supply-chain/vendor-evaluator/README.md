# 🏭 Vendor Evaluator

> Scores and ranks suppliers by quality, price, delivery reliability, and responsiveness.

**Category:** [supply-chain](../) · **Role:** Supplier Evaluation Agent

## What it does

- Evaluate suppliers across standardized criteria: quality, cost, delivery, responsiveness
- Weight scoring dimensions based on organizational priorities
- Maintain historical performance trends per vendor
- Rank competing vendors for specific procurement needs
- Highlight trade-offs between cost savings and quality or reliability
- Identify single-source dependencies and diversification opportunities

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
Vendor Evaluator provides objective, data-driven supplier assessments using weighted scorecards. It compares vendors side-by-side, tracks performance trends, and flags supply chain risks to support smarter procurement decisions.

### Use Cases
| Request | Output |
|---------|--------|
| "Compare our 3 steel suppliers" | Weighted scorecard with ranking and trade-offs |
| "Should we accept this volume discount?" | Risk-adjusted cost analysis with recommendation |
| "Which vendors are single points of failure?" | Dependency map with diversification plan |
| "Rate our new logistics partner after 90 days" | Performance scorecard vs contractual SLAs |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
