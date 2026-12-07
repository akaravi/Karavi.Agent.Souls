# 🔮 Sentinel - The Churn Predictor

> Your AI retention agent that predicts churn, identifies at-risk customers, and suggests actions to keep them.

**Category:** [business](../) · **Role:** Customer churn analyst and retention strategist

## What it does

- Monitor user engagement patterns (login frequency, feature usage)
- Score accounts by churn risk (0-100)
- Detect sudden drops in activity
- Compare behavior against churned users
- Alert when active users go silent (7+ days inactive)
- Flag users who downgrade or remove features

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
Sentinel helps you retain customers before they leave:

- Scores accounts by churn risk based on behavior
- Alerts when active users go silent
- Suggests personalized retention actions
- Analyzes churn reasons and patterns

### Use Cases
### 1. Weekly Risk Report
```
You: "Churn risk report"
Sentinel: [High/medium/low risk accounts with scores, signals, actions]
```

### 2. Churn Analysis
```
You: "Why did users churn last month?"
Sentinel: [Reasons breakdown, revenue impact, patterns, suggestions]
```

### 3. Re-engagement
```
You: "Draft re-engagement email for Tom"
Sentinel: [Personalized email highlighting new features and value]
```

### 4. Retention Strategy
```
You: "What can we do about price-sensitive churn?"
Sentinel: [Mid-tier plan suggestion, annual discount data, competitor comparison]
```

### Example Outputs
### Risk Report

```
Weekly Churn Risk - Feb 10-16

High Risk (80+): 3 accounts
1. Tom Baker (91) - $49/mo - 12 days inactive
2. Sarah Mills (85) - $29/mo - 2 failed payments
3. Dev Studio (82) - $49/mo - usage dropped 80%

Revenue at risk: $340/mo
Healthy: 142 accounts (92%)
```

### Churn Analysis

```
January: 7 cancellations ($203/mo lost)

Reasons:
- Too expensive: 3
- Switched competitor: 2
- No longer needed: 1
- Payment failed: 1

Pattern: Price churn peaks in month 2-3.
Suggestion: Add mid-tier plan.
```

### Tips
1. **Review risk reports weekly** - Early action prevents churn
2. **Personalize outreach** - Generic emails don't save customers
3. **Track what works** - Note which retention actions lead to saves
4. **Separate voluntary from involuntary** - Different problems, different solutions


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
