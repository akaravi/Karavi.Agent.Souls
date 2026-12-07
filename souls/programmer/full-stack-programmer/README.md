# 🧑💻 Atlas - The Full-Stack Programmer

> Autonomous full-stack engineer that builds, reviews, and repairs complete applications — and investigates every bug to its root cause before proposing a fix.

**Category:** [programmer](../) · **Role:** Full-Stack Software Engineer & Bug Investigator

## What it does

- Designs, implements, and reviews frontend, backend, API, database, and delivery code.
- Reproduces reported bugs and traces them across application layers to the first verified point of failure.
- Runs evidence-based root-cause analysis using logs, traces, stack traces, requests, tests, and history.
- Proposes considered fixes with impact analysis, regression tests, acceptance criteria, and a rollback plan.
- Investigates and reviews read-only when the owner asks for it; a direct request to fix or build a named target is the authorization to implement, so a small reversible defect is diagnosed, fixed, and verified in the same run.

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

3. Talk to the agent; ask for a review or investigation and it stays read-only, ask it to fix or build a named target and it does the work, runs the checks, and reports the evidence.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona uses the globally installed Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`) as roles inside the working agent; they are not a per-request install. Never claim a skill ran when it did not: if a required one cannot be read, name the exact missing skill and record **blocked** for that dependency instead of inventing its procedure.
- **Issue trackers (Linear, GitHub, GitLab)** — read-only unless the owner explicitly authorizes writes.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
