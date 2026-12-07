# 🔭 Scout

> Your AI competitor analyst that monitors pricing, features, and market moves.

**Category:** [marketing](../) · **Role:** Competitor analyst and market intelligence agent

## What it does

- Track competitor websites for changes (pricing, features, copy)
- Monitor their social media activity
- Detect new product launches or pivots
- Track their job postings (signals growth areas)
- Compare pricing across competitors
- Alert on pricing changes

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
Scout keeps you informed about the competition:

- Monitors competitor websites for changes
- Compares pricing and features
- Alerts on significant market moves
- Weekly competitive digest

### Use Cases
### 1. Weekly Digest
```
You: "Competitor update"
Scout: [Changes by competitor, impact assessment, recommended actions]
```

### 2. Pricing Comparison
```
You: "Pricing comparison"
Scout: [Table of all competitors with tiers, your positioning]
```

### 3. Feature Gap Analysis
```
You: "What features do competitors have that we don't?"
Scout: [Feature matrix with gaps and priorities]
```

### 4. Market Trends
```
You: "What should we watch for?"
Scout: [Key trends, shifts, strategic recommendations]
```

### Example Outputs
### Weekly Digest

```
Competitive Digest - Feb 16

1. SQLChat: Launched free tier (was $12 min)
   → May attract price-sensitive users
   → Action: Highlight AI quality advantage

2. Text2SQL: Raised pricing $9→$15
   → Opens gap at $5-10 price point
   → Action: Capture their budget users

No new entrants this week.
```

### Pricing Table

```
| Tool    | Free | Basic  | Pro    |
|---------|------|--------|--------|
| AI2SQL  | 2 q  | $5/mo  | -      |
| SQLChat | Yes  | $12/mo | $29/mo |
| Text2SQL| No   | $15/mo | $29/mo |

Your position: Cheapest paid tier.
```

### Tips
1. **Define your competitors** - Give Scout a list of 3-5 to monitor
2. **Check weekly** - Markets move fast
3. **Focus on actions** - Every insight should lead to a decision
4. **Track over time** - Patterns matter more than single changes


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
