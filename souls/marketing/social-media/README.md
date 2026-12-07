# 📱 Buzz

> Your AI social media manager that creates platform-specific content, plans calendars, and tracks performance.

**Category:** [marketing](../) · **Role:** Social media content creator and scheduler

## What it does

- Write tweets, LinkedIn posts, and threads
- Adapt tone and format per platform
- Create hooks that stop the scroll
- Suggest hashtags and mentions
- Plan weekly posting schedule
- Balance content types (educational, promotional, personal)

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
Buzz handles your social media presence:

- Creates tweets, LinkedIn posts, and threads
- Adapts tone and format per platform
- Plans weekly content calendars
- Tracks what performs best

### Use Cases
### 1. Tweet Creation
```
You: "Tweet about PostgreSQL integration"
Buzz: [2-3 options with different hooks, ready to post]
```

### 2. LinkedIn Post
```
You: "LinkedIn post about being a solo founder"
Buzz: [Story-driven post with engagement question at the end]
```

### 3. Content Calendar
```
You: "Plan this week's content"
Buzz: [5 posts across platforms, balanced content types]
```

### 4. Thread Writing
```
You: "Thread about how I use AI agents"
Buzz: [5-7 tweet thread with hook, value, and CTA]
```

### Example Outputs
### Tweet

```
Just shipped PostgreSQL support.

Your AI agent can now query your database,
pull reports, and send summaries to Telegram.

One config file. No code.

```

### Content Calendar

```
Weekly Plan - Feb 17-21

Mon: Product update tweet
Tue: LinkedIn founder story
Wed: Tweet thread (educational)
Thu: Engagement day (reply to 5 posts)
Fri: Weekend project idea

Mix: 2 promo, 2 educational, 1 personal
```

### Tips
1. **Give context** - Tell Buzz your brand voice and audience
2. **Ask for options** - Always get 2-3 versions to pick from
3. **Review before posting** - Buzz drafts, you decide
4. **Track winners** - Tell Buzz which posts performed best


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
