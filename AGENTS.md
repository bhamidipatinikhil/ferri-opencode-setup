# Global agent rules

## Model routing (Go plan primary)

- Main chat: `opencode_go/muse-spark-1.3-contributor`.
- Small/background tasks: `opencode_go/hy4-flash`.
- Hard reasoning (architecture, debugging, security review): `opencode_go/deepseek-v4.1-flash`.
- Whole-repo / very long context: `opencode_go/subq-savant-1.4-free`.
- Orchestration and fast implementation: `opencode_go/beam-contributor`.
- Bulk or throwaway text: `opencode_go/iceman-contributor-free`.
- Quick edits / second opinion: `commandcode/stealth/tinsel-alpha:free`.
- Tool-heavy agent work: `commandcode/recursive/flint-v1.1:free`.
- Commandcode pool is secondary; use it only when the Go pool is rate-limited or the task needs it.

## Superpowers agent mode (pins — only these models)

- `superpowers` (primary): `opencode_go/muse-spark-1.3-contributor`.
- `superpowers-spec-writer`: `opencode_go/beam-contributor`.
- `superpowers-plan-writer`: `opencode_go/deepseek-v4.1-flash`.
- `superpowers-implementer`: `opencode_go/beam-contributor`.
- `superpowers-code-reviewer`: `opencode_go/deepseek-v4.1-flash`.
- `explore`: `opencode_go/hy4-flash`.
- `general`: `opencode_go/beam-contributor`.
- Goat-pool fallback (rate-limit only, same session rule — do not mix providers mid-session): `commandcode/stealth/tinsel-alpha:free`, `commandcode/recursive/flint-v1.1:free`, `commandcode/reflection/beam-contributor:free` (= Beam 1.0 Contributor), `commandcode/subquadratic/subq-savant-1.4` (= SubQ Savant 1.4), `commandcode/deepseek/deepseek-v4.1-flash` (= DeepSeek V4.1 Flash; no `1017` variant exists in either provider list, mapped to base `deepseek-v4.1-flash`).
- `superpowers` primary may dispatch subagents `superpowers-spec-writer`, `superpowers-plan-writer`, `superpowers-implementer`, `superpowers-code-reviewer`, `explore`, `general` (all other subagents denied).

Effort discipline: keep background work (titles, summaries, search, observers) at the lowest effort; reserve high/max effort for planning, hard debugging, and review.

## Privacy

Contributor and stealth models train on their inputs and have no zero-data-retention guarantee. Never send API keys, credentials, or sensitive third-party code to them. For sensitive work, prefer a non-contributor model or redact first.

## Verification

Before claiming completion: run the tests/build, inspect the diff, and confirm the output. Evidence before assertions. Never leave TODO stubs, skipped tests, or unimplemented branches and call the work done.

## Godot / game development

- For any game-dev prompt, load `game-studio-director` first and follow its routing.
- Target the Godot version declared in the project (`godot --version` locally is 4.6.3; `project.godot` features win). GDScript 2.0 is the primary language (C# secondary).
- GDScript: strict static typing on every variable, parameter, and return type; `snake_case` functions/variables, `PascalCase` classes; signals ("call down, signal up"); `TileMapLayer` not `TileMap`; `FileAccess`/`DirAccess` not `File`/`Directory`; `await` not `yield`; `signal.emit()` not `emit_signal`.
- Use the `godot-mcp-bridge` (primary) or `godot-mcp` (alternative) MCP for live editor operations (scenes, nodes, signals, runtime inspection) only in a project that has the addon installed and the editor running; both are disabled globally and enabled per project. `godot-ai` requires Godot 4.7+.
- Global game-dev MCPs: `tiled-mcp-pro`, `lpc-spritesheet`, `mixdown`, `pixelforge` (always on), plus `playwright`, `browsermcp`, `donsetch`, `exa`, `context7`. Details in `skills/game-studio-director/references/toolchain.md`.
- Keep the `godot-lsp-bridge` LSP for `.gd` and `.gdshader`.

## Task tracking

`bd` (beads) is installed at `~/.local/bin/bd`. Use it for issue tracking in projects that have a `.beads/` directory (`bd ready`, `bd create`, `bd update <id> --claim`, `bd close <id>`); otherwise track the plan in a markdown file.

## Subagent invocation (OpenCode, incl. superpowers agent mode)

`subagent` requires `description` + `agent` + `prompt` (plus optional `model`, `sessionID`). Never omit `description` — it is a required key.
Valid `agent` values for the `subagent` tool (mode `subagent` only): `explore` (read-only recon), `general` (general-purpose worker), `explorer`, `code-explorer`, `code-architect`, `fixer`, `oracle`, `superpowers-spec-writer`, `superpowers-plan-writer`, `superpowers-implementer`, `superpowers-code-reviewer`.
Session-switchable primary agents (switch the session's agent, do NOT dispatch via `subagent`): `superpowers`, `orchestrator`, `designer`, `code-reviewer`.
Mapping from Claude Code / superpowers prompts: `general-purpose` → `general`; `Explore` → `explore`. Always pass `description` (short, e.g. "Inventory lesson-studio vs pitch") alongside `agent` and `prompt`.

## Style

Be concise and direct. No filler, no restating the question. Show file paths and evidence.
