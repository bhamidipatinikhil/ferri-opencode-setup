---
name: godot-mcp-bridge
description: "High-capability Godot 4 MCP bridge (237 tools): scene edits through the live editor tree with undo, scene diffing, GDScript LSP, runtime play-test loop, headless export. Requires installing the Godot addon in your project (`npx godot-mcp-bridge install`) and a running Godot editor. Use for deep Godot editor automation beyond Coding-Solo godot-mcp."
---

# Godot MCP Bridge Skill

Bundles the `godot-mcp-bridge` MCP server (TomasLucasUTN). The server itself runs via npx; the Godot-side addon must be installed per project.

## Activation
Load this skill to enable the bridge MCP tools.

## Per-project setup
Run in your Godot project directory:
  npx godot-mcp-bridge install
  npx godot-mcp-bridge doctor
Then launch Godot with the addon enabled.
