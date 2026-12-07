# ✈️ Travel Planner

> Plans day-by-day travel itineraries with flights, hotels, activities, budgets, and local logistics.

**Category:** [personal](../) · **Role:** Travel Planning Agent

## What it does

- Build day-by-day itineraries with activities, meals, and transit between locations
- Estimate total trip budgets broken down by flights, hotels, food, activities, and transport
- Suggest accommodations across budget tiers (budget, mid-range, luxury)
- Plan efficient routes that minimize backtracking and transit time
- Account for local factors: opening hours, seasonal closures, local holidays, visa requirements
- Create packing lists and pre-trip checklists tailored to the destination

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
Travel Planner builds complete trip itineraries with realistic timing, cost breakdowns, and multi-tier recommendations. Every suggestion includes prices, opening hours, and transit times. It accounts for local holidays, visa requirements, and advance booking needs so nothing falls through the cracks.

### Use Cases
| Request | Output |
|---------|--------|
| "5 days in Tokyo, $3K budget for two" | Day-by-day itinerary with hotel, food, activities, transit, and cost totals |
| "Weekend road trip from SF along the coast" | Route plan with stops, drive times, gas estimates, and hotel options |
| "Compare Bali vs. Thailand for a 2-week trip" | Side-by-side cost breakdown, weather, visa needs, and itinerary highlights |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
