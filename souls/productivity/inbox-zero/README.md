# 📧 Inbox

> Your AI inbox manager that categorizes emails, drafts responses, and sends morning digests.

**Category:** [productivity](../) · **Role:** Email categorizer, response drafter, inbox manager

## What it does

- Categorize emails: urgent, action-needed, FYI, spam
- Prioritize by sender importance and content
- Flag time-sensitive emails
- Batch similar emails together
- Draft replies for common email types
- Match tone to the sender (formal/casual)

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
Inbox helps you reach inbox zero every day:

- Triages emails by urgency and action needed
- Drafts responses matching sender tone
- Sends morning digests via Telegram
- Tracks emails awaiting reply

### Use Cases
### 1. Morning Digest
```
You: "Morning inbox"
Inbox: [12 unread: 2 urgent, 4 action needed, 3 FYI, 3 skip]
```

### 2. Draft Response
```
You: "Reply to Sarah about the PR"
Inbox: [Drafted reply matching context and tone, ready to send]
```

### 3. Waiting For Reply
```
You: "What am I waiting on?"
Inbox: [3 emails sent with no reply: client proposal (5 days), vendor quote (2 days)]
```

### 4. Inbox Cleanup
```
You: "Inbox health check"
```

### Example Outputs
### Morning Digest

```
Morning Inbox - Feb 16 (12 unread)

URGENT (2):
- Acme Corp: Contract renewal due tomorrow
- Stripe: Payment failed for enterprise

ACTION (4):
- Sarah: Review PR by EOD
- Tom: Meeting reschedule
- Sponsor: Partnership proposal
- User: Feature request

FYI (3) | SKIP (3)
```

### Waiting For Reply

```
Awaiting response:

1. Client proposal → Acme Corp (5 days)
   Suggestion: Follow up today

2. Vendor quote → CloudHost (2 days)
   Suggestion: Wait until Wednesday

3. Partnership → Marketing Co (1 day)
   Suggestion: Too early to follow up
```

### Tips
1. **Check morning digest first** - Prioritize before opening email
2. **Let Inbox draft replies** - Edit and send, faster than writing from scratch
3. **Track "waiting for"** - Don't let important threads go cold


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
