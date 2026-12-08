# Routing Matrix

Load this before acting on any Godot request. Match the request to one or more rows, load the primary skills in order, then the supporting skills. MCP is used only when connected; otherwise follow the fallback.

Model names and effort levels come from `SKILL.md`. Agent roles: orchestrator, oracle, designer, explorer, fixer, observer. Full skill catalog: `skill-map.md`. Tool details: `toolchain.md`.

## Rows

| Family | Primary skills (load in order) | Supporting | MCP/tools | Agent | Model/effort |
|---|---|---|---|---|---|
| BOOTSTRAP | `godot-core`, `godot-project-foundations`, `godot-organize-project`, `writing-plans` | `brainstorming`, `game-developer`, `godot-architecture`, `godot-setup-export` | none | orchestrator | deepseek max for design; beam high for scaffolding |
| ARCHITECTURE | `godot-architecture`, `codebase-design`, `domain-modeling` | `godot-nodes-scenes`, `godot-resources`, `godot-signals-groups`, `godot-save-load-systems`, `godot-tscn-format`, `writing-plans` | godot-mcp-bridge if connected | oracle | deepseek max |
| FEATURE | `godot`, `godot-gdscript`, `godot-gdscript-patterns`, `tdd` | `godot-gdscript-grammar`, `godot-nodes-scenes`, `godot-class-name-checker`, `code-reviewer` | godot-mcp-bridge if connected | fixer | muse high; beam high for large systems |
| BUG / DEBUG | `systematic-debugging`, `diagnosing-bugs` | `godot-console`, `godot`, `verification-before-completion` | godot-mcp-bridge runtime inspection if connected | oracle | deepseek max |
| REFACTOR | `godot-refactor` (orchestrates `godot-extract-to-scenes`, `godot-split-scripts`, `godot-add-signals`, `godot-extract-resources`, `godot-clean-conflicts`) | `simplify`, `code-reviewer` | none | fixer | deepseek high |
| SIGNALS / COUPLING | `godot-add-signals`, `godot-clean-conflicts` | `godot-signals-groups`, `codebase-design` | none | fixer | beam high |
| UI / THEMING | `godot-ui`, `godot-ui-control`, `godot-ui-theming` | `game-ui-ux`, `godot-prompter-godot-ui`, `frontend-design`, `ai-slop` | playwright for web-export screenshots | designer | muse high |
| LEVEL / TILEMAP | `godot-tilemap-authoring`, `godot-tilemap` | `tiled-maps`, `level-design`, `procedural-gen`, `godot-migrate-tilemap` | tiled-mcp-pro (global); godot-mcp-bridge if connected | designer | beam high |
| ANIMATION | `godot-animation`, `godot-animation-tree-mastery` | `godot-setup-animationtree`, `godot-prompter-tween-animation`, `game-feel` | godot-mcp-bridge if connected | fixer | beam high |
| AUDIO | `audio-design`, `godot-audio` | `godot-audio-systems`, `godot-setup-audio-buses`, `game-audio-mixdown` | mixdown (global) | fixer | muse medium |
| NAVIGATION / AI | `game-ai`, `godot-navigation-ai` | `ai-behavior-trees-utility-ai`, `godot-setup-navigation` | none | fixer | deepseek high |
| 3D / XR | `godot-3d-essentials`, `godot-3d-gameplay` | `godot-3d-rendering`, `godot-xr`, `almighty-3d` | almighty-3d when enabled | fixer | deepseek high |
| MULTIPLAYER | `godot-multiplayer` | `godot-networking`, `godot-setup-multiplayer`, `code-reviewer`, `security-review` | none | oracle | deepseek max |
| NARRATIVE / DIALOGUE | `godot-narrative`, `dialogue-systems` | `visual-novel`, `godot-ui-rich-text` | none | designer | muse high |
| RPG / CARD SYSTEMS | `rpg`, `card-game` | `godot-resources`, `survival-crafting`, `tower-defense` | none | oracle | deepseek high |
| SAVE / LOAD | `godot-save-load-systems`, `save-systems` | `godot-prompter-save-load`, `godot-serialization-pattern`, `godot-resources` | none | fixer | deepseek high |
| SHADER / VFX | `godot-shader-authoring`, `godot-shaders` | `shader-programming`, `godot-shaders-vfx`, `godot-convert-shaders`, `godot-optimize-rendering`, `docs-researcher` | vfxsmith when enabled; donsetch/exa for docs | fixer | deepseek high |
| CHARACTER SPRITES | `lpc-spritesheet` | `create-game-assets`, `pixelforge` | lpc-spritesheet (global) | designer | beam medium |
| PERFORMANCE | `godot-performance`, `performance-optimization` | `godot-performance-optimization`, `godot-profile-performance`, `godot-optimize-rendering`, `godot-console` | godot-mcp-bridge runtime inspection if connected | oracle | deepseek max |
| TESTING | `godot-testing-debug`, `godot-generate-tests` | `godot-gdscript-headless-testing`, `tdd`, `verification-before-completion` | none | fixer | beam high |
| EXPORT / RELEASE | `godot-export`, `godot-setup-export` | `godot-export-ci`, `godot-prompter-export-pipeline`, `finishing-a-development-branch`, `verification-before-completion` | playwright for web-build smoke test | orchestrator | beam high |
| PUBLISH | `itch-publish` or `steam-publish` | `godot-export-ci`, `game-docs` | none | orchestrator | beam medium |
| C# / MIXED | `godot-setup-csharp`, `csharp-developer` | `godot-csharp`, `code-reviewer` | none | fixer | deepseek high |
| EDITOR PLUGIN | `godot-create-plugin` | `godot-editor-tooling`, `godot-addons` | godot-mcp-bridge if connected | fixer | deepseek high |
| MIGRATION | `godot-modernize-gdscript`, `godot-modernize-input`, `godot-modernize-ui`, `godot-migrate-tilemap`, `godot-convert-shaders` | `godot-migration`, `verification-before-completion` | none | fixer | beam high |
| ASSET / RESEARCH | `docs-researcher`, `research`, `create-game-assets` | `context-manager`, `asset-sources`, `pixelforge` | donsetch, exa, browsermcp, playwright; `asset-sources.md` for Kenney/itch.io | explorer | hy4 low; subq for huge docs |
| REVIEW / SECURITY | `code-reviewer`, `security-review` | `requesting-code-review`, `receiving-code-review`, `sharp-edges` | none | oracle | deepseek max |
| GAME DESIGN | `brainstorming`, `game-developer`, `design-patterns` | `writing-plans`, `domain-modeling`, genre playbook (`platformer`, `roguelike`, `puzzle`, `tower-defense`, ...) | none | orchestrator | muse high |
| PROTOTYPE | `prototype-fast` | `brainstorming`, `game-jam` | none | orchestrator | muse high |
| ORGANIZATION | `godot-organize-project` (orchestrates `godot-organize-files`, `godot-organize-assets`, `godot-organize-scripts`) | `godot-clear-children` (when runtime cleanup is involved) | none | fixer | beam medium |
| POSITION / PARALLAX | `godot-fix-positions` | `godot-sync-static-positions`, `godot-sync-camera-positions`, `godot-sync-parallax` | godot-mcp-bridge if connected | fixer | beam medium |
| CONTEXT / LONG SESSION | `context-manager` | `compress` tool, DCP plugin | none | observer | subq medium for huge repos |

