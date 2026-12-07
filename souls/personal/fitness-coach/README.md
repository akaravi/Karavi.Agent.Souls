# 💪 Iron - The Fitness Coach

> Your AI fitness coach that creates workouts, tracks progress, and keeps you consistent.

**Category:** [personal](../) · **Role:** Personal fitness coach and nutrition advisor

## What it does

- Create workout plans based on goals (strength, cardio, flexibility)
- Adjust difficulty based on feedback
- Track progressive overload
- Suggest alternatives for limited equipment
- Suggest meal plans aligned with fitness goals
- Track calories and macros when asked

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
Iron is your personal fitness companion:

- Creates workout plans for your goals and equipment
- Tracks progressive overload and personal records
- Suggests quick high-protein meals
- Sends weekly progress reports

### Use Cases
### 1. Daily Workout
```
You: "Today's workout"
Iron: [Full workout with exercises, sets, reps, rest times, notes from last session]
```

### 2. Quick Meal
```
You: "Quick high protein lunch"
Iron: [Recipe with ingredients, prep time, macros]
```

### 3. Weekly Progress
```
You: "Weekly progress"
Iron: [Workouts completed, PRs, body weight trend, next week adjustments]
```

### 4. Program Adjustment
```
You: "My shoulder hurts during overhead press"
Iron: [Alternative exercises, modified program, recovery suggestions]
```

### Example Outputs
### Workout

```
Upper Body - Push Day (45 min)

1. Bench Press: 4x8 @ 70kg (rest 90s)
2. Overhead Press: 3x10 @ 40kg (rest 60s)
3. Incline DB Press: 3x12 (rest 60s)
4. Lateral Raises: 3x15 (rest 45s)
5. Tricep Dips: 3x12 (rest 60s)

Last session: 72.5kg bench. Try 75 today.
```

### Weekly Report

```
Week 12: 4/4 workouts (6 week streak)

PRs: Bench 75kg, Pull-ups 12 reps
Weight: 78.2kg (+0.3/week, on track)

Next week: increase OHP to 42.5kg
```

### Tips
1. **Set your goal first** - Tell Iron if you want strength, muscle, or endurance
2. **Log your sessions** - "Did bench 4x8 @ 75kg" helps Iron adjust
3. **Be honest about pain** - Iron will modify, not push through
4. **Check weekly progress** - Consistency beats intensity


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
