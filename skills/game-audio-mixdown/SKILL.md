---
name: game-audio-mixdown
description: "Design, edit, analyze, and batch-export game sound effects as deterministic synthesis recipes (JSON) rendered to WAV/OGG/FLAC, with spectrograms, linting, variants, and an audition page. Uses mixdown (ehm-93/audio-mcp). Use for SFX, game audio, and procedural sound design without needing to hear the result."
---

# Game Audio (Mixdown) Skill

Procedural SFX design via the bundled `mixdown` MCP server (pure JS + wasm, no native compile — NixOS-friendly).

## Activation
Load this skill to enable the `mixdown` MCP tools.

## Usage
- Workspace defaults to `~/.local/share/gamedev-mcp/sfx-workspace` (created on first run).
- Create recipes, render, lint, make variants, export OGG/WAV for Godot.
- Human reviews via the generated `audition/index.html`.
