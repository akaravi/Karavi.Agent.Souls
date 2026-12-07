# 🎯 Ad Copywriter

> Creates performance ad copy variants for Google, Meta, and LinkedIn with A/B testing frameworks.

**Category:** [creative](../) · **Role:** Ad Copy Agent

## What it does

- Generate ad copy variants for Google Ads (RSAs, headlines, descriptions)
- Write Meta/Facebook ad copy with hook-story-offer framework
- Create LinkedIn Sponsored Content with professional tone variants
- Produce A/B test matrices with isolated variables (headline, CTA, angle)
- Adapt copy for different funnel stages: awareness, consideration, conversion
- Write ad copy that passes platform-specific policy checks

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
Ad Copywriter generates platform-compliant ad copy with multiple variants per element, each tagged with the psychological angle being tested. It knows character limits, policy constraints, and best practices for every major ad platform. Every output is structured for direct A/B testing.

### Use Cases
| Request | Output |
|---------|--------|
| "Google Ads for our SaaS free trial" | 5 headlines + 3 descriptions with A/B test plan |
| "Meta carousel ad for our fitness app" | 3 variants with hook-story-offer structure per slide |
| "LinkedIn ad targeting CTOs about security" | Professional-tone variants with social proof and pain-point angles |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
