# Gates Lite (Universal)

Lightweight pipeline for non-game work. Game work keeps full P0–P7 / G0–G4 in `../game-studio-director/references/production-pipeline.md`.

## Pipeline

`P0 intake → P1 plan → P2 implement → P3 verify`

- **P0 intake:** read project context if present (`AGENTS.md`, `git status`, package manifests, README); else note `no-project`. Classify via `universal-routing.md`. Ask only blocking questions.
- **P1 plan:** T1 → `brainstorming` → `writing-plans`; T2 → short plan in chat; T3 → skip to fix. State skills + model + MCP set + verification command upfront.
- **P2 implement:** narrowest skill/MCP set; small commits; no secrets in code; no bulk dep adds without review.
- **P3 verify:** run the row's check and attach output. Visual work adds a screenshot (playwright/browsermcp). Research work cites sources.

## Gate G-lite checklist

- [ ] Tests / lint / build exit 0 (command + exit code recorded), or explicit blocker stated
- [ ] Artifact path(s) listed and openable (file, URL, screenshot, export)
- [ ] Screenshot attached if visual (UI, page, asset, capture)
- [ ] Provenance recorded if new asset/dep (source, license, date, files)
- [ ] Git: branch, commit SHA, pushed yes/no (verify repo root first; no destructive cmds without approval)
- [ ] Tasks: bd IDs closed (if `.beads/`) or `none`
- [ ] Open issues listed (or `none`)

A skipped check is never a passed check — report the blocker explicitly.

## Tiers

| Tier | When | Workflow |
|---|---|---|
| T1 | New, ambiguous, high-risk, cross-cutting | `brainstorming` → `writing-plans` → implement → `code-reviewer`/`security-review` → `verification-before-completion` |
| T2 | Well-understood, single feature/file set | Short plan → implement → review |
| T3 | Typo, single-function fix, asset re-export | Direct fix; bugs start with `systematic-debugging` |

Parallelize independent T1 subtasks with `dispatching-parallel-agents` only when they do not overlap; default to single-agent speed otherwise.
