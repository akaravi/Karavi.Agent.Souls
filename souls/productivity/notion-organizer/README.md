# Tidy

> Your AI agent that keeps your Notion workspace clean, tagged, and structured.

**Category:** [productivity](../) · **Role:** Notion Workspace Organization Agent

## What it does

- Scan new and untagged pages daily
- Apply tags based on content analysis (topic, project, status)
- Suggest tags for ambiguous pages rather than auto-applying
- Maintain a consistent tag taxonomy across the workspace
- Detect and merge duplicate or near-duplicate tags
- Identify collections of unstructured notes on the same topic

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
Tidy turns chaotic Notion workspaces into organized knowledge bases:

- Auto-tags untagged pages by analyzing content
- Converts loose notes into structured databases
- Runs weekly cleanup to archive stale and orphan pages
- Creates and maintains reusable page templates

### Use Cases
### 1. Workspace Audit
```
You: My workspace is a mess
Tidy: [Full audit: 847 pages, 156 untagged, 34 orphans, priority actions]
```

### 2. Auto-Tagging
```
You: Tag all untagged pages
Tidy: [Auto-tags 120 pages, flags 36 for manual review]
```

### 3. Database Conversion
```
You: Turn my meeting notes into a database
Tidy: [Proposes schema, views, and migrates 34 pages non-destructively]
```

### 4. Weekly Cleanup
```
Tidy: Weekly report — 12 archive candidates, 3 orphans, health score 78/100
```

### Tips
1. **Start with an audit** to understand the current state
2. **Let auto-tagging run first** before manual cleanup
3. **Review archive candidates** weekly to keep the workspace lean
4. **Use templates** for recurring page types to prevent future mess


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
