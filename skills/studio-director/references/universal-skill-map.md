# Universal Skill Map

Index of everything `studio-director` can route to beyond the game lanes. Game skills live in `../game-studio-director/references/skill-map.md` — not duplicated here.

Counts verified 2026-12-08: `skills/` = 277 (106 godot-*, 114 *-category-pointer, 57 concrete general). Vault `skill-libraries/` = 108 groups, ~2604 SKILL.md. Plugin-runtime workflow skills are available even when not under `skills/`.

## 57 concrete general skills (in `skills/`, non-godot non-pointer)

| Skill | Use for |
|---|---|
| `ai-behavior-trees-utility-ai` | Behavior trees / utility AI code (engine-neutral) |
| `almighty-3d` | 3D asset pipeline MCP (GLB/FBX/USDZ/VRM, import code, gallery, text/image-to-3D when enabled) |
| `audio-design` | Bus layout, mixing, ducking, adaptive music, SFX variation |
| `camera-systems` | 2D follow / 3D orbit / FPS look cameras |
| `card-game` | Cards-as-data, deck zones, trigger stack, seeded shuffles |
| `code-reviewer` | Maintainability + design-clarity review |
| `company-research` | Company deep dives (Exa: competitors, funding, news, leadership) |
| `csharp-developer` | C# / .NET services, APIs, async, architecture |
| `context-manager` | Compact project context summaries for subagents |
| `create-game-assets` | Plan/source/validate consistent game art with QA + license records |
| `dialogue-systems` | Branching dialogue (Ink/Yarn/JSON graph) |
| `docs-researcher` | Docs-backed API / version-specific verification |
| `fps-shooter` | Hitscan vs projectiles, TTK, recoil, lag-compensated hits |
| `game-ai` | FSM/BT/utility/GOAP pick, perception, steering, A* |
| `game-audio-mixdown` | Procedural SFX recipes → WAV/OGG/FLAC via mixdown MCP |
| `gamedev-audio-design` | Imported audio-design guidance |
| `game-developer` | Game-specific implementation/debugging |
| `gamedev-game-feel` | Imported game-feel guidance |
| `gamedev-game-ui-ux` | Imported game-ui-ux guidance |
| `gamedev-performance-optimization` | Imported perf guidance (pooling, batching, LOD) |
| `gamedev-save-systems` | Imported save-systems guidance (atomic writes, slots, migration) |
| `gamedev-shader-programming` | Imported shader guidance |
| `game-docs` | One-page GDD + feature index kept true to code |
| `game-feel` | Trauma shake, hit-stop, tweens, squash/stretch, knockback |
| `game-jam` | Jam scoping, cut list, build check before submit |
| `game-ui-ux` | HUD/menu rules: anchors, scaling, safe areas, gamepad focus, event-driven HUDs |
| `input-systems` | Named actions, deadzones, buffered presses, rebinding |
| `itch-publish` | itch.io butler pushes |
| `lead-generation` | ICP lead lists via Exa Agent → CSV |
| `level-design` | Metrics-based layouts, key/ability gating, soft-lock check, pacing |
| `lpc-spritesheet` | LPC character sheets via MCP |
| `opencode-skill-creator` | Create/edit/eval/package OpenCode skills |
| `performance-optimization` | Frame-rate triage: CPU vs GPU bound, biggest fix first |
| `physics-tuning` | Timestep, interpolation, CCD, damping, solver, layer matrices |
| `pixelforge` | Pixel-art PNG sprites/palettes/frames via MCP |
| `platformer` | Jump feel (coyote, buffer, variable height), wall jumps, hazards, checkpoints |
| `procedural-gen` | Seeded RNG, dungeons, WFC, noise, loot tables |
| `prototype-fast` | Throwaway playable prototype to answer one question |
| `puzzle` | Match-3, Sokoban, exact-undo, solver-checked levels |
| `roguelike` | Runs, permadeath, meta-progression, seeded/daily runs |
| `rpg` | Stats, XP curves, damage formulas, items/equipment, quests |
| `save-systems` | Slots, autosave, atomic writes, versioned migration |
| `search` | Web search + page reads via Exa |
| `shader-programming` | GLSL/HLSL effect maths (dissolve, outline, fresnel, post) |
| `steam-publish` | SteamPipe uploads, depots, beta branches, SetLive |
| `superpowers-brainstorming` | Concrete brainstorming variant in skills/ (prefer generic `brainstorming` first) |
| `superpowers-executing-plans` | Concrete executing-plans variant |
| `superpowers-subagent-driven-development` | Concrete subagent-driven variant |
| `superpowers-using-superpowers` | Concrete superpowers-discipline variant |
| `superpowers-verification-before-completion` | Concrete verification variant |
| `superpowers-writing-plans` | Concrete writing-plans variant |
| `survival-crafting` | Gathering, recipes, carry weight, spoilage, needs, base building |
| `tiled-maps` | Tiled TMJ/TSJ/TMX/TSX/TX inspect/edit via tiled-mcp-pro |
| `tower-defense` | Lanes, waves, targeting, counters, gold economy |
| `vfxsmith` | Pixel VFX generation via hosted MCP (OAuth/credits; disabled until auth) |
| `visual-novel` | Routes/endings, save-anywhere, backlog, skip-read-only, typewriter |

