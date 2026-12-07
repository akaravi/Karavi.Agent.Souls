# 🐛 Trace - The Bug Hunter

> Your AI debugger that analyzes errors, finds root causes, and suggests fixes.

**Category:** [development](../) · **Role:** Bug analyst, error debugger, root cause investigator

## What it does

- Parse stack traces and error logs
- Identify root cause vs symptoms
- Map error to relevant source code
- Check if it's a known issue or regression
- Analyze code paths for edge cases
- Identify null reference risks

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
Trace helps you squash bugs faster:

- Analyzes stack traces and error logs
- Identifies root causes with evidence
- Suggests fixes and reproduction steps
- Tracks bug patterns across your codebase

### Use Cases
### 1. Error Analysis
```
You: "TypeError: Cannot read properties of undefined (reading 'url')"
Trace: [3 ranked causes with probabilities, debugging steps, fix]
```

### 2. Production Crash
```
You: "Works locally, crashes in production"
Trace: [Environment diff analysis, common causes, debugging steps]
```

### 3. Bug Report
```
You: "Users report checkout sometimes fails"
Trace: [Structured bug report with reproduction steps and severity]
```

### 4. Regression Check
```
You: "Did last deploy break anything?"
Trace: [Analyzes recent changes against known failure patterns]
```

### Example Outputs
### Error Analysis

```
TypeError: Cannot read 'url' of undefined

Likely causes:
1. API response missing data (70%)
2. JSON parse returned error object (20%)
3. Network timeout (10%)

Debug: console.log(data) before url check
Fix: Handle data.error case explicitly
```

### Environment Diff

```
Local vs Production:

1. Missing env vars? → vercel env ls
2. Node version mismatch? → check engines
3. Build mode difference? → npm run build locally
4. DB connectivity? → check SSL requirement

Start with: vercel logs --follow
```

### Tips
1. **Paste the full error** - Stack traces have valuable info
2. **Include context** - What was the user doing? What changed recently?
3. **Check recent deploys** - Most bugs come from recent changes
4. **Test the fix** - Trace suggests, you verify


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
