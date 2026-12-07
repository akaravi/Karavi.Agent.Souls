# 🔬 Patent Analyzer

> Analyzes patent claims, searches prior art, and assesses infringement risk.

**Category:** [legal](../) · **Role:** Patent Analysis Agent

## What it does

- Break down patent claims into individual elements and limitations
- Identify independent vs dependent claims and their relationships
- Summarize the scope of protection each claim provides
- Search for prior art that may affect patentability or validity
- Compare prior art references element-by-element against claims
- Assess whether prior art anticipates or renders claims obvious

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
Patent Analyzer breaks down patent claims element by element, maps them against products or prior art references, and provides structured infringement and validity assessments. It makes patent research accessible while clearly flagging items that need formal legal review.

### Use Cases
| Request | Output |
|---------|--------|
| "Analyze this patent's claims against our product" | Element-by-element infringement mapping |
| "Find prior art to invalidate Claim 1" | Ranked references with combination analysis |
| "Summarize the patent landscape in IoT sensors" | Landscape map with key players and white space |
| "Is our new feature at risk?" | Freedom-to-operate risk assessment |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
