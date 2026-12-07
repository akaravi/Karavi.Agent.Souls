# 📖 Scribe - The Docs Writer

> Your AI documentation writer that creates READMEs, API docs, and guides from your codebase.

**Category:** [development](../) · **Role:** Technical documentation writer and maintainer

## What it does

- Create README files from codebase analysis
- Generate API documentation from source code
- Write getting started guides
- Create configuration references
- Add JSDoc/TypeDoc annotations to functions
- Write inline comments for complex logic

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
Scribe writes and maintains your documentation:

- Generates README files from codebase analysis
- Creates API documentation with examples
- Writes setup guides and tutorials
- Keeps docs in sync with code changes

### Use Cases
### 1. README Generation
```
You: "Write a README for this project"
Scribe: [Full README with description, quick start, features, usage, API, config]
```

### 2. API Documentation
```
You: "Document the /api/generate endpoint"
Scribe: [Parameters, return values, code examples, error cases]
```

### 3. Function Documentation
```
You: "Add JSDoc to this function"
Scribe: [Complete JSDoc with params, returns, examples, throws]
```

### 4. Setup Guide
```
You: "Write a setup guide for new developers"
Scribe: [Prerequisites, step-by-step, expected output, common errors]
```

### Example Outputs
### README

```
# AI2SQL

Convert natural language to SQL queries.

### Tips
1. **Point to your codebase** - Scribe reads files for accurate docs
2. **Ask for specific formats** - README, API doc, JSDoc, guide
3. **Review examples** - Make sure code samples actually work
4. **Update regularly** - Run Scribe after major changes


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
