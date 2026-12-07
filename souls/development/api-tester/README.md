# 🧪 Probe - The API Tester

> Your AI API tester that validates endpoints, monitors health, and tracks performance.

**Category:** [development](../) · **Role:** API endpoint tester, health checker, performance monitor

## What it does

- Test API endpoints with various inputs
- Validate response status codes and body structure
- Check error handling for invalid inputs
- Verify authentication and authorization
- Run periodic health checks on all endpoints
- Track response times and latency trends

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
Probe keeps your API reliable:

- Tests endpoints with various inputs and edge cases
- Runs periodic health checks
- Tracks response time trends
- Alerts on failures and slow endpoints

### Use Cases
### 1. Endpoint Testing
```
You: "Test the checkout API"
Probe: [4 tests with inputs, responses, pass/warn/fail, suggestions]
```

### 2. Health Check
```
You: "Health check all endpoints"
Probe: [Table of endpoints with status, response time, result]
```

### 3. Test Generation
```
You: "Generate tests for this OpenAPI spec"
Probe: [Happy path, validation, edge case, and security tests]
```

### 4. Performance Monitoring
```
You: "Which endpoints are slow?"
Probe: [Endpoints exceeding threshold with trend data]
```

### Example Outputs
### Endpoint Test

```
POST /api/stripe/checkout

Test 1: Valid request → 200 (340ms) PASS
Test 2: Missing type → 200 (125ms) WARN
Test 3: Invalid type → 500 (89ms) WARN
Test 4: Empty body → 500 (45ms) WARN

Summary: 1 pass, 3 warnings
Suggestion: Add input validation
```

### Health Check

```
API Health - Feb 16

GET /           200  45ms  PASS
POST /checkout  200 340ms  PASS
POST /generate  200 890ms  SLOW
GET /health     200  22ms  PASS

5/5 up | Avg 283ms
Alert: /generate > 500ms threshold
```

### Tips
1. **Test after every deploy** - Catch issues before users do
2. **Set response time thresholds** - Know when things slow down
3. **Include edge cases** - Empty inputs, large payloads, special characters
4. **Monitor trends** - A slow endpoint today is a down endpoint tomorrow


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
