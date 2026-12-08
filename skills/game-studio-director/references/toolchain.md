# Toolchain & MCP Map

Which tool to use, where it runs, and what to fall back to. Load `skill-map.md` for which skill to use; this file is for the servers, binaries and asset pipelines.

## MCP servers

Global servers are configured in `~/.config/opencode/opencode.json` and available in every session. Godot editor bridges are project-bound and disabled globally.

| Server | Scope | Tools | Use for | Fallback |
|---|---|---|---|---|
| `tiled-mcp-pro` | global | 51 | Tiled maps/tilesets (TMJ/TSJ/TMX/TSX/TX) under `TILED_PROJECT_DIR`: create maps, paint layers, render previews, apply change sets | edit map files as text + `godot-tilemap-authoring` |
| `lpc-spritesheet` | global | 13 | LPC character sheets: compose body parts, walk/idle/attack/cast animations, export sheet + metadata | Kenney/itch sprites via `create-game-assets` |
| `mixdown` | global | 19 | Procedural SFX as JSON recipes rendered to WAV/OGG/FLAC, spectrograms, variants, audition page | source a CC0 sound and register it |
| `pixelforge` | global | 8 | Pixel-art sprites, palettes, animation frames as PNG (no native deps) | `create-game-assets` / LPC |
| `playwright` | global | 25 | Web-export smoke tests, page screenshots, itch.io generator apps | `browsermcp` |
| `browsermcp` | global | 1 | The user's own Chrome when their session or downloads matter | `playwright` |
| `donsetch` | global | 4 | Fetch/search/crawl docs and reference pages | `exa` |
| `exa` | global | 2 | Web search | `donsetch` |
| `context7` | global | 2 | Library/framework docs before writing code against an API | `docs-researcher` + `donsetch` |
| `godot-mcp-bridge` | per project, disabled | 237 | Live editor: scene-tree edits with undo, scene diff, GDScript LSP, play-test loop, headless export | text edits + headless validation |
| `godot-mcp` (KeeVeeG) | per project, disabled | 300+ | Alternative Godot editor bridge | same |
| `vfxsmith` | remote, disabled | - | Pixel VFX generation (OAuth + credits) | `godot-shader-authoring` |
| `almighty-3d` | remote, disabled | - | 3D asset pipeline (server requires a challenge handshake; enable when it accepts the client) | import models manually with `godot-3d-*` skills |

## Environment variables

| Variable | Default on this machine | Used by |
|---|---|---|
| `TILED_PROJECT_DIR` | `~/.local/share/gamedev-mcp/tiled-projects` | `tiled-mcp-pro` |
| `LPC_ASSETS_DIR` | `~/.lpc-spritesheet/lpc-generator-src` | `lpc-spritesheet` |
| `KENNEY_ASSETS_DIR` | `~/Downloads/season 1/Downloads 3/Kenney Game Assets All-in-1 3.8.0` | asset sourcing |
| `ITCH_APPS_DIR` | `~/.config/itch/apps` | itch.io generators |

## Asset pipelines

1. **Kenney (CC0) props/UI/audio** - copy only the files you need into `assets/kenney/<pack>/`, keep the pack's `License.txt`, add a registry entry. Never import the whole all-in-1 tree.
2. **itch.io generators (random art)** - serve the app folder over local HTTP, drive it with `playwright`/`browsermcp`, export the PNG, check the per-author license, add a registry entry.
3. **LPC characters** - `lpc-spritesheet` MCP -> `assets/characters/lpc/<batch>/` plus the JSON atlas/manifest.
4. **Tiled levels** - `tiled-mcp-pro` -> edit project-relative maps -> preview -> apply -> import into Godot as `TileMapLayer`.
5. **SFX** - `mixdown` recipe -> render WAV/OGG -> audition page -> `assets/audio/sfx/`.
6. **Pixel art** - `pixelforge` -> PNG -> `assets/sprites/`.
7. **VFX** - `vfxsmith` when enabled, otherwise `godot-shader-authoring` + `godot-shaders-vfx`.
8. **3D** - `almighty-3d` when enabled, otherwise import GLB/GLTF and use `godot-3d-essentials`, `godot-3d-rendering`.

Every asset gets a registry entry: name, source, author, license, date, files copied.

## Live Godot editor MCP (per project)

1. Install the addon: `npx godot-mcp-bridge install` (bridge) or the KeeVeeG addon from its Releases into `addons/godot_mcp/`.
2. Enable the plugin in Project Settings -> Plugins.
3. Add a project `opencode.json` override and set `"disabled": false` for the bridge you use.
4. Run OpenCode from the Godot project root - these bridges locate the project from the working directory.

Use the editor bridge for live tree edits and runtime inspection. Text edits plus `godot --headless --path . --import` and tests always work without it.

## Publish

- Export: `godot-export`, `godot-export-ci`, `godot-prompter-export-pipeline`.
- itch.io: `itch-publish` (butler push).
- Steam: `steam-publish` (steamcmd, depots).

## Health check

```bash
python3 -m json.tool ~/.config/opencode/opencode.json >/dev/null
opencode debug config
opencode --standalone --print-logs run -m opencode_go/hy4-flash --archived "Reply with exactly: SMOKE_OK"
# then grep the log for 'mcp connected' / 'mcp connect failed'
godot --headless --version
bd --version
```