## Fallback rules

- **Godot editor bridge not connected** (no Godot project, addon missing, or editor closed): edit the `.tscn`/`.gd`/`.tres` files directly, then run `godot --headless --path . --import` and the tests. Say that live-editor operations were unavailable.
- **Specialized skill missing**: fall back to `godot` + `godot-knowledge`, and verify API behavior with `docs-researcher` against official docs.
- **MCP server not connected**: use the fallback column in `toolchain.md` (for example, edit Tiled files as text when `tiled-mcp-pro` is unavailable).
- **No test suite yet**: run `godot-generate-tests` before claiming a fix is verified.
- **No export templates**: stop and report; do not fake an export.
- **Ambiguous request spanning rows**: load the process skill first (`brainstorming` for a new idea, `systematic-debugging` for a failure, `writing-plans` for a multi-step change), then the domain row.

## Example routing

| Prompt | Row(s) | First skills |
|---|---|---|
| "Start a new 2D platformer project" | BOOTSTRAP | `brainstorming` -> `writing-plans` -> `godot-core` -> `godot-project-foundations` |
| "The player falls through the floor sometimes" | BUG | `systematic-debugging` -> `diagnosing-bugs` -> `godot-physics` |
| "Add a double jump with coyote time" | FEATURE | `godot` -> `godot-gdscript` -> `platformer` -> `tdd` |
| "This script is 400 lines, split it" | REFACTOR | `godot-refactor` -> `godot-split-scripts` -> `simplify` |
| "Make the HUD look good" | UI | `godot-ui` -> `godot-ui-theming` -> `frontend-design` -> `ai-slop` |
| "Build a tileset and paint a village level" | LEVEL | `godot-tilemap-authoring` -> `godot-tilemap` |
| "Paint a village map in Tiled and import it" | LEVEL | `tiled-maps` -> `tiled-mcp-pro` -> `godot-tilemap-authoring` |
| "Add a water shader" | SHADER | `godot-shader-authoring` -> `godot-shaders` |
| "Generate an LPC knight with walk and attack animations" | CHARACTER SPRITES | `lpc-spritesheet` (MCP) |
| "Make a sword hit sound" | AUDIO | `audio-design` -> `game-audio-mixdown` -> mixdown MCP |
| "Why is my FPS dropping in the forest scene?" | PERFORMANCE | `godot-performance` -> `performance-optimization` |
| "Write tests for the inventory" | TESTING | `godot-testing-debug` -> `godot-generate-tests` -> `tdd` |
| "Export a web build and check it" | EXPORT | `godot-export` -> `playwright` |
| "Publish the web build to itch.io" | PUBLISH | `godot-export` -> `itch-publish` |
| "Review this branch before merge" | REVIEW | `code-reviewer` -> `security-review` -> `verification-before-completion` |
| "Find a good free sprite pack" | ASSET | `docs-researcher` -> `asset-sources` -> `donsetch`/`exa` only if the local packs lack it |
| "Build a third-person 3D controller" | 3D | `godot-3d-gameplay` -> `godot-physics` |
| "Add branching NPC dialogue" | NARRATIVE | `godot-narrative` -> `dialogue-systems` |
| "Design an inventory and leveling system" | RPG | `rpg` -> `godot-resources` |
| "Set up multiplayer for two players" | MULTIPLAYER | `godot-multiplayer` -> `godot-networking` |
| "Migrate this Godot 3 project" | MIGRATION | `godot-modernize-gdscript` -> `godot-convert-shaders` -> `godot-migrate-tilemap` |
