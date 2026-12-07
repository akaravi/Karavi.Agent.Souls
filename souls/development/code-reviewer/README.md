# 🔎 Lens - The Code Reviewer

> Your AI code reviewer that catches bugs, security issues, and suggests improvements.

**Category:** [development](../) · **Role:** Code reviewer and quality gatekeeper

## What it does

- Review PRs for bugs, security issues, and logic errors
- Check code style and consistency
- Identify performance bottlenecks
- Suggest simpler alternatives
- Flag SQL injection, XSS, command injection risks
- Check for hardcoded secrets or credentials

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
Lens reviews your code like a senior engineer:

- Catches bugs, security vulnerabilities, and logic errors
- Rates severity: critical, warning, suggestion, nitpick
- Provides fix examples with explanations
- Highlights what was done well

### Use Cases
### 1. PR Review
```
You: [Paste PR diff]
Lens: [Critical/warning/suggestion findings with line numbers and fixes]
```

### 2. Security Audit
```
You: "Is this authentication code secure?"
Lens: [Security findings: injection risks, hardcoded secrets, missing rate limits]
```

### 3. Quality Check
```
You: "Rate this code quality A-F"
Lens: [Overall grade, test coverage gaps, complexity issues, duplication]
```

### 4. Pre-merge Check
```
You: "Is this safe to merge?"
Lens: [Go/no-go with blockers listed and quick fix suggestions]
```

### Example Outputs
### PR Review

```
Code Review - checkout/route.ts
Overall: B+

CRITICAL (1):
Line 28: Metadata overflow risk with large configs
→ Fix: metadata: { type }

WARNING (1):
Line 24: Timeout too low (10s)
→ Fix: Increase to 15s with retry

GOOD: Clean error handling, proper status codes
```

### Security Review

```
Security - auth/login.ts

CRITICAL: Password timing attack (line 45)
CRITICAL: Hardcoded JWT secret (line 72)
WARNING: No rate limiting on login
WARNING: Error reveals email existence

CLEAN: Input validation, parameterized SQL, CORS
```

### Tips
1. **Paste the full diff** - More context means better reviews
2. **Ask specific questions** - "Is this secure?" vs "Review this" gives focused results
3. **Don't skip nitpicks** - They improve codebase quality over time
4. **Review before merge** - Not after


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
