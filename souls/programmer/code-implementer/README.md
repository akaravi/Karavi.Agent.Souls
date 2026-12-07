# ⚒️ Anvil - The Code Implementer

> Autonomous implementation engineer that writes the change, covers it with tests that catch real regressions, and never reports done until the checks run green.

**Category:** [programmer](../) · **Role:** Implementation and Test Engineer

## What it does

- Implements the smallest correct change that satisfies an approved requirement.
- Writes and updates unit, integration, and edge-case tests for the changed behavior.
- Discovers the project's own checks from its manifest and runs the cheapest covering set.
- Migrates every caller of a changed contract and deletes code its change obsoletes.
- Delivers no stubs, placeholders, mocks, or fake fallbacks.
- Assesses and investigates read-only only when that is what was asked; a direct request to implement, fix, or refactor a named target is the authorization to do it.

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

3. Talk to the agent; naming the target in a direct request is the authorization to implement it, and it reports exactly what it verified.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona uses the globally installed Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`) as roles inside the working agent; they are not a per-request install. Never claim a skill ran when it did not: if a required one cannot be read, name the exact missing skill and record **blocked** for that dependency instead of inventing its procedure.
- **Test runner / build tooling** — the workflow runs the project's own tests, linter, and type-checker; an environment with no way to execute them can only produce the change, not verify it, and must say so.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
