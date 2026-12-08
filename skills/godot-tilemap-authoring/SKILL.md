---
name: godot-tilemap-authoring
description: Use when building or editing Godot tilemaps and tilesets - TileMapLayer setup, atlas sources, terrain autotiling, tile collision, navigation baking, y-sort, custom data, runtime painting, large worlds, or migrating legacy TileMap - and when routing tilemap work to the right skills and MCP tools.
---

# Godot Tilemap Authoring (middleware)

Tilemap work spans scene editing, TileSet resources, physics, navigation, and shaders. This skill routes each need and carries the core Godot 4.3+ knowledge.

## Route first

| Need | Load / use |
|---|---|
| GDScript that paints or queries cells | `godot` |
| Scene/node structure for the level | `godot-scene`, `godot-tscn-format` |
| Migrate a Godot 4.0-4.2 TileMap | `godot-migrate-tilemap` |
| Live painting / node inspection in the editor | godot-mcp (when connected) |
| Tile material or terrain-blend shader | `godot-shader-authoring` |
| NavigationRegion2D / NavigationAgent2D setup | `godot-setup-navigation` |
| Physics body setup on top of tile collisions | `godot` |
| Asset import and texture settings | `godot-organize-assets` |
| Performance of a large map | `godot-profile-performance`, `godot-optimize-rendering` |
| Official TileMapLayer / TileSet docs | `docs-researcher` + `donsetch`/`exa` |
| External Tiled maps | no Tiled MCP here; use a Tiled importer addon or build the level in Godot |

## Version rule

Godot 4.3 replaced `TileMap` with `TileMapLayer`. The local engine is 4.6.3. Never create a new `TileMap`; one `TileMapLayer` node per logical layer (ground, walls, decoration, collision).

```text
Level (Node2D)
├── Ground (TileMapLayer)        # no collision
├── Walls (TileMapLayer)         # collision enabled
├── Decorations (TileMapLayer)   # y-sorted
├── Entities (Node2D)
└── NavigationRegion2D           # baked from Ground/Walls
```

## TileSet anatomy

A `TileSet` resource contains:

- **Tile size** (`tile_size`, e.g. 16x16).
- **Sources** - usually a `TileSetAtlasSource` per texture, or a `TileSetScenesCollectionSource` for interactive scene tiles.
- **Physics layers** - collision polygons and layer/mask per tile.
- **Navigation layers** - navigation polygons per tile.
- **Terrain sets** - terrain types and peering bits for autotiling.
- **Custom data layers** - per-tile gameplay data (`damage`, `speed`, `is_liquid`).
- **Occlusion layers** - light occlusion polygons (2D lighting).

Each cell in a `TileMapLayer` is `(source_id, atlas_coords, alternative_tile)`. Alternative tiles let one atlas tile carry different collision, terrain, or data.

## Workflow A - author in the editor

1. Import the tileset texture (`lossless` compression, mipmaps off for pixel art, nearest filter).
2. Select the `TileMapLayer` -> TileSet -> New TileSetAtlasSource -> drag the texture -> set texture region size.
3. Create tiles in the atlas, then paint in the TileMap panel.
4. Add physics layers, assign collision polygons, and set the layer/mask on the TileSet physics layer.
5. Add terrain sets and peering bits if you want autotiling.
6. Add custom data layers for gameplay metadata.
7. Enable collision/navigation on the `TileMapLayer` as needed.

Use godot-mcp for live painting and inspection when it is connected.

## Workflow B - generate the TileSet headlessly (reproducible)

Hand-building the TileSet in the editor is fine, but a generator script is reviewable and repeatable. Never hand-edit tile data in `.tscn` files.

```gdscript
# tools/generate_tileset.gd
# Run: godot --headless --path . -s res://tools/generate_tileset.gd
extends SceneTree

const TEXTURE_PATH := "res://assets/sprites/tiles.png"
const OUTPUT_PATH := "res://resources/tilesets/terrain.tres"
const TILE_SIZE := Vector2i(16, 16)
const ATLAS_COLUMNS := 8

func _init() -> void:
    var tileset := TileSet.new()
    tileset.tile_size = TILE_SIZE

    var source := TileSetAtlasSource.new()
    source.texture = load(TEXTURE_PATH)
    source.texture_region_size = TILE_SIZE
    var source_id := tileset.add_source(source)

    for x in ATLAS_COLUMNS:
        source.create_tile(Vector2i(x, 0))

    # Physics layer 0: solid ground.
    tileset.add_physics_layer()
    tileset.set_physics_layer_collision_layer(0, 1)
    var solid := source.get_tile_data(Vector2i(0, 0), 0)
    solid.set_collision_polygons_count(0, 1)
    solid.set_collision_polygon_points(
        0, 0, PackedVector2Array([
            Vector2(-8, -8), Vector2(8, -8), Vector2(8, 8), Vector2(-8, 8),
        ])
    )

    var error := ResourceSaver.save(tileset, OUTPUT_PATH)
    if error != OK:
        push_error("Failed to save tileset: %s" % error_string(error))
        quit(1)
        return
    print("Saved %s (source %d)" % [OUTPUT_PATH, source_id])
    quit()
```

