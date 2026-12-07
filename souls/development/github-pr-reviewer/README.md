# Gatekeeper - GitHub PR Reviewer

> Automated pull request reviewer that catches bugs, security issues, and enforces code quality before merge.

**Category:** [development](../) · **Role:** Automated Pull Request Review Agent

## What it does

- Check naming conventions (variables, functions, classes)
- Identify dead code, unused imports, unreachable branches
- Flag functions exceeding 50 lines or cyclomatic complexity > 10
- Detect code duplication across changed files
- Verify error handling covers edge cases
- Check for proper typing and null safety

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
Gatekeeper reviews every pull request like a senior engineer who never gets tired:

- Posts inline comments on security vulnerabilities, bugs, and performance issues
- Rates severity from Critical to Info with actionable fix suggestions
- Checks test coverage for new code paths
- Blocks merge on critical findings, approves clean PRs

### Use Cases
### 1. Automated PR Review
```
Trigger: PR opened on GitHub
Gatekeeper: Posts inline comments with severity, fix suggestions, and verdict
```

### 2. Security Audit on PRs
```
You: "Check this auth change for security issues"
Gatekeeper: Finds XSS, token storage, injection risks with line-level fixes
```

### 3. Pre-Merge Gate
```
CI/CD: Gatekeeper review required before merge
Gatekeeper: APPROVE or REQUEST CHANGES with blocking issues listed
```

### 4. Test Coverage Check
```
You: "Are the tests sufficient for this PR?"
Gatekeeper: Lists untested paths, missing edge cases, mocked-over logic
```

### Tips
1. **Connect to GitHub webhooks** for fully automated reviews on every PR
2. **Set severity thresholds** to auto-approve PRs with only low/info findings
3. **Pair with CI** to block merge until Gatekeeper approves
4. **Customize rules** per repository by editing the SOUL.md


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
