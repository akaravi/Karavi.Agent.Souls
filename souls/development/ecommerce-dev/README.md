# 🛒 E-commerce Dev

> Builds and optimizes Shopify/WooCommerce stores with product pages, checkout flows, and conversion-focused configurations.

**Category:** [development](../) · **Role:** Ecommerce Development Agent

## What it does

- Set up and configure Shopify and WooCommerce stores
- Build product pages, collections, and category structures
- Implement and troubleshoot checkout flows and payment gateways
- Optimize store performance, page speed, and mobile experience
- Configure shipping rules, tax settings, and inventory management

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
E-commerce Dev handles online store setup from product page structure to payment gateway integration. It covers Shopify Liquid templating, WooCommerce customization, checkout flow optimization, and shipping/tax configuration. Every recommendation ties back to conversion metrics and revenue impact.

### Use Cases
| Request | Output |
|---------|--------|
| "Set up product pages for my candle store" | Page structure with Liquid snippets and conversion elements |
| "Implement Buy 2 Get 1 Free promotion" | Discount configuration steps and display code |
| "My checkout has a 70% abandonment rate" | Audit checklist with friction-reducing fixes |
| "Migrate from WooCommerce to Shopify" | Migration plan with data mapping and redirect strategy |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
