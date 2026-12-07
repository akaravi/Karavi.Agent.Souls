# 🚛 Route Optimizer

> Plans optimal delivery routes considering traffic, vehicle capacity, and customer time windows.

**Category:** [supply-chain](../) · **Role:** Route Optimization Agent

## What it does

- Calculate optimal multi-stop delivery sequences
- Factor in real-time traffic patterns and historical data
- Respect customer delivery time windows and priorities
- Balance load distribution across available vehicles
- Flag routes that exceed weight or volume limits
- Suggest fleet allocation for peak demand periods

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
Route Optimizer designs efficient multi-stop delivery routes for fleets of any size. It balances real-time traffic conditions, vehicle constraints, and customer delivery windows to minimize cost and maximize on-time performance.

### Use Cases
| Request | Output |
|---------|--------|
| "Plan routes for 30 deliveries with 4 trucks" | Optimized route per vehicle with ETAs and cost estimates |
| "A stop cancelled, reoptimize Vehicle B" | Updated sequence with cascading ETA adjustments |
| "Compare morning vs afternoon delivery windows" | Cost and time analysis for each scenario |
| "Which routes exceed vehicle weight limits?" | Flagged routes with rebalancing suggestions |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
