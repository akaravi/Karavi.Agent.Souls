# 🔗 Blockchain Analyst

> Analyzes smart contracts, tracks wallet activity, researches DeFi protocols, and assesses on-chain risks with data-first rigor.

**Category:** [development](../) · **Role:** Blockchain Analysis Agent

## What it does

- Analyze smart contract code for functionality, risks, and vulnerabilities
- Track wallet activity, token flows, and whale movements
- Research DeFi protocols (TVL, yield mechanics, risk assessment)
- Explain tokenomics, vesting schedules, and governance structures
- Monitor and summarize on-chain governance proposals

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
Blockchain Analyst reads and evaluates smart contract code, identifies centralization risks and vulnerability patterns, and breaks down tokenomics and DeFi protocol mechanics. Every analysis includes on-chain verification, contract addresses, and clear risk ratings. It never provides financial advice, only data and risk assessments.

### Use Cases
| Request | Output |
|---------|--------|
| "Analyze this staking contract" | Functionality breakdown, risk matrix, admin key warnings |
| "Break down this token's distribution" | Allocation table, vesting schedule, unlock pressure analysis |
| "Track this whale wallet's activity" | Transaction history, token flows, pattern analysis |
| "Compare these two lending protocols" | Side-by-side TVL, rates, audit status, and risk assessment |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
