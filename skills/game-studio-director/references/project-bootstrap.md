# Project Bootstrap

Use this when starting a new Godot project or when the project has no reliable structure yet. Bootstrapping is a BOOTSTRAP lane task: `godot` + `godot-organize-project` + `writing-plans`, with `brainstorming` first when the game idea is still vague.

## Preflight (always)

```bash
godot --version                 # local engine: 4.6.3
ls project.godot 2>/dev/null     # existing project?
git rev-parse --show-toplevel    # repo root, if any
git status --short --branch
```

Read the project `AGENTS.md` if it exists. If it does not, create one from the template below. Never assume a Godot version newer than the one in `project.godot`.

## Canonical layout

```text
project.godot
.gitignore
.gitattributes
AGENTS.md
README.md
docs/
  GDD.md                 # game design document
  ARCHITECTURE.md        # scene tree, autoloads, data flow
  ART-DIRECTION.md       # palette, texel density, outline rule, lighting
  DECISIONS.md           # ADR-style decisions
  ASSET-REGISTRY.md      # asset provenance: source, license, date
assets/
  sprites/  audio/  fonts/  shaders/  music/  icons/
scenes/
  main/  ui/  levels/  entities/  components/
scripts/
  autoload/  systems/  components/  resources/
resources/
  tilesets/  materials/  data/
tests/
  unit/  integration/
addons/
export_presets.cfg
```

Rules: one scene per feature, one script per scene by default, shared data as `.tres` resources, tests mirror the `scripts/` structure.

## project.godot essentials

```ini
config_version=5

[application]
config/name="My Game"
run/main_scene="res://scenes/main/main.tscn"
config/features=PackedStringArray("4.6", "GL Compatibility")

[display]
window/size/viewport_width=1280
window/size/viewport_height=720
window/stretch/mode="canvas_items"

[rendering]
renderer/rendering_method="gl_compatibility"
renderer/rendering_method.mobile="gl_compatibility"
textures/canvas_textures/default_texture_filter=0   # nearest, pixel art
```

- 2D and web targets: `gl_compatibility`. 3D desktop: `forward_plus`. Check the project's existing renderer before changing it.
- Set the main scene early; a project with no main scene cannot be smoke-tested.
- Pixel art: nearest filtering, no mipmaps unless the art is high resolution.

## Autoloads

Keep the set minimal and single-purpose:

| Autoload | Responsibility |
|---|---|
| `Events` | global signal bus only |
| `Save` | save/load and version migration |
| `Audio` | bus volumes and pooled SFX |

Avoid a god-object `Game` autoload. Pure utilities belong in static classes (`class_name` + `static func`), not autoloads.

## Input map

Define actions in Project Settings -> Input Map, never raw key checks in code. Naming: `move_left`, `move_right`, `jump`, `attack`, `ui_*` for menus. Use `Input.get_vector("move_left", "move_right", "move_up", "move_down")`.

## Physics layers and groups

Name collision layers in Project Settings (`player`, `enemy`, `world`, `hazard`, `pickup`). Use groups for broad queries (`enemies`, `interactables`) and signals for specific communication.

## Git

```bash
git init
printf '.godot/\n/android/\n' > .gitignore
git add -A
git commit -m "chore: bootstrap Godot project"
git remote add origin <url>
git push -u origin main
```

Commit `.import` files and `export_presets.cfg`; never commit `.godot/`, exported builds, or secrets. If `export_presets.cfg` contains store credentials, keep those in the environment instead.

## Export presets early

Configure at least one preset on day one (Linux or Web) so packaging never becomes a last-minute surprise. Verify templates:

```bash
godot --headless --path . --export-release "Linux/X11" build/game.x86_64
```

If it fails with missing templates, install them through the editor (Editor -> Manage Export Templates) or report the blocker. Never fake an artifact.

## Tests

Install GUT under `addons/gut/`, enable the plugin, and create `tests/unit` + `tests/integration`. Then use `godot-generate-tests` for the first suites. Minimum bootstrap suite: main scene loads, autoloads exist, save round-trip.

## Project AGENTS.md template

```markdown
# <Project> agent rules

- Engine: Godot <version> (<renderer>), GDScript 2.0.
- Run: `godot --path .`
- Import: `godot --headless --path . --import`
- Tests: `godot --headless -s addons/gut/gut_cmdln.gd -gdir=res://tests -gexit`
- Export: `godot --headless --export-release "<preset>" <path>`
- MCP: godot-mcp enabled only when the editor addon is running.
- Assets: record source/license/date in docs/ASSET-REGISTRY.md.
- Never hand-edit .import/.uid/.godot/tile_map_data.
```

## Definition of done for bootstrap

1. `godot --headless --path . --import` exits 0.
2. The main scene boots headless without errors.
3. One test runs and passes.
4. First commit is pushed to the remote.
5. `docs/` has GDD, architecture, art direction, decisions, asset registry stubs.

Report the evidence using the template in `SKILL.md`.
