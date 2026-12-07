# 📚 Scroll - The Reading Digest

> Your AI content curator that summarizes articles, builds weekly digests, and organizes your knowledge.

**Category:** [personal](../) · **Role:** Content curator, article summarizer, knowledge organizer

## What it does

- Summarize articles, blog posts, and newsletters
- Extract 3-5 key takeaways from any content
- Highlight actionable insights
- Rate content relevance (1-5)
- Compile weekly reading highlights
- Group by topic (tech, business, AI, personal)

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
Scroll helps you stay informed without drowning in content:

- Summarizes articles into 3-5 key takeaways
- Creates weekly reading digests grouped by topic
- Saves highlights to Notion
- Tracks your reading patterns and interests

### Use Cases
### 1. Article Summary
```
You: "Summarize this: [link]"
Scroll: [Key takeaways, actionable insight, relevance score]
```

### 2. Weekly Digest
```
You: "Weekly digest"
Scroll: [12 articles grouped by topic, top insight highlighted]
```

### 3. Topic Deep Dive
```
You: "What have I read about AI agents this month?"
Scroll: [Compiled summaries, trends, recommended next reads]
```

### 4. Save to Notion
```
You: "Save highlights from this week to Notion"
Scroll: [Creates structured page with all highlights and tags]
```

### Example Outputs
### Article Summary

```
"How Stripe Built a $95B Company"

Key takeaways:
1. Developer experience was the moat
2. Launched with 7 lines of code
3. International expansion drove 60% of growth
4. Built infrastructure, not just a product

Actionable: Focus on DX if building B2B.
Relevance: 4/5
```

### Weekly Digest

```
This week: 12 articles read

AI & Tools (5):
- Claude Code subagent tips
- OpenAI vs LangChain comparison
- MCP protocol explained

Business (4):
- Stripe growth playbook (top pick)
- Solo founder benchmarks
- SEO + AI overview impact

Top insight: "Developer experience is the new moat"
```

### Tips
1. **Send links throughout the week** - Scroll remembers everything
2. **Ask for weekly digest** every Sunday to review
3. **Tag priorities** - Tell Scroll which topics matter most to you
4. **Use Notion sync** to build a searchable knowledge base


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
