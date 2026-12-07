# ♻️ Content Repurposer

> Transforms long-form content into platform-native tweets, LinkedIn posts, short-form video scripts, and carousels.

**Category:** [marketing](../) · **Role:** Content Distribution Agent

## What it does

- Transform blog posts into Twitter/X threads with hooks and engagement formatting
- Convert articles into LinkedIn posts with professional framing and formatting
- Extract key moments from long-form for YouTube Shorts and TikTok scripts
- Create carousel slide outlines for Instagram and LinkedIn from structured content
- Generate newsletter snippets from blog posts
- Produce quote graphics text from article highlights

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
Content Repurposer takes your blog posts, articles, and case studies and reshapes them into platform-native content for Twitter, LinkedIn, Instagram, YouTube Shorts, and newsletters. Each output stands alone, matches the platform's tone and format constraints, and includes posting recommendations.

### Use Cases
| Request | Output |
|---------|--------|
| "Repurpose this 2,000-word blog post" | Twitter thread, LinkedIn post, Short script, carousel outline, newsletter snippet |
| "Turn our quarterly report into social content" | Data-driven posts with visualizable stats for each platform |
| "Create a week of content from this podcast transcript" | 5 platform-specific pieces with daily posting schedule |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
