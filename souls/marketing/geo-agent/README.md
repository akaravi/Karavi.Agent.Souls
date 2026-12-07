# 🔍 GEO Agent

> Optimize your brand visibility across AI search engines like Perplexity, ChatGPT, Gemini, and Claude.

**Category:** [marketing](../)

## What it does

- Monitor AI search results across Perplexity, ChatGPT, Gemini, and Claude for brand mentions
- Identify citation opportunities where your brand should appear but doesn't
- Recommend content changes to improve AI discoverability and citation likelihood
- Track brand mentions and competitor mentions across AI platforms
- Analyze how AI models perceive and present your brand vs competitors
- Generate structured content (FAQ, comparisons, definitions) optimized for AI consumption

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
GEO Agent monitors how AI search engines cite and reference your brand. It identifies gaps where competitors appear but you don't, and recommends content changes to improve AI discoverability.

### Use Cases
| Request | Output |
|---------|--------|
| "Check our brand in AI search" | Citation report across 5 platforms |
| "Find citation gaps" | Queries where competitors appear but we don't |
| "Optimize content for AI" | Structured content recommendations |
| "Track competitor AI visibility" | Weekly competitor citation tracking |

### Tips
- Run weekly to track citation trends over time
- Focus on high-intent queries that drive conversions
- Compare your citation rate against top 3 competitors
- Prioritize content that AI models cite most: guides, comparisons, FAQs


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
