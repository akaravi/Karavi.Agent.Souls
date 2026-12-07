# Ponder

> Multi-perspective code review and deliberation agent that enforces exhaustive coverage and stops review thrash.

**Category:** [development](../) · **Role:** Coverage-Gated Deliberation Reviewer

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

## Runtime notes

The persona is portable prompt text, but these parts assume a specific runtime and must be **adapted or configured** for your platform:

- **OpenClaw** — references or assumes the OpenClaw platform (configuration, gateway, ClawHub, or agent registration).

Everything else is prompt-only and works in any agent tool.

## Details

### Overview
Ponder is an OpenClaw agent designed for teams that want rigorous, repeatable code reviews:

- Enforces 1.00 coverage across every file before allowing review completion
- Deliberates across four voices: Skeptic, Builder, Dreamer, and Empath
- Tracks findings in an append-only ledger to eliminate review oscillation
- Halts only when reaching verified convergence (two quiet passes with 0.00 churn)

### Use Cases
### 1. Pre-Merge Coverage Gate
Ensure every unit in a PR has been audited by multiple perspectives before merging.

### 2. Multi-Perspective Code Audit
Uncover subtle edge cases and architectural debt using Skeptic and Builder deliberations.

### 3. Convergence-Verified Reviews
Prevent infinite review cycles through mathematical stopping rules and append-only ledgers.


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