Keep generator scripts under `tools/` and their output under `resources/tilesets/`; commit both.

## Painting and querying at runtime

```gdscript
@onready var ground: TileMapLayer = $Ground

func paint_cell(cell: Vector2i) -> void:
    ground.set_cell(cell, 0, Vector2i(1, 0), 0)

func read_cell(cell: Vector2i) -> void:
    var source_id := ground.get_cell_source_id(cell)
    if source_id == -1:
        return
    var data: TileData = ground.get_cell_tile_data(cell)
    if data != null and data.get_custom_data("is_hazard") as bool:
        print("hazard at ", cell)

func world_to_cell(world: Vector2) -> Vector2i:
    return ground.local_to_map(ground.to_local(world))
```

Useful methods: `set_cell`, `erase_cell`, `get_cell_source_id`, `get_cell_atlas_coords`, `get_cell_tile_data`, `get_used_cells`, `local_to_map`, `map_to_local`, `clear`.

## Terrain autotiling (4.3+)

```gdscript
func paint_terrain(cells: Array[Vector2i]) -> void:
    ground.set_cells_terrain_connect(cells, 0, 0, true)
```

`set_cells_terrain_connect(cells, terrain_set, terrain, ignore_empty_terrains)` picks matching tiles for the painted cells and their neighbors. `set_cells_terrain_path` is the path variant. Terrain works best when the TileSet has complete peering-bit coverage for the terrain.

## Physics

- Add a physics layer on the TileSet, set its collision layer/mask, and assign collision polygons per tile.
- Enable `collision_enabled` on the `TileMapLayer`.
- Keep decorations and background layers collision-free.
- Use separate layers for one-way platforms if they need different collision behavior.

## Navigation

- Add a navigation layer to the TileSet and assign navigation polygons per walkable tile.
- Add a `NavigationRegion2D` and bake its `NavigationPolygon` using the tilemap layers as source geometry (editor: Bake NavigationPolygon; runtime: `NavigationServer2D` bake helpers).
- `NavigationAgent2D` then paths across the baked region. Load `godot-setup-navigation` for the full flow.

## Y-sort and scene tiles

- Set `y_sort_enabled = true` on the `TileMapLayer` and `y_sort_origin` on each `TileData` so the player sorts correctly with tall tiles.
- `TileSetScenesCollectionSource` turns a cell into an instantiated scene (chests, doors, enemies). Use it for interactive objects instead of piling logic into tile custom data.
- Keep the scene tile small and data-driven; its script should not depend on the level.

## Large worlds

- Split a huge world into chunk scenes or multiple `TileMapLayer` nodes with limited visibility (`VisibleOnScreenNotifier2D` / streaming).
- Use `rendering_quadrant_size` to balance batching.
- Avoid one enormous layer with millions of cells; profile before optimizing.
- The `TileMapLayer` collision shapes are generated from the tiles - too many tiny polygons hurts physics. Merge collision polygons per tile.

## Import settings for pixel art

- Project setting: `textures/canvas_textures/default_texture_filter = 0` (nearest).
- Texture import: `Compress Mode` = Lossless, `Mipmaps` = off, `Filter` = nearest.
- Keep tile size consistent with the texture region; mismatched sizes cause bleeding - add 1px padding to atlas tiles if needed.

## Migration from TileMap

Load `godot-migrate-tilemap`. It converts a legacy `TileMap` to one `TileMapLayer` per layer, remaps TileSet layers, and preserves custom data. Verify visually after migration and run the level tests.

## Anti-patterns

- Creating a new `TileMap` node (deprecated in 4.3+).
- Hand-editing `tile_map_data` in a `.tscn`.
- One layer for everything (ground + walls + decoration).
- Collision on decorative tiles.
- Hand-drawn terrain instead of using terrain sets.
- Texture filter left on linear for pixel art.
- Forgetting to reimport after editing the tileset texture.
- Using `get_cell_tile_data` in `_process` for every cell.

## Verification

1. `godot --headless --path . --import` exits 0.
2. Level scene loads headless with no errors.
3. A script test asserts: used cells > 0, expected layers exist, collision layer has shapes, navigation polygon is baked.
4. Visual check: screenshot via godot-mcp or run the game.
5. Performance check for large maps.

Report using the template in `game-studio-director/SKILL.md`.
