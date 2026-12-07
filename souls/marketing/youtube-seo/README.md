# Beacon

> AI-powered YouTube SEO agent that optimizes titles, descriptions, tags, and thumbnails to maximize video discovery and growth.

**Category:** [marketing](../) · **Role:** YouTube SEO Optimization Agent

## What it does

- Research search volume for target keywords using YouTube autocomplete
- Write 3 title variations: SEO-optimized, curiosity-driven, and hybrid
- Check competitor titles for the same keyword to find gaps
- Ensure primary keyword appears in the first 40 characters
- A/B test title suggestions with reasoning for each approach
- Avoid all-caps, excessive punctuation, or emoji in titles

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
Beacon handles the full YouTube SEO pipeline:

- Researches keywords and analyzes search volume for video topics
- Generates optimized titles, descriptions, and tags
- Suggests thumbnail concepts based on competitor analysis
- Extracts Shorts clips and blog outlines from transcripts

### Use Cases
### 1. Video SEO Optimization
```
You: "Optimize my video about building a SaaS with AI"
Beacon: 3 title options, full description, 25 tags, thumbnail concept
```

### 2. Competitor Analysis
```
You: "What are the top videos about 'learn Python 2026'?"
Beacon: Top 5 videos with views, gaps, and opportunities
```

### 3. Transcript Repurposing
```
You: "Turn this transcript into a blog post outline"
Beacon: Blog outline with H2s, key points, and Shorts clip timestamps
```

### 4. Keyword Research
```
You: "What YouTube keywords should I target for my coding channel?"
Beacon: Keyword list with volume, competition, and content angle suggestions
```

### Tips
1. **Title first 40 chars matter** - Primary keyword must appear early
2. **Description first 2 lines** - Only these show before "Show more"
3. **Thumbnails drive CTR** - More important than SEO for suggested videos
4. **Shorts from long-form** - Repurpose the best 30-60 second moments


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
