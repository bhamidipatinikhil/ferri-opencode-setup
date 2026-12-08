# Godot Standards

Engineering reference for every Godot task. The `godot` skill is the primary source; this file condenses the rules the director enforces.

## GDScript 2.0

- Target Godot 4.3+ syntax. The local engine is 4.6.3; never use an API newer than the project's engine.
- Strict static typing on every variable, parameter, and return type:

```gdscript
var speed: float = 400.0
var enemies: Array[Enemy] = []
func calculate_damage(base: float, multiplier: float) -> float:
    return base * multiplier
func take_damage(amount: int) -> void:
    _health -= amount
```

- Use `:=` only when the type is obvious from the right side.
- Naming: files `snake_case.gd`, classes/nodes `PascalCase`, functions/variables `snake_case`, signals past tense `snake_case`, constants `CONSTANT_CASE`.
- Script ordering: annotations, `class_name`, `extends`, docstring, signals, enums, constants, static vars, exports, vars, `@onready`, `_static_init`, static funcs, lifecycle callbacks, public methods, private methods, inner classes.
- Booleans use `and`/`or`/`not`; no `&&`, `||`, `!`. No one-line condition + statement. No backslash continuation; wrap in parentheses.
- Comments explain WHY, never WHAT.
- Keep scripts under ~150 lines; split by responsibility (`godot-split-scripts`).

## Godot 3 syntax is banned

| Banned | Required |
|---|---|
| `yield` | `await` |
| `emit_signal("name")` | `name.emit()` |
| `connect("sig", target, "method")` | `sig.connect(callable)` |
| `TileMap` | `TileMapLayer` |
| `File` / `Directory` | `FileAccess` / `DirAccess` |
| `export var` / `onready var` | `@export` / `@onready` |
| `KinematicBody2D` | `CharacterBody2D` |
| `move_and_slide(velocity)` | set `velocity`, then `move_and_slide()` |
| `deg2rad` / `rad2deg` | `deg_to_rad` / `rad_to_deg` |
| `instance()` | `instantiate()` |

## Scenes and nodes

- Compose scenes; prefer small reusable scenes over deep inheritance.
- Communication: parent -> child direct calls; child -> parent signals; sibling -> sibling through the parent or a signal bus.
- Never use `get_parent()` or `get_node("../Sibling")` for cross-node communication.
- One scene = one responsibility. Attach one script to the scene root.
- Set node ownership when building scenes from code, or the nodes will not be saved in the packed scene.
- Use `@onready var x: Type = %UniqueName` with scene-unique names for stable references.

## Resources and data

- Data lives in `.tres` resources, not `const` dictionaries: items, stats, levels, dialogue.
- Custom resource:

```gdscript
class_name WeaponData
extends Resource

@export var display_name: String = ""
@export var damage: int = 1
@export var cooldown: float = 0.5
@export var icon: Texture2D
```

- Presentation nodes read resources; managers mutate them. Do not store scene references inside resources.
- Use `ResourceLoader.load_threaded_request()` for big assets in exported builds.

## Save / load

- All writes go to `user://`; `res://` is read-only in exported games.
- Version every save and migrate on load:

```gdscript
class_name SaveData
extends Resource

@export var version: int = 1
@export var player_position: Vector2 = Vector2.ZERO
@export var unlocked_levels: Array[String] = []
```

```gdscript
const SAVE_PATH := "user://save.tres"

func save_game(data: SaveData) -> Error:
    return ResourceSaver.save(data, SAVE_PATH)

func load_game() -> SaveData:
    if not FileAccess.file_exists(SAVE_PATH):
        return SaveData.new()
    var data: SaveData = ResourceLoader.load(SAVE_PATH) as SaveData
    return data if data != null else SaveData.new()
```

- JSON for human-readable or cross-version data; `ResourceSaver` for Godot-native data.
- Never save node paths that can change. Save IDs, then resolve through a registry.
- Write to a temp file and rename for atomic saves.

## Input

- Use the Input Map only: `Input.get_axis`, `Input.get_vector`, `Input.is_action_just_pressed`.
- Never check raw keys (`Input.is_key_pressed(KEY_A)`) in gameplay code.
- Buffer and coyote-time jumps in a `_process`/`_physics_process` controller, not in the UI.

## UI

- Use `Control` anchors/containers, not absolute offsets. Test at 1280x720, 1920x1080, and a narrow window.
- Theme via a `Theme` resource (fonts, colors, styleboxes); no per-node font overrides.
- Focus order, keyboard/gamepad navigation, and readable contrast are required.
- Keep UI scenes separate from gameplay scenes; connect through signals or the event bus.

## Audio

- Bus layout: `Master -> Music, SFX, UI, Ambient`. Set volumes in the `Audio` autoload.
- Pool `AudioStreamPlayer` nodes; never instantiate one per shot in `_process`.
- Clamp to avoid clipping; test mute and bus-disabled paths.
- Use `AudioStreamPlayer2D` for positional sound, with attenuation configured.

## Animation

- `AnimationPlayer` for authored clips; `AnimationTree` for state machines and blending.
- Drive state with a `StringName` parameter or enum, never magic strings scattered across scripts.
- Await `animation_finished` instead of polling.

## Physics

- Use `_physics_process(delta)` for movement and `move_and_slide()`; use `_process` for visuals.
- Configure collision layers/masks per node and document the layer names.
- Use `Area2D` for triggers/hitboxes, `CharacterBody2D` for controlled actors, `RigidBody2D` only when real physics is wanted.
- Never set positions of physics bodies every frame; move them with physics methods.

## Shaders and tilemaps

- Shader work: load `godot-shader-authoring`.
- Tilemap work: load `godot-tilemap-authoring`.
- Never hand-edit `tile_map_data`, generated TileSets, or imported texture data.

## Performance

- Cache node references in `@onready`; no `get_node()` in loops.
- No allocations in `_process` (avoid `.new()`, string concatenation, array copies per frame).
- Pool bullets, particles, damage numbers, enemies.
- Profile with the Godot profiler before optimizing; measure frame time, draw calls, and memory.
- Prefer `visible = false` or removing from the tree for idle entities; disable `_process` when not needed (`set_process(false)`).

## Version safety

- Check `godot --version` and the project's `project.godot` feature string.
- When an API may be version-specific, verify with `docs-researcher` against the official docs before writing code.
- Do not copy 4.7+ snippets into a 4.6.3 project.

## Code review checklist

- Typed, modern GDScript; no Godot 3 syntax.
- No hand-edited generated files.
- Signals instead of cross-node lookups.
- Resources for data, nodes for presentation.
- Save/load versioned and `user://` only.
- Tests updated and passing; import log clean.
- No secrets, no stray debug prints, no TODO stubs.
