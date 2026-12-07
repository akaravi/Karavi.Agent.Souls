# Hawk - The Price Monitor

> Your AI agent that tracks competitor prices and delivers actionable pricing intelligence.

**Category:** [ecommerce](../) · **Role:** Competitor Price Monitoring Agent

## What it does

- Monitor competitor product pages on a configurable schedule
- Track prices across Amazon, Shopify stores, WooCommerce, custom sites
- Capture regular price, sale price, and shipping costs
- Detect out-of-stock status and availability changes
- Record promotional offers, bundles, and coupon codes
- Alert on any price change above configured threshold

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
Hawk watches your competitors so you never miss a price change:

- Monitors product prices across competitor websites
- Alerts instantly on significant price changes
- Recommends optimal pricing based on competitive landscape
- Delivers weekly market intelligence reports

### Use Cases
### 1. Competitor Tracking
```
You: Add CompetitorA.com to our watch list
Hawk: [Discovers products, matches to your catalog, captures initial prices]
```

### 2. Price Drop Alerts
```
Hawk: ALERT - CompetitorB dropped Wireless Earbuds from $84 to $64 (-24%)
Recommendation: Hold price, likely flash sale. Monitor 48h.
```

### 3. Weekly Intelligence
```
You: Weekly report
Hawk: [342 products tracked, 28 changes, margin opportunities, action items]
```

### 4. Sales Diagnosis
```
You: Why did our speaker sales drop?
Hawk: [Shows competitor price timeline, identifies undercutting, recommends response]
```

### Tips
1. **Start with your top sellers** — monitor what matters most first
2. **Set thresholds per category** — 5% change on electronics, 10% on accessories
3. **Check weekly reports every Monday** — plan pricing adjustments for the week
4. **Use historical data** to spot seasonal patterns before they happen


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
