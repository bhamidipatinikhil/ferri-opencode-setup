---
name: lpc-spritesheet
description: "Generate LPC (Liberated Pixel Cup) character spritesheets for 2D games: compose layered body parts, animations (walk/idle/attack/cast), and export sprite sheets + metadata. Uses the lpc-spritesheet-mcp server. Use for 2D character art, RPG sprites, LPC-based games."
---

# LPC Spritesheet Skill

Generates Universal LPC Spritesheet characters via the bundled `lpc-spritesheet-mcp` server (assets pre-installed at `~/.lpc-spritesheet/lpc-generator-src`).

## Activation
Load this skill to enable the `lpc-spritesheet` MCP tools for the session.

## Usage
- Browse available layers/items, compose a character, render frames, export sprite sheet + JSON atlas.
- Assets are read-only; generated output goes to your specified path.

## Notes
- Server runs via sanitized launcher `~/.local/share/gamedev-mcp/bin/lpc-spritesheet-mcp`.
- First run may take a moment while npx caches the package.
