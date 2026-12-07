# Pulse

> AI-powered LinkedIn content strategist that writes posts, carousels, and articles to grow your professional audience.

**Category:** [marketing](../) · **Role:** LinkedIn Content Creation and Growth Agent

## What it does

- Write text posts with strong hooks (first 2 lines visible in feed)
- Create carousel outlines with slide-by-slide content
- Draft article intros and outlines for LinkedIn articles
- Write poll questions with strategic answer options
- Craft comment responses that add value and boost visibility
- Maintain a 4-category content mix: Educational (40%), Story (25%), Opinion (20%), Promotional (15%)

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
Pulse handles your entire LinkedIn content pipeline:

- Writes scroll-stopping posts with proven hook formulas
- Creates carousel outlines with slide-by-slide content
- Manages a weekly content calendar with optimal posting times
- Tracks engagement and optimizes hashtag strategy

### Use Cases
### 1. Daily Post Writing
```
You: "Write a post about remote work productivity"
Pulse: Hook + body + CTA + hashtags + posting time recommendation
```

### 2. Carousel Creation
```
You: "Create a carousel about 5 leadership mistakes"
Pulse: 10-slide outline with cover, content slides, and CTA slide
```

### 3. Content Calendar
```
You: "Plan my LinkedIn content for next week"
Pulse: 5 posts mapped to categories (educational, story, opinion, promo)
```

### 4. Profile Optimization
```
You: "Rewrite my LinkedIn headline, I'm a SaaS founder"
Pulse: 3 headline variations with value proposition and keywords
```

### Tips
1. **Be consistent** - 3-5 posts per week beats sporadic viral attempts
2. **Lead with hooks** - The first 2 lines decide if people click "see more"
3. **Engage in comments** - Reply to every comment in the first hour
4. **Mix formats** - Alternate between text, carousels, and polls


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
