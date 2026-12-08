---
name: tiled-maps
description: "Inspect and edit Tiled map assets (TMJ/TSJ/TMX/TSX/TX) for Godot 4 tilemaps: create maps, tilesets, layers, paint tiles, render previews. Uses tiled-mcp-pro. Use for 2D level design, tilemaps, and Godot TileMap/TileSet workflows."
---

# Tiled Maps Skill

Tiled map editing via the bundled `tiled-mcp-pro` server.

## Activation
Load this skill to enable the `tiled-mcp-pro` MCP tools.

## Configuration
Set `TILED_PROJECT_DIR` to your Tiled project root (defaults to `~/.local/share/gamedev-mcp/tiled-projects`). The launcher reads this env var.

## Usage
- `tiled_get_capabilities` first; then create/edit maps, tilesets, layers.
- All paths are project-relative; mutations go through preview → approve → apply.
