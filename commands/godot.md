---
description: Do a Godot task through the game-studio-director routing
---
Load `game-studio-director` first, then follow its routing for this task.

Rules: GDScript 2.0 with strict static typing, target the project's Godot version (local engine 4.6.3), signals over hard references, `TileMapLayer` not `TileMap`. Use `godot-mcp-bridge` for live scene/node edits when the project has the addon and the editor is running; otherwise edit files directly and validate headless.

$ARGUMENTS
