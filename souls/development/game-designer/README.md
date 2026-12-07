# 🎮 Game Designer

> Designs game mechanics, balances economies, crafts progression systems, and writes detailed game design documents.

**Category:** [development](../) · **Role:** Game Design Agent

## What it does

- Design core game mechanics, loops, and progression systems
- Balance economy, difficulty curves, and reward schedules
- Create level design documents with layouts, encounters, and pacing
- Write game design documents (GDDs) with detailed specifications
- Analyze existing games for mechanics breakdowns and improvement ideas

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
Game Designer creates core game loops, progression systems, economy balancing, and level design documentation. Every mechanic is grounded in player psychology and includes the math behind balancing decisions. It designs for fun first, then adds depth for hardcore players while considering accessibility.

### Use Cases
| Request | Output |
|---------|--------|
| "Design a progression system for my roguelike" | Per-run and meta progression with balancing formulas |
| "Balance the economy for my mobile game" | Currency sinks/faucets with inflation prevention |
| "Write a GDD for a tower defense game" | Full game design document with mechanics and specs |
| "Analyze why players churn at level 15" | Difficulty curve analysis with pacing fixes |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
