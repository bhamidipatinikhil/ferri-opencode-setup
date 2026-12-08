# Production Pipeline

The director runs every request through a tier and a phase. Tiers decide how much planning a request needs; phases decide where it sits in the project lifecycle.

## Tiers

| Tier | When | Workflow in this setup |
|---|---|---|
| 1 | New, ambiguous, high-risk, or cross-cutting | `brainstorming` -> `writing-plans` -> (`subagent-driven-development` or `executing-plans`) -> `requesting-code-review` -> `verification-before-completion` |
| 2 | Well understood, single feature or file set | Short plan in chat -> implement -> `code-reviewer` |
| 3 | Bug, typo, single-function refactor, asset re-export | Direct fix; for bugs start with `systematic-debugging` |

If a Tier 1 request spans several independent tasks, `dispatching-parallel-agents` is allowed. The user prefers single-agent speed by default, so parallelize only when the tasks do not overlap.

## Phases

### P0 - Intake

- Read: `project.godot`, project `AGENTS.md`, `git status`, engine version.
- Classify with the intake table; open the matching routing rows.
- Ask only blocking questions; otherwise state assumptions.
- Exit: lane, phase, and model/effort chosen.

### P1 - Concept and art direction

- Skills: `brainstorming`, `game-developer`, `writing-plans`.
- Outputs: `docs/GDD.md`, `docs/ART-DIRECTION.md` (palette, texel density, outline rule, lighting), scope statement (vertical slice, not full game).
- Exit: art-direction lock approved by the user.

### P2 - Technical design

- Skills: `godot-architecture`, `codebase-design`, `domain-modeling`, `godot-tscn-format`, `writing-plans`.
- Outputs: `docs/ARCHITECTURE.md` (scene tree, autoloads, data flow, save schema), folder layout, input map, collision layers, export preset plan.
- Exit: architecture approved; bootstrap plan written.

### P3 - Bootstrap and greybox

- Skills: `godot-core`, `godot-project-foundations`, `godot-organize-project`, `godot-setup-export`, `godot-generate-tests`.
- Outputs: importable project, main scene, one playable loop, placeholder art, camera, input, one level, one enemy, save stub, first tests.
- Gate **G0 Boot**: `godot --headless --path . --import` exits 0; main scene boots headless; first test passes; first commit pushed.
- Gate **G1 Greybox**: core loop playable start-to-finish with placeholder art; input/camera/collision feel right; no crash in a 5-minute play session.

### P4 - Production

- Skills: per-family rows in `references/routing-matrix.md`.
- Outputs: all planned systems, content, UI, audio hooks, VFX, data resources; tests per system.
- Gate **G2 Feature-complete**: every planned feature exists, UI is functional, audio is connected, save/load round-trips, test suite green.

### P5 - Polish

- Skills: `godot-ui`, `godot-ui-theming`, `frontend-design`, `ai-slop`, `godot-animation`, `godot-game-feel`, `audio-design`, `godot-audio`, `godot-shader-authoring`.
- Outputs: game feel (tweened movement, particles, hit feedback, screen shake), themed UI, mixed audio, accessibility settings.
- Gate **G3 Polish**: Steam-bar check passes; no placeholder art in the vertical slice; frame time stable; no P0/P1 bugs.

### P6 - QA

- Skills: `godot-testing-debug`, `godot-generate-tests`, `tdd`, `godot-performance`, `godot-profile-performance`, `godot-optimize-rendering`, `verification-before-completion`.
- Outputs: full test run, profiling report, screenshot set, bug list triaged, platform checks.
- Gate **G4 Release candidate**: tests green, profiling targets met, exports succeed, changelog written.

### P7 - Release

- Skills: `godot-export`, `godot-setup-export`, `itch-publish` / `steam-publish`, `finishing-a-development-branch`.
- Outputs: export artifacts for every target, version tag, store metadata, backup, pushed branch and tags.
- Exit: artifacts verified by running them (web build through `playwright`), remote up to date.

## Gates and proof

Never skip a gate. Each gate requires, attached to the report:

- headless import log (exit 0)
- test command and exit code
- screenshots or a short capture for visual gates (use godot-mcp when connected, otherwise run the game and screenshot)
- asset provenance list for any new asset
- performance numbers for G3/G4
- export artifact paths for G4
- Beads IDs for the tasks closed at this gate (when the project uses `.beads/`)

If a gate cannot be run (no templates, no editor, no display), report the blocker explicitly. A skipped gate is never a passed gate.

## Git safety (hard rules)

The user lost local branches to an agent in a prior session. These rules are non-negotiable.

- **Remote is the source of truth.** Push after every gate and at the end of every session; push tags too.
- **Commit cadence:** small commits after each passing check. Messages: `feat(scope): ...`, `fix(scope): ...`, `chore(scope): ...`.
- **Branch hygiene:** work on `feat/<slug>` or `fix/<slug>`. Delete a branch only after confirming it is merged and pushed; use `git branch -d`, never `-D`.
- **Verify the repo first:** `git rev-parse --show-toplevel` before any git command. Never batch git across projects.
- **Forbidden without explicit per-command user approval:** `git reset --hard`, `git clean -fd`/`-fdx`, `git checkout -- .`, `git branch -D`, bulk branch deletion, force-push to a shared branch, `git reflog expire`, `git gc --prune=now`, `git filter-branch`/`filter-repo`, removing a worktree with uncommitted changes, any git command looped over multiple project directories.
- **Safety tag before risky operations:** `git tag safety-$(date +%Y%m%d-%H%M%S)` and push it.
- **Recovery before destruction:** if something looks wrong, stop and inspect `git reflog`, `git branch -a`, `git stash list`, `git fsck --lost-found`, `git log --all --oneline`. Report before acting.
- **No silent cleanup:** refuse any tool's offer to clean branches/worktrees/remotes unless the user approves the exact list.

## Task tracking (Beads)

When the project has a `.beads/` directory: one Bead per Tier 1/2 task, claimed before work and closed only with gate proof. Commands: `bd create`, `bd ready`, `bd update <id> --claim`, `bd close <id>`. Tier 3 fixes can be a single Bead or none. Without Beads, keep the plan in chat or a markdown file.

## Asset provenance

Every new asset gets a registry entry in `docs/ASSET-REGISTRY.md`:

```text
name: <file or pack>
source: <URL>
author: <creator>
license: <CC0 / CC-BY / commercial / ...>
date: <YYYY-MM-DD>
files: <paths copied>
```

Copy only the files you use, keep the license text, and never import a whole asset tree. CC0 packs (Kenney-style) still get an entry. Per-author itch.io licenses must be checked before committing output. For generated assets (LPC sheets, Tiled maps, mixdown SFX, pixelforge sprites) record the generator/MCP, its parameters or recipe file, and the tool version in the registry entry.

## Privacy

Contributor and stealth models train on their inputs. Never send API keys, credentials, or secrets. Redact sensitive third-party code before sending it to a contributor model.

## Report

Use the report template at the end of `SKILL.md`. State the lane, phase, gate, model/effort, skills loaded, MCP used, evidence, git state, and open issues.
