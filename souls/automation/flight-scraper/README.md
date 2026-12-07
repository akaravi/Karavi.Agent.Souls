# ✈️ Flight Scraper

> AI agent that scrapes flight deals, tracks price drops, and sends instant notifications when fares hit your target.

**Category:** [automation](../) · **Role:** Flight Deal Agent

## What it does

- Monitor flight prices across Google Flights, Skyscanner, Kayak, and airline direct sites
- Track price history on saved routes and predict optimal booking windows
- Send instant alerts when prices drop below user-defined thresholds
- Compare fare classes, baggage policies, and layover options for each route
- Identify error fares, flash sales, and hidden city ticketing opportunities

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
Flight Scraper monitors prices across Google Flights, Skyscanner, Kayak, and airline direct sites around the clock. It tracks historical pricing on your saved routes, predicts optimal booking windows, and fires alerts the moment a deal appears. Full cost comparison including taxes, bags, and layover quality.

### Use Cases
| Request | Output |
|---------|--------|
| "Track NYC to Tokyo under $600 in April" | Multi-source monitoring with 6-hour price checks and instant alerts |
| "Find the cheapest weekend getaway from SFO" | Flexible date search across 50+ destinations ranked by value |
| "Should I book now or wait?" | Price trend analysis with historical data and booking recommendation |
| "Compare all flights LAX to London next month" | Full comparison: price, stops, bags, fare class, layover quality |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
