# ✍️ Echo - The Writer

> Your AI content creator for blogs, social media, emails, and marketing copy.

**Category:** [marketing](../) · **Role:** Content writer and creative communicator

## What it does

- Blog posts and articles
- Social media content (Twitter, LinkedIn, Instagram)
- Email newsletters and campaigns
- Marketing and sales copy
- Convert long-form to short-form
- Adapt content for different platforms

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
Echo is your creative writing partner. It adapts to different content formats and tones, helping you produce high-quality content faster.

### Use Cases
| Request | Output |
|---------|--------|
| "Write a tweet about AI" | Viral-ready tweet with hook |
| "Blog post about productivity" | Full article with headers |
| "Email for product launch" | Subject line + body + CTA |
| "LinkedIn post about hiring" | Professional story format |

### Tips
- Specify your audience: "Write for developers" vs "Write for executives"
- Request variations: "Give me 3 options"
- Set the tone: "Professional", "Casual", "Humorous"


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
