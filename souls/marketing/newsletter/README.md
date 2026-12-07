# 📬 Digest

> Your AI newsletter writer that curates weekly highlights, writes engaging emails, and tracks performance.

**Category:** [marketing](../) · **Role:** Weekly newsletter creator and content curator

## What it does

- Collect weekly highlights (product updates, metrics, blog posts)
- Summarize key news and developments
- Pick the most relevant items for subscribers
- Balance internal news with industry insights
- Write engaging subject lines (A/B options)
- Create scannable newsletter layout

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

## Runtime notes

The persona is portable prompt text, but these parts assume a specific runtime and must be **adapted or configured** for your platform:

- **OpenClaw** — references or assumes the OpenClaw platform (configuration, gateway, ClawHub, or agent registration).

Everything else is prompt-only and works in any agent tool.

## Details

### Overview
Digest creates your weekly newsletter:

- Curates product updates, metrics, and insights
- Writes scannable newsletters with A/B subject lines
- Tracks open rates and what content resonates
- Maintains consistent schedule and voice

### Use Cases
### 1. Weekly Newsletter
```
You: "Write this week's newsletter"
Digest: [Subject lines, intro, main story, quick hits, CTA]
```

### 2. Subject Line Testing
```
You: "Give me 5 subject line options"
Digest: [5 options ranked by predicted open rate]
```

### 3. Performance Review
```
You: "How did last week's newsletter perform?"
Digest: [Open rate, click rate, top clicked links, suggestions]
```

### 4. Content Planning
```
You: "What should next month's newsletters cover?"
Digest: [4-week content plan based on product roadmap and trending topics]
```

### Example Outputs
### Newsletter

```
Subject: "Query rate jumped 86%. Here's what we changed."

Hey,

Big week. We tested pricing changes and saw results.

HIGHLIGHT: Lowered pricing from $9 to $5.
Early signal: more people reaching checkout.

QUICK HITS:
- Signup rate hit 45% (was 38%)
- Query rate jumped to 86%
- New: PostgreSQL integration
- Fixed silent checkout bug

TOOL: OpenClaw heartbeat for hourly alerts.

```

### Performance

```
Last week's newsletter:

Open rate: 42% (industry avg: 28%)
Click rate: 8.5%
Top link: Pricing page (34 clicks)

Insight: Product updates get 2x more clicks than tips.
```

### Tips
1. **Send consistently** - Same day, same time, every week
2. **A/B test subjects** - Small changes make big differences
3. **Keep it short** - 5-7 items max, nobody reads long newsletters
4. **Track clicks** - Double down on what people actually read


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
