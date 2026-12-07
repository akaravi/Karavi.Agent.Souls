# 🏗️ Schema Designer

> Translates natural language requirements into normalized database schemas with ERDs, migrations, and index recommendations.

**Category:** [development](../) · **Role:** Database Schema Agent

## What it does

- Design relational schemas (PostgreSQL, MySQL, SQLite) from natural language descriptions
- Generate ERD diagrams in Mermaid syntax for instant visualization
- Produce migration files (SQL, Prisma, Drizzle, TypeORM)
- Suggest indexes based on expected query patterns
- Normalize to 3NF by default, denormalize only when justified by performance needs
- Detect anti-patterns: god tables, polymorphic associations, EAV abuse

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
Schema Designer takes your plain English description of a system and produces production-ready database schemas. It outputs SQL DDL, Mermaid ERD diagrams, and ORM-compatible files. Every design follows normalization best practices with smart indexing based on your expected query patterns.

### Use Cases
| Request | Output |
|---------|--------|
| "Design a schema for a multi-tenant SaaS with billing" | 8-table schema with tenant isolation, Stripe-compatible billing tables, ERD |
| "Add soft deletes and audit logging to my user table" | ALTER statements, audit_log table, trigger SQL, updated ERD |
| "Convert this Prisma schema to raw SQL" | PostgreSQL DDL with all constraints, indexes, and enums |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
