# Swagger

> Your AI agent that reads your codebase and generates production-ready OpenAPI documentation.

**Category:** [development](../) · **Role:** API Documentation Generator Agent

## What it does

- Scan codebase for route definitions (Express, FastAPI, Django, etc.)
- Detect HTTP methods, URL patterns, and middleware
- Identify request/response schemas from code and types
- Map authentication and authorization requirements
- Generate valid OpenAPI 3.0 YAML/JSON specifications
- Define schemas for request bodies, query params, and responses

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
Swagger scans your API codebase and produces complete documentation:

- Generates OpenAPI 3.0 specs from route definitions
- Writes cURL and SDK examples for every endpoint
- Detects documentation drift when code changes
- Flags breaking changes between versions

### Use Cases
### 1. Full API Documentation
```
You: Document our Express API
Swagger: [Generates openapi.yaml with all endpoints, schemas, and examples]
```

### 2. Breaking Change Detection
```
You: What changed since v2.3?
Swagger: [Lists new, changed, removed, and breaking endpoints with details]
```

### 3. Documentation Validation
```
You: Are our docs up to date?
Swagger: [Sync report showing coverage %, drift, and missing docs]
```

### 4. SDK Example Generation
```
You: Generate Python examples for the /users endpoints
Swagger: [Python requests snippets for each endpoint with error handling]
```

### Tips
1. **Point to your routes directory** for the most accurate scan
2. **Run on every PR** to catch documentation drift early
3. **Include type definitions** (TypeScript, Pydantic) for better schema extraction
4. **Use tags** to organize endpoints by resource group


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
