# Agent Modes Guide

Which agent to use, when — and how they fit together. Source of truth for model pins is `AGENTS.md`.

## Two kinds of agents

- **Primary (session) agents** — the persona driving the conversation. You switch to one; it owns the session.
  `superpowers`, `orchestrator`, `designer`, `code-reviewer` (+ the default main chat).
  Never dispatch these via the `subagent` tool.
- **Subagents** — background workers the primary dispatches with the `subagent` tool for one bounded job.
  Every call needs `description` + `agent` + `prompt`. Never omit `description`.

## Primary agents — when to use

| Agent | Use when | Model |
|---|---|---|
| Default main chat | Everyday work: Godot dev (loads `game-studio-director`/`studio-director` first), questions, edits, mixed tasks | `opencode_go/muse-spark-1.3-contributor` |
| `superpowers` | Big multi-step features you want gated: brainstorm → spec → plan → implement → review, with approval at each gate | `opencode_go/muse-spark-1.3-contributor` |
| `orchestrator` | You want the session to fan work out to subagents while you stay in a coordinating role | session default |
| `designer` | Design-heavy sessions (UX, systems, docs) before any implementation | session default |
| `code-reviewer` | A strict review pass of pending diffs (was pinned to a disabled `mistral` model — fixed to Go below) | `opencode_go/deepseek-v4.1-flash` |

## Subagents — when to use

| Agent | Use when | Model |
|---|---|---|
| `explore` | Read-only recon: inventory files, trace paths, what-exists vs plans, git history. No edits, ever | `opencode_go/hy4-flash` |
| `explorer` (built-in) | Same niche as `explore` (read-only recon). Prefer `explore` — same role, cheapest pin | session default |
| `general` | Bounded task matching no specialist: research synthesis, design checks, small implementation | `opencode_go/beam-contributor` |
| `code-explorer` | Deep-dive how a feature works (execution paths, layers, patterns) before modifying it | session default |
| `code-architect` | Need an implementation blueprint (files, components, data flow, build sequence) before coding | session default |
| `fixer` | Bounded mechanical multi-file edits (no investigation, no design judgment) | session default |
| `oracle` | Escalation: major architecture calls, high-risk trade-offs, or after two failed fix attempts | session default |
| `beads-task-agent` | Works a tracked task queue autonomously (projects with `.beads/`) | session default |
| `superpowers-spec-writer` | Only via `superpowers` primary: turns approved brainstorm into `docs/superpowers/specs/...-design.md` | `opencode_go/beam-contributor` |
| `superpowers-plan-writer` | Only via `superpowers` primary: turns approved spec into a task-by-task plan | `opencode_go/deepseek-v4.1-flash` |
| `superpowers-implementer` | Only via `superpowers` primary: executes the approved plan, one task per commit | `opencode_go/beam-contributor` |
| `superpowers-code-reviewer` | Only via implementer: strict per-task review before finalize | `opencode_go/deepseek-v4.1-flash` |

## Superpowers order of operations

`superpowers` (brainstorm) → spec-writer → your approval → plan-writer → your approval →
implementer → code-reviewer per task → whole-branch review → done.
Skipping gates (e.g. implementing straight from brainstorm) is how scope and quality break.

## Correct dispatch shape (avoids all three known errors)

```json
{ "agent": "explore", "description": "Inventory lesson-studio vs pitch", "prompt": "<self-contained brief>. End your final message with status: done." }
```

Claude Code / superpowers prompt mapping: `general-purpose` → `general`, `Explore` → `explore`.
`superpowers` primary may dispatch: `superpowers-spec-writer`, `superpowers-plan-writer`,
`superpowers-implementer`, `superpowers-code-reviewer`, `explore`, `general` — all else denied.

## Errors already found and fixed (2026-12-09)

| Error | Cause | Fix |
|---|---|---|
| `Missing key: description` | Superpowers templates omit it; tool requires it | `AGENTS.md` rule + example above |
| `Unknown agent: explore / general` | No such agents registered | `agents/explore.md`, `agents/general.md` aliases created |
| `Permission denied` on dispatch | Primary allowlist + implementer `task:` key (Claude Code name) | Allowlisted `explore`/`general`; key fixed to `subagent:` |
| `code-reviewer` unusable model | Pinned `mistral/zai-glm-5-3-flash`, provider disabled | Re-pinned to `opencode_go/deepseek-v4.1-flash` |
| Non-Go models in agent files | e.g. `github-copilot`, `anthropic` pins | All re-pinned to the Go allowlist; goat pool fallback-only |

Goat-pool fallback (rate-limit only, never mix providers mid-session): `commandcode/stealth/tinsel-alpha:free`,
`commandcode/recursive/flint-v1.1:free`, `commandcode/reflection/beam-contributor:free`, `commandcode/subquadratic/subq-savant-1.4`.
