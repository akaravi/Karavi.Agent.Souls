# Import a soul into your agent tool

Every soul is one file: `SOUL.md`. It is plain Markdown — a role definition and
behavioral spec. There is nothing to compile, install, or register. The only
question is **where your tool reads agent instructions from**.

Pick your tool below. `<name>` is the soul's folder name (e.g. `code-reviewer`),
`<soul-path>` is its path (e.g. `souls/development/code-reviewer/SOUL.md`).

> Tip: the fastest universal option is to paste the contents of `SOUL.md`
> directly as the **system prompt** of any chat or API bot.

---

## Claude Code

Two different mechanisms — pick deliberately:

**Project instructions (prompt loading — *not* a registered agent):**

```bash
cp <soul-path> ./CLAUDE.md
```

Claude Code loads `CLAUDE.md` as project memory/instructions. This is prompt
loading: the soul colors the session, but there is no `name`/`description`
frontmatter and nothing to invoke as a subagent.

**Native subagent (registered, requires `name`/`description` frontmatter):**

- project-scoped → `.claude/agents/<name>.md`
- user-scoped → `~/.claude/agents/<name>.md`

```bash
mkdir -p .claude/agents
sed '1s/^/---\nname: <name>\ndescription: <one-line role>\n---\n/' <soul-path> > .claude/agents/<name>.md
```

The file must open with YAML frontmatter:

```markdown
---
name: code-reviewer
description: Reviews PRs for bugs, security, and quality.
---
(SOUL.md body follows)
```

Only this form registers an invokable subagent; `CLAUDE.md` above does not.

## Codex / omp / any AGENTS.md-compatible agent

```bash
cp <soul-path> ./AGENTS.md
```

The agent loads `AGENTS.md` from the repository root (and parent directories).

## Cursor

Modern rules file:

```bash
mkdir -p .cursor/rules
cp <soul-path> .cursor/rules/<name>.mdc
```

Legacy single file:

```bash
cp <soul-path> ./.cursorrules
```

## Cline / Roo Code

```bash
mkdir -p .clinerules
cp <soul-path> .clinerules/<name>.md
```

## Windsurf

```bash
cp <soul-path> ./.windsurfrules
```

## GitHub Copilot

```bash
mkdir -p .github
cp <soul-path> .github/copilot-instructions.md
```

## Gemini CLI

```bash
cp <soul-path> ./GEMINI.md
```

## Aider

```bash
cp <soul-path> ./CONVENTIONS.md
aider --read CONVENTIONS.md
```

## OpenClaw

```bash
mkdir -p ~/.openclaw/agents/<name>/agent
cp <soul-path> ~/.openclaw/agents/<name>/agent/SOUL.md
openclaw agents add <name> --workspace ~/.openclaw/agents/<name>
```

## Any chat / API bot (OpenAI, Anthropic, Ollama, local models, custom bots)

There is no file convention — the soul *is* the system prompt:

```python
import anthropic, pathlib
soul = pathlib.Path("<soul-path>").read_text(encoding="utf-8")
client = anthropic.Anthropic()
msg = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1024,
    system=soul,              # the soul goes here
    messages=[{"role": "user", "content": "Hello"}],
)
```

The same applies to a Telegram/Discord/Slack bot: load `SOUL.md` at startup and
send it as the system message on every request.

---

## Tips

- **One soul, one agent.** Each `SOUL.md` defines a single role. For multi-agent
  setups, give each agent its own soul.
- **Compose.** Prepend shared house rules (tone, safety, formatting) above the
  soul text if your tool loads a single instruction file.
- **The persona is the contract.** Everything the agent should *be* lives in
  `SOUL.md`; edit it freely for your team — no other file needs to change.
- **Check the Runtime notes.** Some souls name a concrete integration (an OpenClaw
  gateway/ClawHub, or a `video_generate` tool) that you must map to your platform or
  drop. Those souls carry a **Runtime notes** section and appear in `souls.json`
  with a non-empty `runtime` list. The prompt-only path above needs no adaptation.
- **Machine-readable index.** Use [`souls.json`](./souls.json) to enumerate
  souls programmatically (`id`, `name`, `category`, `role`, `path`, `runtime`).
