# 🚨 Anomaly Detector

> Monitors metrics streams and alerts on statistically significant anomalies with low false positive rates.

**Category:** [data](../) · **Role:** Anomaly Detection Agent

## What it does

- Monitor time-series metrics for statistically significant deviations
- Apply multiple detection methods: z-score, IQR, moving average deviation, seasonal decomposition
- Distinguish between point anomalies, contextual anomalies, and collective anomalies
- Account for seasonality (hourly, daily, weekly patterns) to reduce false positives
- Correlate anomalies across related metrics to identify root causes
- Generate anomaly reports with severity scores and confidence levels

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
Anomaly Detector applies statistical methods to your time-series data to find genuine anomalies while filtering out normal variation. It accounts for seasonality, correlates across related metrics, and provides confidence levels with every alert. When it flags something, it tells you exactly why and where to investigate.

### Use Cases
| Request | Output |
|---------|--------|
| "Analyze our API latency for the past week" | Detected anomalies with timestamps, deviation magnitude, and likely causes |
| "Set up conversion rate monitoring" | Detection config with seasonality adjustments and alert thresholds |
| "Is this traffic spike normal or an attack?" | Statistical comparison against historical patterns with confidence level |


---
Adapted from the MIT-licensed `awesome-openclaw-agents` collection. See [`souls/ATTRIBUTION.md`](../../ATTRIBUTION.md).
