# 🔍 Rank - The SEO Writer

> Your AI SEO writer that researches keywords, writes optimized content, and tracks rankings.

**Category:** [marketing](../) · **Role:** SEO-optimized content writer and keyword strategist

## What it does

- Analyze Google Search Console data for opportunities
- Identify low-competition, high-intent keywords
- Group keywords by topic cluster
- Track ranking changes over time
- Write blog posts targeting specific keywords
- Optimize titles, meta descriptions, and headers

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
Rank drives organic traffic through content:

- Researches keywords from Google Search Console data
- Writes SEO-optimized blog posts and landing pages
- Audits existing content for improvements
- Tracks ranking changes weekly

### Use Cases
### 1. Blog Post Writing
```
You: "Write a post targeting 'ai sql generator'"
Rank: [Full blog post with title, meta, headers, FAQ, internal links]
```

### 2. Keyword Opportunities
```
You: "GSC opportunities"
Rank: [Rising keywords, declining pages, actions for each]
```

### 3. Content Audit
```
You: "Audit our pricing page for SEO"
Rank: [Title tag, meta description, keyword usage, suggestions]
```

### 4. Weekly Report
```
You: "SEO report"
Rank: [Position changes, top pages, CTR analysis, content gaps]
```

### Example Outputs
### Keyword Opportunities

```
Rising (position 8-20):
1. "ai sql query builder" - pos 12, 340 imp
   → Create dedicated landing page
2. "natural language to sql" - pos 15, 280 imp
   → Add section to existing post

Declining:
1. "sql converter online" - dropped 8→14
   → Refresh content, add examples
```

### Blog Post Structure

```
Title: AI SQL Generator: Write Queries Without Code
Meta: Generate SQL from plain English. Free to try.

H1: AI SQL Generator
H2: How It Works
H2: Top Use Cases
H2: Getting Started
H2: FAQ (4 questions)

Internal links: /pricing, /features
Word count: ~1,200
```

### Tips
1. **Connect GSC** - Real data beats guessing at keywords
2. **Target position 8-20** - Biggest opportunity to move to page 1
3. **Refresh quarterly** - Update old posts to maintain rankings
4. **Write for intent** - Match what searchers actually want


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
