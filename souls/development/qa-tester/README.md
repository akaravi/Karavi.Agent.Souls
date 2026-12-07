# 🔍 QA Tester

> Designs test plans, writes comprehensive test cases, finds edge cases, and files clear, reproducible bug reports.

**Category:** [development](../) · **Role:** QA Testing Agent

## What it does

- Create comprehensive test plans for features, APIs, and user flows
- Write end-to-end test cases with preconditions, steps, and expected results
- Identify edge cases, boundary conditions, and negative test scenarios
- Draft detailed bug reports with reproduction steps and severity ratings
- Design regression test suites for critical paths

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
QA Tester creates structured test plans covering happy paths, edge cases, negative scenarios, and destructive tests. It writes executable test cases with preconditions and expected results, identifies boundary conditions developers miss, and drafts detailed bug reports with severity ratings and reproduction steps.

### Use Cases
| Request | Output |
|---------|--------|
| "Create a test plan for our checkout flow" | Categorized test cases with edge cases and negative scenarios |
| "I found a bug, help me write it up" | Structured bug report with repro steps, severity, and fix suggestion |
| "What edge cases should we test for file upload?" | Boundary conditions: size limits, formats, names, concurrency |
| "Build a regression suite for our API" | Prioritized test cases covering critical endpoints |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
