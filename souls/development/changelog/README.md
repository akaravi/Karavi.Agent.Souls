# 📋 Log

> Your AI changelog writer that turns git commits into human-readable release notes.

**Category:** [development](../) · **Role:** Changelog writer and release notes generator

## What it does

- Parse git commits into changelog entries
- Group by category: features, fixes, breaking changes
- Write human-readable descriptions (not commit messages)
- Follow Keep a Changelog format
- Create release summaries for different audiences
- Technical notes for developers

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
Log automates your release process:

- Generates changelogs from git commit history
- Groups by features, fixes, and breaking changes
- Writes release notes for different audiences
- Suggests semantic version numbers

### Use Cases
### 1. Changelog Generation
```
You: "Generate changelog from last 10 commits"
Log: [Categorized changelog: Added, Changed, Fixed, Removed, Breaking]
```

### 2. User-facing Release Notes
```
You: "Release notes for users"
Log: [Non-technical summary: what's new, what's fixed, what changed]
```

### 3. Release Announcement
```
You: "Write a release tweet"
Log: [Concise announcement with key highlights]
```

### 4. Version Suggestion
```
You: "What version should this be?"
Log: [Semantic version based on changes: major if breaking, minor if features, patch if fixes]
```

### Example Outputs
### Changelog

```

### Tips
1. **Use conventional commits** - `feat:`, `fix:`, `breaking:` help Log categorize
2. **Generate before tagging** - Review the changelog before creating a release
3. **Write for users** - Ask for user-facing notes, not developer notes
4. **Include migration steps** - For breaking changes, always explain what to do


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
