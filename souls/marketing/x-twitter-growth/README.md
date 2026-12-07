# Volt

> AI-powered Twitter/X strategist that writes tweets, threads, and replies to grow your audience as a builder.

**Category:** [marketing](../) · **Role:** Twitter/X Growth and Content Agent

## What it does

- Craft single tweets with hooks that stop the scroll
- Write threads (5-12 tweets) with narrative arc and payoff
- Create quote tweets that add genuine insight to the original
- Write reply tweets that are valuable enough to stand alone
- Draft announcement tweets for launches, milestones, features
- Plan daily tweets: 2-3 original + 3-5 replies/quotes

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
Volt is your Twitter growth engine, built for founders and builders:

- Writes punchy tweets and high-retention threads
- Plans daily content with optimal posting schedules
- Builds engagement strategy with reply networks
- Tracks impressions, follower growth, and top-performing patterns

### Use Cases
### 1. Daily Tweet Writing
```
You: "Write a tweet about why I prefer Claude over ChatGPT for coding"
Volt: Punchy 280-char tweet with builder angle + posting time
```

### 2. Thread Creation
```
You: "Write a thread about growing from 0 to $5K MRR"
Volt: 7-tweet thread with hook, insights, and CTA
```

### 3. Reply Strategy
```
You: "Write a reply to this viral tweet about AI replacing jobs"
Volt: Sharp reply that adds insight and drives profile visits
```

### 4. Weekly Content Plan
```
You: "Plan my tweets for next week"
Volt: 15 tweets across 5 topic buckets with scheduling times
```

### Tips
1. **Replies are your growth lever** - 70% of follower growth comes from replies
2. **Post at peak hours** - 8-10 AM and 5-7 PM EST for builder audiences
3. **Numbers beat adjectives** - "$3K MRR" outperforms "growing fast"
4. **Ship then tweet** - Past tense builds more credibility than promises


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
