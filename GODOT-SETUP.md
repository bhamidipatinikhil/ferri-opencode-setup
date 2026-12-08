# Godot setup

## Installed globally (this config)

145 Godot/game-dev skills in `~/.config/opencode/skills/` (277 skills total in the install) from:

- `Asreonn/godot-superpowers` (29: migration, refactor, performance, tests, navigation, multiplayer, animation, shaders, C#, export, plugins)
- `shihabshahrier/Godot-Skill` (`godot`: GDScript 2.0, strict typing, style guide)
- `fenixnix/Godot-Skills` (12: grammar, `.tscn`, AutoLoad, pooling, singleton, serialization)
- `godot-gdscript-patterns` (from the local skill library: signals, scenes, state machines, optimization)
- 102 more game-dev skills ported from `~/.omo/agent/skills`: architecture, save/load, physics, AI, animation, UI theming, audio design + mixdown, 3D/XR, multiplayer, narrative, RPG/card, genre playbooks, testing, export, publish, Tiled, LPC, pixelforge, vfxsmith and the GodotPrompter pack.

Plus 5 general skills from `jshsakura/awesome-opencode-skills`: `game-developer`, `csharp-developer`, `code-reviewer`, `docs-researcher`, `context-manager`.

Plus 3 studio middleware skills:

- `game-studio-director` - routes every Godot prompt to the right skills/MCP/model/effort and runs the production pipeline.
- `godot-shader-authoring` - shader routing plus canvas_item/spatial/particle knowledge.
- `godot-tilemap-authoring` - TileMapLayer/TileSet routing plus tilemap knowledge.

Keep the `godot-lsp-bridge` LSP for `.gd` / `.gdshader`.

## Per Godot project (run inside the project)

### Studio framework (OpenCode Game Studios)

```bash
git clone --depth 1 https://github.com/striderZA/OpenCodeGameStudios.git /tmp/ocgs
cp -r /tmp/ocgs/.opencode /tmp/ocgs/.agents /tmp/ocgs/AGENTS.md .
node .opencode/modules/install.mjs add core engine-godot programming design qa
```

Add `art audio` when the project needs them. Lighter C#-first alternative:
`gwtt/Open-Code-Godot-Studio` - copy its `.opencode/` and `OPENCODE.md`.

### Live editor MCP

Global MCP toolchain (always on, no Godot project needed): `tiled-mcp-pro` (Tiled maps), `lpc-spritesheet` (character sheets), `mixdown` (SFX), `pixelforge` (pixel art), plus `playwright`, `browsermcp`, `donsetch`, `exa`, `context7`. Details: `skills/game-studio-director/references/toolchain.md`.

Two Godot editor bridges, both **disabled globally** because they target the session working directory and refuse to start outside a Godot project:

- **Primary: `godot-mcp-bridge`** (TomasLucasUTN, 237 tools): scene edits through the live tree with undo, scene diffing, GDScript LSP, play-test loop, headless export. Wrapper: `~/.local/share/gamedev-mcp/bin/godot-mcp-bridge`; addon install: `npx godot-mcp-bridge install`.
- **Alternative: `KeeVeeG/godot-mcp`** (`@keeveeg/godot-mcp`, 300+ tools across 40+ modules): addon zip from Releases; WebSocket bridge with undo/redo, runtime inspection, input recording, screenshots, testing.

Per project:

1. Install the addon (`npx godot-mcp-bridge install`, or extract the KeeVeeG addons zip into the project root).
2. Open the project in Godot: Project -> Project Settings -> Plugins -> enable the bridge plugin.
3. Project override in the project's `opencode.json` (required, since the global entry is disabled; start OpenCode inside the Godot project directory):

```json
{
  "mcp": {
    "servers": {
      "godot-mcp-bridge": {
        "type": "local",
        "command": ["/home/nikhil/.local/share/gamedev-mcp/bin/godot-mcp-bridge"],
        "disabled": false
      }
    }
  }
}
```

4. Optional safety: create `godot_mcp_config.json` in the project root to disable destructive tools:

```json
{
  "enabled_tools": {
    "delete_scene": false,
    "reload_project": false,
    "execute_editor_script": false
  }
}
```

`hi-godot/godot-ai` remains an option only on Godot 4.7+ (46 tools / 120+ operations, `uv`; GDScript fully supported, C# text-only).

Both are complementary to the Markdown skills: the skills teach patterns, the MCP gives live editor control.

### Optional

- GodotPrompter (antigravityskills.com, 59 skills): now installed as the `godot-prompter-*` skills (shader/audio/XR/LimboAI/Dialogue Manager subsets).
- Godot Asset Library asset 5070 "Agent Tools": headless scripted-input runs, screenshots, JSON state dumps for playtesting.