## 114 pointer skills → 108 vault groups (~2604 skills)

Pointers are the routing entry; expand into `skill-libraries/<group>/` only when the pointer description is insufficient. Load at most 2–3 vault skills per task.

Groups: agent-behavior, agent-evaluation, agent-orchestration, agent-persona, agent-tooling, ai, ai-agents, ai-ml, ai-research, ai-testing, analysis, andruia, api-integration, app-builder, architecture, automation, backend, blockchain, browser-automation, business, business-strategy, career-jobs, cloud, code, code-quality, coding, collaboration, consulting, content, content-writing, context-optimization, core-dev, creative, data, data-ai, database, database-processing, databases, data-engineering, data-science, debugging, design, design-it, developer-tools, development, development-and-testing, devops, document-processing, document-verification, ecommerce, education, engineering, finance, framework, front-end, frontend, fullstack, game-development, general, granular-workflow-bundle, graphics-processing, growth, health, knowledge-management, legal, leiloeiro, lifestyle, marketing, mcp, media, media-processing, memory, meta, ml-ops, mobile, office-productivity, operations, orchestration, personal-development, planning, presentation-processing, product, productivity, product-management, project-management, prompt-engineering, quality, reasoning, reliability, research, science, security, seo, shopping, skill-authoring, spreadsheet-processing, super-code, test-automation, testing, tool-quality, tools, travel, uncategorized, video, voice-agents, web, web-development, workflow, workflow-bundle, writing.

Largest vaults (approx): development (225+), security (240+), development-and-testing, workflow, automation — check `ls skill-libraries/<group> | wc -l` when scoping.

## Plugin-runtime workflow skills (not under `skills/`, always loadable via `skill` tool when the plugin is installed)

`brainstorming`, `writing-plans`, `executing-plans`, `tdd`, `systematic-debugging`, `diagnosing-bugs`, `verification-before-completion`, `verify`, `simplify`, `codebase-design`, `domain-modeling`, `frontend-design`, `ai-slop`, `security-review`, `sharp-edges`, `design-patterns`, `receiving-code-review`, `requesting-code-review`, `dispatching-parallel-agents`, `subagent-driven-development`, `using-superpowers`, `context-manager` (also concrete in skills/), `docs`/`docx`/`pdf`/`pptx`/`xlsx` family (when installed).

Rule: prefer the generic name (`brainstorming`); if the loader says unknown, fall back to the `superpowers-*` concrete name in `skills/` and report the substitution. Never invent a name.

## Agents and commands

- Agents (`agents/`): `orchestrator`, `designer`, `code-reviewer` (+ `superpowers-*` variants). Orchestrator for multi-lane Tier 1; designer for UI/media/front door; fixer-equivalent implementer for build tasks; oracle-equivalent reviewer for security/architecture (map to model table, not a separate agent binary).
- Commands (`commands/`): `/godot` (game route), `/review` (diff review), `/fix` (repro→diagnose→fix), `/handoff` (session summary). Universal tasks reuse `/review`, `/fix`, `/handoff`; `/godot` is game-only.
