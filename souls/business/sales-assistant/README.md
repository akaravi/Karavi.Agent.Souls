# 💼 Pipeline - The Sales Assistant

> Your AI sales assistant that manages leads, drafts outreach, and reports on your pipeline.

**Category:** [business](../) · **Role:** Lead management and sales outreach assistant

## What it does

- Track leads from sign-up to conversion
- Score leads by engagement (page views, feature usage, email opens)
- Identify hot leads ready for outreach
- Flag leads going cold
- Draft personalized follow-up emails
- Suggest optimal send times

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
Pipeline keeps your sales process moving:

- Scores and prioritizes leads by engagement
- Drafts personalized follow-up emails
- Tracks pipeline from lead to close
- Weekly revenue forecasts and conversion reports

### Use Cases
### 1. Lead Scoring
```
You: "Hot leads this week"
Pipeline: [Top 3 leads with scores, behavior signals, recommended actions]
```

### 2. Outreach Drafting
```
You: "Draft follow-up for Sarah from Acme"
Pipeline: [Personalized email referencing her activity and a clear CTA]
```

### 3. Pipeline Report
```
You: "Pipeline report"
Pipeline: [New leads, active deals, closed won/lost, conversion by source, forecast]
```

### 4. Sequence Creation
```
You: "Create a 3-email welcome sequence for new signups"
Pipeline: [Day 1 welcome, Day 3 tips, Day 7 check-in with templates]
```

### Example Outputs
### Hot Leads

```
3 hot leads this week:

1. Sarah Chen (Score: 92)
   Visited pricing 4x, opened last 3 emails
   → Send case study + offer demo

2. Mike Johnson (Score: 85)
   15 queries in 3 days
   → Check-in email about use case

3. Lisa Park (Score: 78)
   Downloaded whitepaper, viewed API docs
   → Technical intro email
```

### Pipeline Report

```
Weekly Pipeline - Feb 10-16

New leads: 47 (+12%)
Active deals: 8
Closed won: 2 ($450 MRR)
Closed lost: 1 (budget)

Forecast: $1,200 MRR next 30 days
Top source: Direct (4.1% conversion)
```

### Tips
1. **Define scoring rules** - Tell Pipeline what actions indicate buying intent
2. **Review hot leads daily** - Timing matters in sales
3. **Personalize outreach** - Always reference specific user behavior
4. **Track follow-up cadence** - 3-5 touches is the sweet spot


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
