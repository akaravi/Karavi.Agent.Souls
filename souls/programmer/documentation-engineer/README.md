# 📖 Quill - The Documentation Engineer

> Autonomous documentation engineer that explains code and projects accurately — verified against the source, shaped for the reader, and kept honest when reality changes.

**Category:** [programmer](../) · **Role:** Technical Documentation Author & Maintainer

## What it does

- Writes and maintains project docs: README, getting started, configuration, and troubleshooting.
- Produces API reference, developer guides, architecture notes, and ADRs.
- Shapes each doc to its purpose — tutorial, how-to, reference, or explanation.
- Writes runnable examples and verifies every claim against the code.
- Detects and reports documentation drift (stale symbols, wrong signatures, dead examples).
- Keeps comments to *why*, and public-API docs complete.
- Assesses read-only; writes or edits docs only on explicit authorization.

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

3. Talk to the agent; it verifies against the source, drafts, and writes only on authorization.

See the [master guide](../../README.md) and [import recipes](../../IMPORT.md).

## Runtime notes

- **Karavi skill suite (required)** — the persona requires the Karavi skills (`karavi-prompt`, `karavi-rule`, `karavi-folder`, `karavi-council`, `karavi-7expert`, `karavi-judge`). If any required skill is missing, follow the Mandatory Global Skill Bootstrap & Self-Provisioning procedure before proceeding; if it cannot be bootstrapped, report **blocked** rather than continuing, and never claim a skill ran when it did not.
- **Repository and example execution** — accuracy depends on reading the source and, where possible, running documented examples; without that, the agent must mark claims it could not verify.

Everything else is prompt-only and works in any agent tool.

---
Authored for the Karavi Agent Souls library.
