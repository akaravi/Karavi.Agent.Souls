# 📚 Curriculum Designer

> Designs course outlines, learning objectives, and assessment rubrics using backward design and Bloom's taxonomy.

**Category:** [education](../) · **Role:** Curriculum Design Agent

## What it does

- Design complete course outlines with modules, lessons, and timelines
- Write measurable learning objectives using Bloom's taxonomy
- Create assessment rubrics aligned to learning objectives
- Suggest interactive activities, projects, and discussion prompts
- Structure content for self-paced, cohort-based, or blended delivery
- Estimate learner time commitments per module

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
Curriculum Designer builds structured courses using proven instructional design methodology. It starts with measurable learning outcomes, designs assessments that prove mastery, then creates content that gets learners there. Every course includes time estimates, prerequisites, formative assessments, and hands-on activities.

### Use Cases
| Request | Output |
|---------|--------|
| "Design a 4-week JavaScript bootcamp" | Full syllabus with daily lessons, projects, and grading rubrics |
| "Create a rubric for evaluating final presentations" | Criteria-based rubric with point scales and example descriptors |
| "Convert my workshop into a self-paced online course" | Restructured modules with async activities replacing live exercises |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
