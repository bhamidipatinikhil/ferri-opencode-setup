# Game Dev Skill Map

Every Godot/game-dev skill available in this OpenCode install, grouped by discipline. Load the most specific skill first, at most 2-3 per task (process skill first, then domain). `routing-matrix.md` decides the lane; this file is the lookup.

Workflow skills supplied by plugins at runtime (brainstorming, writing-plans, executing-plans, tdd, systematic-debugging, verification-before-completion, simplify, codebase-design, domain-modeling, frontend-design, ai-slop, security-review, sharp-edges, design-patterns) are available even when they are not in this table.

## Front door and workflow

Start here for any game-dev task; the director picks the lane and the process skills run the loop.

| Skill | Use for |
|---|---|
| `game-studio-director` | Use when starting or continuing any Godot game-development task - new project, feature, bug, refactor, UI, audio, level, tilemap, shader, test, performance, export, or release - to route the request to the right Godot skills,... |
| `context-manager` | Use when a task needs a compact project context summary that other subagents can rely on before deeper work begins. |

## Project foundations and architecture

New project, scene tree, autoloads, resources, save/load and data design.

| Skill | Use for |
|---|---|
| `godot-core` | Start here for any Godot 4.7 task (GDScript or C#/.NET). Exact API lookup from the installed engine, headless run/import/smoke tests, safe scene editing, project inspection, 4.5-4.7 changes and Godot 3 traps, and routing to... |
| `godot-architecture` | Structure Godot 4.7 projects that scale - feature-based folders, scene composition and components, when to use autoloads, event bus, custom Resources as data, state machines, scene switching and loading screens, save/load... |
| `godot-project-foundations` | Expert blueprint for Godot 4 project organization (feature-based folders, naming conventions, version control). Enforces snake_case files, PascalCase nodes, %SceneUniqueNames, and .gitignore best practices. Use when starting... |
| `godot-nodes-scenes` | Godot 4.7 scene-tree structure: reusable .tscn scenes, instantiate(), autoloads and a checker for broken res:// paths and uids. Use when spawning bullets or enemies, or on "Node not found", "previously freed instance" or... |
| `godot-signals-groups` | Godot 4.7 signals and node groups: typed signals, connect() with Callables, one-shot and deferred connections, event-bus autoloads and call_group broadcasts. Use when nodes must talk without hard references, a handler fires... |
| `godot-resources` | Godot 4.7 data-driven design with custom Resources: class_name and @export fields, .tres files, shared references vs duplicate_deep(), uids and threaded loading. Use for items, stats or enemy configs as data, or when editing... |
| `godot-resource-data-patterns` | Expert blueprint for data-oriented design using Resource/RefCounted classes (item databases, character stats, reusable data structures). Covers typed arrays, serialization, nested resources, and resource caching. Use when... |
| `godot-save-load-systems` | Expert blueprint for save/load systems using JSON/binary serialization, PERSIST group pattern, versioning, and migration. Covers player progress, settings, game state persistence, and error recovery. Use when implementing save... |
| `godot-prompter-resource-pattern` | Imported GodotPrompter guidance for resource-pattern workflows in game development projects. Use when modeling configuration, items, or stats as custom Godot Resources. |
| `godot-prompter-save-load` | Imported GodotPrompter guidance for save-load workflows in game development projects. Use when choosing and implementing a Godot save format: ConfigFile, JSON, Resources, or binary. |
| `save-systems` | Engine-neutral save and load with Godot and Python code: what to serialize, slots and autosave, atomic writes and versioned migration. Use for save/load or a continue button, or saves that corrupt after a crash or break after... |
| `gamedev-save-systems` | Imported awesome-gamedev-agent-skills guidance for save-systems workflows in game development projects. Use when designing save files: what to serialize, crash-safe atomic writes, slots, and versioned migration of old saves. |
| `godot-knowledge` | 提供 Godot GDScript 编程语言和 TSCN 场景文件格式的完整知识库，适用于游戏开发、UI 设计和场景构建。 |
| `godot-tscn-format` | Godot TSCN文件格式详解。当用户需要TSCN文件格式相关信息时使用。 |
| `godot-scene` | Godot UI与场景开发指南。当用户需要UI和场景开发相关信息时使用。 |
| `godot-singleton-pattern` | Godot单例模式指南。当用户需要单例模式实现相关信息时使用。 |
| `godot-global-variables` | Godot全局变量使用指南。当用户需要全局变量和Autoload相关信息时使用。 |
| `godot-serialization-pattern` | Godot序列化模式指南。当用户需要数据序列化和反序列化相关信息时使用。 |
| `godot-packedscene` | Godot PackedScene使用指南。当用户需要场景加载和池化相关信息时使用。 |

## GDScript, C# and migration

Language correctness, typed code, C# interop, and moving old code to Godot 4.

| Skill | Use for |
|---|---|
| `godot-gdscript` | Write correct, statically typed GDScript for Godot 4.7 - script layout, typing (typed arrays and dictionaries), signals and await, setters, @export annotations, @abstract and variadic functions, lambdas, match, static members,... |
| `godot-gdscript-patterns` | Master Godot 4 GDScript patterns including signals, scenes, state machines, and optimization. Use when building Godot games, implementing game systems, or learning GDScript best practices. |
| `godot-gdscript-grammar` | Godot GDScript语法详解。当用户需要GDScript语法相关信息时使用。 |
| `godot-csharp` | Godot 4.7 C#/.NET done right - csproj/SDK setup, partial classes and source generators, [Export]/[Signal]/[GlobalClass]/[Tool], C# signals and events that must be disconnected (ObjectDisposedException), StringName caching,... |
| `csharp-developer` | Use when a task needs C# or .NET application work involving services, APIs, async flows, or application architecture. |
| `godot-setup-csharp` | Use when adding C# support to Godot 4.x projects or creating mixed GDScript/C# architectures. Sets up project structure, configures .csproj files, enables GDScript to C# communication, implements signal connections in C#,... |
| `godot-4-migration` | Specialized guide for migrating Godot 3.x projects to Godot 4 (GDScript 2.0), covering syntax changes, Tweens, and exports. |
| `godot-migration` | Upgrade or port a project to Godot 4.7 - Godot 3 to 4 (converter, GDScript 2.0, C# partial classes, shaders, TileMap, physics), 4.0-4.6 to 4.7 breaking changes, C# csproj and SDK bumps, and Unity or Unreal concept mapping to... |

## 2D, movement and physics

2D scenes, controllers, collision bodies and procedural content.

| Skill | Use for |
|---|---|
| `godot-2d` | 2D games in Godot 4.7 - pixel-art and HD setup, TileMapLayer (cells, terrains, custom data, runtime tiles, physics chunking), Parallax2D, Camera2D (limits, smoothing, shake), y-sort and z-index, 2D lights and normal maps,... |
| `godot-2d-movement` | Godot 4.7 CharacterBody2D movement in GDScript: platformer run and jump, top-down 8-direction motion, slopes and one-way platforms, with a headless landing test. Use when a 2D controller will not move, falls through the floor... |
| `godot-physics` | Physics in Godot 4.7 (2D and 3D, Jolt default) - choosing body types, CharacterBody movement and floors/slopes/platforms, RigidBody forces and freezing, Area triggers, collision layers/masks, raycasts and shape queries,... |
| `physics-tuning` | Engine-neutral physics tuning with Godot checks: fixed timestep and interpolation, CCD against tunnelling, damping, solver iterations and collision layer matrices. Use when bodies jitter, fast objects pass through walls or... |
| `godot-procedural` | Procedural generation in Godot 4.7 - seeded RandomNumberGenerator, FastNoiseLite terrain and biomes, TileMapLayer generation (cellular automata caves, BSP and random-walk dungeons, terrains), wave function collapse,... |
| `procedural-gen` | Engine-neutral procedural generation in Python with Godot and Unity mappings: seeded RNG, dungeon layouts, wave function collapse, noise terrain and loot tables. Use for a dungeon generator, WFC or Perlin terrain, or seeds... |

## 3D and XR

3D scenes, gameplay, rendering, VR/AR and 3D asset pipelines.

| Skill | Use for |
|---|---|
| `godot-3d-essentials` | Godot 4.7 3D scene setup: Camera3D, lights, WorldEnvironment (sky, ambient, tonemap, fog), StandardMaterial3D, GridMap and local vs global transforms, with a headless scene check. Use when a 3D scene renders black or washed... |
| `godot-3d-gameplay` | Building 3D games in Godot 4.7 - third-person and orbit cameras (SpringArm3D), camera-relative movement, lock-on, top-down/RTS/isometric cameras, GridMap + MeshLibrary levels, CSG blockout and baking, modular kit import hints,... |
| `godot-3d-rendering` | 3D look in Godot 4.7 - renderer choice (Forward+/Mobile/Compatibility matrix), Environment (AgX, glow, fog, SSAO/SSR/SDFGI), lights incl. AreaLight3D, GI (SDFGI, VoxelGI, LightmapGI), HDR output, materials, glTF/Blender import... |
| `godot-xr` | VR/AR/MR with Godot 4.7 and OpenXR - project setup (Mobile renderer, OpenXR enable, action map), XROrigin3D/XRCamera3D/XRController3D rig, input via actions, hand tracking, passthrough with environment blend modes, refresh... |
| `almighty-3d` | 3D game asset pipeline MCP: GLB/FBX/USDZ/VRM/Mixamo handling, verified Godot 4 / Unity / Unreal import code, local browser 3D converters, public 3D gallery search, text/image-to-3D. Hosted MCP (no auth). Use for 3D assets in... |

## Gameplay systems, AI and narrative

Enemies, pathfinding, behavior trees, dialogue, quests and story state.

| Skill | Use for |
|---|---|
| `game-ai` | Designs engine-neutral enemy and NPC AI: picks FSM, behavior tree, utility or GOAP, and builds perception, steering and A* pathfinding. Use for patrol and chase, "find a path to the player", agents stuck on corners or AI that... |
| `godot-navigation-ai` | Pathfinding and game AI in Godot 4.7 (2D and 3D) - NavigationRegion/NavigationAgent, navmesh baking at runtime, avoidance, links and obstacles, NavigationServer queries, AStarGrid2D/AStar3D for grids and graphs, enemy state... |
| `ai-behavior-trees-utility-ai` | Engine-neutral behavior tree and utility AI code for NPCs in any language: Blackboard, reactive composites, decorators and response-curve scoring. Use when an enemy keeps chasing after losing sight, restarts its action every... |
| `godot-game-loop-collection` | Use when implementing collection quests, scavenger hunts, or "find all X" objectives. |
| `godot-narrative` | Dialogue, quests and story state in Godot 4.7 - choosing Dialogue Manager, Dialogic, Yarn Spinner or Ink versus custom Resource dialogue, typewriter RichTextLabel boxes, choices with gamepad focus, portraits and voice blips,... |
| `dialogue-systems` | Builds engine-neutral branching dialogue with Ink, Yarn Spinner or a small JSON graph runner: lines, choices, conditions, variables and localization IDs. Use for NPC conversations, dialogue trees, barks, .ink or .yarn files,... |

## Genre playbooks

Design-level guidance for a specific kind of game.

| Skill | Use for |
|---|---|
| `platformer` | Designs 2D platformers in any engine: jump feel (coyote time, jump buffering, variable height, fall gravity, corner correction), wall jumps, hazards, checkpoints and one-way platforms. Use for a Mario- or Celeste-like, or a... |
| `rpg` | Designs RPG progression and combat numbers in any engine: stats with a modifier stack, XP curves, damage formulas, items and equipment (slots, rarity, affixes) and quests. Use for a JRPG or Diablo-style looter, or stats wrong... |
| `card-game` | Designs card games and deckbuilders in any engine: cards as data with one effect interpreter, deck zones, a trigger stack and seeded shuffles. Use for a Slay the Spire- or Balatro-like or a TCG, or cards that duplicate or... |
| `fps-shooter` | Designs first-person shooter combat in any engine: hitscan vs projectiles, time-to-kill, damage falloff, recoil patterns, ADS sensitivity and lag-compensated hits. Use for a Doom- or Counter-Strike-like, or guns that feel weak... |
| `roguelike` | Designs run-based roguelikes and roguelites in any engine: run structure, permadeath, meta-progression, seeded and daily runs, turn order and symmetric field of view. Use for NetHack- or Hades-style games, or runs that feel... |
| `puzzle` | Designs grid and logic puzzle games in any engine: match-3 cascades, Sokoban pushing, unique-solution grids (nonogram, Sudoku), exact undo and solver-checked levels. Use for a Candy Crush-like, Sokoban or Picross, or broken... |
| `tower-defense` | Designs tower defense games in any engine: lane and maze pathing, wave pacing, targeting priorities, armoured and flying counters, and the gold economy, with a wave-curve checker. Use for a Bloons- or Kingdom Rush-like, or... |
| `survival-crafting` | Designs survival-crafting loops in any engine: gathering, recipes and tech trees, carry weight, spoilage, hunger and temperature, and base building. Use for a Minecraft-, Valheim- or Don't Starve-like, or crafting that eats... |
| `visual-novel` | Builds visual novels and choice-driven stories in Ren'Py or any engine: routes and endings, save-anywhere, backlog, skip-read-only and typewriter text. Use for a VN or dating sim, or loads at the wrong line, skip running... |
| `game-jam` | Plans and ships a game jam entry against a fixed deadline: reads the jam rules, scopes to the clock, keeps a cut list and checks the build before submitting. Use for Ludum Dare, GMTK, Global Game Jam or any itch.io jam, a... |
| `prototype-fast` | Builds a throwaway playable prototype in about an hour to answer one question, usually "is this mechanic fun?": a one-question brief, a greybox, a debug HUD, a playtest and a keep, kill or retune call. Use for "prototype... |

## UI, UX and accessibility

HUDs, menus, theming, gamepad focus, localization and a11y.

| Skill | Use for |
|---|---|
| `godot-ui` | Build Godot 4.7 user interfaces that work on PC, mobile and console - anchors and containers, responsive stretch settings, safe areas, Themes and type variations, gamepad/keyboard focus navigation, offset_transform animation... |
| `godot-ui-containers` | Expert blueprint for responsive UI layouts using Container nodes (HBoxContainer, VBoxContainer, GridContainer, MarginContainer, ScrollContainer). Covers size flags, anchors, split containers, and dynamic layouts. Use when... |
| `godot-ui-control` | Godot 4.7 Control-node API for menus and HUDs: anchors, Containers, Theme and StyleBox, focus neighbours and stretch settings, with a headless layout check. Use when Godot UI overlaps or drifts on resize, buttons ignore the... |
| `godot-ui-rich-text` | Expert blueprint for RichTextLabel with BBCode formatting (bold, italic, colors, images, clickable links) and custom effects. Covers meta tags, RichTextEffect shaders, and dynamic content. Use when implementing dialogue... |
| `godot-ui-theming` | Expert blueprint for UI themes using Theme resources, StyleBoxes, custom fonts, and theme overrides for consistent visual styling. Covers StyleBoxFlat/Texture, theme inheritance, dynamic theme switching, and font variations.... |
| `godot-prompter-godot-ui` | Imported GodotPrompter guidance for godot-ui workflows in game development projects. Use when building Godot Control-based UI: containers, anchors, themes, and focus. |
| `game-ui-ux` | Engine-neutral design rules for game HUDs and menus: anchors and containers, scaling, safe areas, gamepad focus, HUDs driven by events instead of polling, and accessibility minimums. Use for menus, health bars or inventory... |
| `gamedev-game-ui-ux` | Imported awesome-gamedev-agent-skills guidance for game-ui-ux workflows in game development projects. Use when building responsive HUDs and menus that scale across screens and support gamepad focus navigation. |
| `godot-accessibility-localization` | Accessibility and localization for Godot 4 games: screen-reader support, high-contrast themes, subtitles/RTL, localization QA with Loc Audit, StraySpark dialog system i18n, Magnum Game UI (13 languages), Dreamcatcher... |
| `godot-prompter-localization` | Imported GodotPrompter guidance for localization workflows in game development projects. Use when localizing a Godot game with tr(), CSV or PO translation files, and locale switching. |

## Animation, feel, camera and input

AnimationTree, tweens, juice, cameras, input maps and position sync.

| Skill | Use for |
|---|---|
| `godot-animation` | Animation in Godot 4.7 - AnimationPlayer and libraries, AnimationTree (state machines, blend spaces with sync_mode, one-shots, conditions), root motion, method/audio tracks, Tween recipes incl. tween_await (4.7), skeletons,... |
| `godot-animation-player` | Expert patterns for AnimationPlayer including track types (Value, Method, Audio, Bezier), root motion extraction, animation callbacks, procedural animation generation, call mode optimization, and RESET tracks. Use for... |
| `godot-animation-tree-mastery` | Expert patterns for AnimationTree including StateMachine transitions, BlendSpace2D for directional movement, BlendTree for layered animations, root motion, transition conditions, advance expressions, and state machine... |
| `godot-prompter-tween-animation` | Imported GodotPrompter guidance for tween-animation workflows in game development projects. Use when animating properties procedurally with Tweens instead of AnimationPlayer. |
| `godot-setup-animationtree` | Use when setting up AnimationTree nodes for state machine-driven animation, creating AnimationNodeStateMachine graphs, configuring BlendSpace2D/3D for locomotion blending, implementing state transition conditions, or creating... |
| `game-feel` | Adds engine-neutral juice to a working mechanic: trauma-based screen shake, hit-stop, eased tweens, squash and stretch, and knockback. Use when the game feels flat, weightless or not punchy, or hits and jumps should feel... |
| `gamedev-game-feel` | Imported awesome-gamedev-agent-skills guidance for game-feel workflows in game development projects. Use when adding juice and feedback: screen shake, hit-stop, easing, particles, and input responsiveness. |
| `godot-game-feel` | Game feel and juice in Godot 4.7 - trauma-based screen shake (2D and 3D), hit-stop and slow motion via Engine.time_scale, hit flash shaders, squash and stretch and easing via Tweens, knockback, FOV kicks, damage numbers,... |
| `camera-systems` | Builds and tunes game cameras, engine-neutral with Godot and Cinemachine 3 mappings: 2D follow with deadzone and look-ahead, third-person orbit, first-person look and split-screen. Use when the camera lags, jitters while... |
| `input-systems` | Engine-neutral input architecture with Godot InputMap code: named actions, stick deadzones, buffered presses and rebinding with conflict checks. Use for controller support or a rebind menu, or a drifting stick, WASD on AZERTY,... |
| `godot-input` | Input in Godot 4.7 for keyboard/mouse, gamepads and touch - InputMap actions, _input vs _unhandled_input, analog movement with deadzones, runtime rebinding with save/load, button prompts per device, gamepad vibration,... |
| `godot-fix-positions` | Use when Godot project has position conflicts between editor (.tscn) and code (.gd), camera-following backgrounds, or runtime positions don't match editor preview. Orchestrates all 3 position sync mini-skills:... |
| `godot-sync-parallax` | Use when Godot ParallaxBackground/ParallaxLayer nodes show incorrect positions in editor due to parallax multipliers. Calculates correct editor positions based on camera start position and parallax motion scale. Makes parallax... |
| `godot-sync-camera-positions` | Use when Godot background layers or elements follow the camera at runtime but show incorrect position in editor. Detects camera-following patterns and syncs editor position to match typical runtime state. Makes editor preview... |
| `godot-sync-static-positions` | Use when Godot nodes have position set in both .tscn (editor) and _ready() (code), creating confusion about actual runtime position. Detects static position assignments that conflict with editor values. Syncs to single source... |

## Audio

Bus layout, mixing technique, procedural SFX and Godot audio APIs.

| Skill | Use for |
|---|---|
| `audio-design` | Engine-neutral game audio technique: bus layout, volume sliders in decibels, loudness, ducking music under dialogue, adaptive music and SFX variation, with Godot, Unity and FMOD/Wwise mappings. Use when mixing a game, making... |
| `gamedev-audio-design` | Imported awesome-gamedev-agent-skills guidance for audio-design workflows in game development projects. Use when designing audio buses and mixing, ducking music under dialogue, adaptive music, or SFX variation. |
| `game-audio-mixdown` | Design, edit, analyze, and batch-export game sound effects as deterministic synthesis recipes (JSON) rendered to WAV/OGG/FLAC, with spectrograms, linting, variants, and an audition page. Uses mixdown (ehm-93/audio-mcp). Use... |
| `godot-audio` | Audio in Godot 4.7 - bus layout and effects, volume in linear vs dB, SFX players with polyphony and randomization, 3D positional audio (attenuation, doppler, Area reverb buses), adaptive music with... |
| `godot-audio-systems` | Expert patterns for Godot audio including AudioStreamPlayer variants (2D positional, 3D spatial), AudioBus mixing architecture, dynamic effects (reverb, EQ,compression), audio pooling for performance, music transitions... |
| `godot-setup-audio-buses` | Use when configuring audio bus hierarchies in Godot, setting up AudioStreamPlayer pooling for performance, implementing 3D spatial audio, adding audio effect chains like reverb and EQ, or creating music crossfade systems.... |

## Shaders, VFX and art generation

Shader code, effect maths, pixel art and VFX sprite generation.

| Skill | Use for |
|---|---|
| `godot-shaders` | Godot 4.7 Shading Language syntax and pipeline: canvas_item, spatial and particle shaders, built-ins, ShaderMaterial wiring, a headless compile check and 3.x porting. Use for a .gdshader, a SHADER ERROR, shader parameters set... |
| `godot-shaders-basics` | Expert blueprint for shader programming (visual effects, post-processing, material customization) using Godot's GLSL-like shader language. Covers canvas_item (2D), spatial (3D), uniforms, built-in variables, and performance.... |
| `godot-shaders-vfx` | Shaders and VFX in Godot 4.7 - shading language (spatial, canvas_item, particles, sky, fog), instance/global uniforms, screen/depth textures, stencil_mode, includes, ready effects (dissolve, outline, water, toon), GPU... |
| `godot-shader-authoring` | Use when writing or debugging Godot shaders - canvas_item 2D effects, spatial 3D materials, particle shaders, post-processing, dissolve, outline, hit flash, water, palette swaps, or shader performance - and when routing shader... |
| `shader-programming` | Engine-neutral shader technique in GLSL with HLSL equivalents: how dissolve, outline, fresnel rim and post effects work, and porting GLSL to HLSL. Use when the math of an effect is the question, or for specks or mobile... |
| `gamedev-shader-programming` | Imported awesome-gamedev-agent-skills guidance for shader-programming workflows in game development projects. Use when writing vertex or fragment shaders, working with UVs and coordinate spaces, or building common visual effects. |
| `godot-prompter-shader-basics` | Imported GodotPrompter guidance for shader-basics workflows in game development projects. Use when writing Godot shaders (.gdshader), ShaderMaterials, and uniforms. |
| `godot-convert-shaders` | Converts Godot 3.x shader code to Godot 4.x shader syntax. Updates SCREEN_TEXTURE to screen_texture uniform, DEPTH_TEXTURE to depth_texture uniform, texture() function changes, built-in varyings updates, and light function... |
| `vfxsmith` | Search and generate pixel-art game VFX (245 MIT-licensed effects), export transparent PNG sprite sheets / JSON / GIF / Godot 4 / Unity 2D packs. Hosted MCP at vfxsmith.com (OAuth, credit-based). Use for VFX, particles, and... |
| `pixelforge` | Create and edit pixel art sprites, palettes, and animations as pure PNG (no native deps). Uses pixelforge-mcp. Use for pixel-art games, icons, UI sprites, and any project where Aseprite is not installed. |
| `create-game-assets` | Plans, generates or sources, and validates consistent game art: style guides, sprites, pixel art, tilesets, icons and textures, with QA and licence records. Use when making or AI-generating game art, fixing fake transparency,... |

## Characters and sprite pipelines

Layered character spritesheets with animation metadata.

| Skill | Use for |
|---|---|
| `lpc-spritesheet` | Generate LPC (Liberated Pixel Cup) character spritesheets for 2D games: compose layered body parts, animations (walk/idle/attack/cast), and export sprite sheets + metadata. Uses the lpc-spritesheet-mcp server. Use for 2D... |

## Tilemaps and level design

TileMapLayer/TileSet work, Tiled editing and level layout.

| Skill | Use for |
|---|---|
| `godot-tilemap` | Godot 4.7 tile maps with TileMapLayer and TileSet: atlas sources, data layers, terrain autotiling and set_cell or local_to_map at runtime. Use for 2D tile levels in Godot, tiles with no collision, a click on the wrong cell or... |
| `godot-tilemap-authoring` | Use when building or editing Godot tilemaps and tilesets - TileMapLayer setup, atlas sources, terrain autotiling, tile collision, navigation baking, y-sort, custom data, runtime painting, large worlds, or migrating legacy... |
| `tiled-maps` | Inspect and edit Tiled map assets (TMJ/TSJ/TMX/TSX/TX) for Godot 4 tilemaps: create maps, tilesets, layers, paint tiles, render previews. Uses tiled-mcp-pro. Use for 2D level design, tilemaps, and Godot TileMap/TileSet workflows. |
| `level-design` | Engine-neutral level design with Godot checks: player metrics from the real controller, key and ability gating with a soft-lock check, and pacing. Use when laying out a level or metroidvania gates, or players get lost or a key... |
| `godot-migrate-tilemap` | Migrates legacy TileMap (Godot 4.0-4.2) to new TileMapLayer system (Godot 4.3+). Handles TileMap node conversion, API migration (set_cell to set_cells_terrain_connect), TileSet resource updates, physics layer mapping,... |

## Asset organization and cleanup

Folder structure, asset/script organization and extracting embedded data.

| Skill | Use for |
|---|---|
| `godot-organize-assets` | Use when Godot project has disorganized assets (sprites, audio, fonts, materials). Detects scattered asset files and organizes them into clear categories with consistent naming. Creates sprite atlases where beneficial,... |
| `godot-organize-files` | Use when Godot project has scattered files with no clear organization. Detects assets, scripts, scenes, and resources in root or inconsistent locations. Automatically creates organized directory structure following Godot best... |
| `godot-organize-project` | Use when you need to reorganize project folder structure, consolidate similar files, organize resources by type, and create a clean project architecture from current folder chaos. Orchestrates all 3 organization mini-skills:... |
| `godot-organize-scripts` | Use when Godot project has scripts scattered without clear organization. Detects scripts and organizes them by category (characters, enemies, components, managers, utilities). Creates clear structure showing architectural... |
| `godot-extract-resources` | Use when Godot code has hardcoded game data in const arrays, dictionaries, or embedded values. Detects inline data like enemy stats, item definitions, level configurations. Automatically extracts to .tres resource files,... |
| `godot-clear-children` | Godot正确清除子节点的方法。当用户需要了解如何正确清除子节点时使用。 |

## Refactoring and modernization

Split scripts, decouple, extract scenes/resources and upgrade syntax.

| Skill | Use for |
|---|---|
| `godot-refactor` | Use when Godot project has code-created objects, tight coupling via direct references, monolithic scripts over 150 lines, or needs scene-first architecture with signals and composition. Orchestrates all 5 code quality... |
| `godot-extract-to-scenes` | Use when building Godot features and your code creates nodes with .new() instead of using scenes. Detects Timer.new(), Area2D.new(), Sprite2D.new() and other code-created objects. Automatically generates .tscn scene files,... |
| `godot-split-scripts` | Use when Godot scripts exceed 150 lines or have multiple responsibilities. Detects scripts doing too many things (player movement + combat + inventory + UI). Automatically splits into focused scripts following Single... |
| `godot-add-signals` | Use when Godot code has tight coupling via get_node(), get_parent(), or direct references creating brittle dependencies. Detects coupling patterns and transforms to signal-based communication. Components become independent,... |
| `godot-clean-conflicts` | Use when Godot code has operations that conflict with each other, creating undefined behavior. Detects same property set in multiple places (_ready, _process, code + editor), same signal connected multiple times, conflicting... |
| `godot-modernize-gdscript` | Modernizes GDScript 1.0 (Godot 3.x) code to GDScript 2.0 (Godot 4.x) syntax. Converts yield to await, onready to @onready, export to @export, setget to property syntax, and adds optional static typing. Essential for Godot 3.x... |
| `godot-modernize-input` | Use when handling input in Godot 4.x projects and need to modernize patterns. Generates Input Map configurations from hardcoded key checks, sets up joypad rumble (Godot 4.x feature), implements gyroscope/accelerometer input on... |
| `godot-modernize-ui` | Modernize Godot 3.x UI to 4.x best practices with theme extraction, responsive layouts, hiDPI support, and RichTextLabel BBCode patterns |

## Multiplayer and networking

ENet/WebSocket/WebRTC, RPCs, replication and server authority.

| Skill | Use for |
|---|---|
| `godot-multiplayer` | Godot 4.7 high-level multiplayer: ENet host and join, @rpc with rpc_id(), MultiplayerSpawner and MultiplayerSynchronizer, with a two-instance headless test. Use for online or LAN co-op in Godot, or a rejected RPC, spawned... |
| `godot-networking` | Networking in Godot 4.7 - high-level multiplayer (ENet, WebSocket, WebRTC), server-authoritative design, @rpc / [Rpc] modes, MultiplayerSpawner and MultiplayerSynchronizer replication, authority, authentication, dedicated... |

## Testing, debugging and performance

Tests, headless runs, profiling and optimization.

| Skill | Use for |
|---|---|
| `godot-testing-debug` | Test and debug Godot 4.7 projects - GdUnit4 (GDScript) and gdUnit4Net (C#) with verified versions, unit/scene-runner tests, mocks, signal asserts, input simulation, headless runs as JSON, debugger, breakpoints, custom Logger,... |
| `godot-gdscript-headless-testing` | Runs Godot 4.7 GDScript tests with godot --headless and a SceneTree runner that exits non-zero on failure, so CI can gate merges. Owns Godot tests in CI. Use for GitHub Actions jobs or a headless run that hangs or exits 0... |
| `godot-generate-tests` | Use when developing Godot games and need comprehensive test coverage for GDScript classes, signals, scene initialization, and integration flows. Generates GUT framework unit tests, integration tests, mock/stub helpers, and... |
| `godot-performance` | Find and fix performance problems in Godot 4.7 - profilers and monitors, frame budgets, MultiMesh and server APIs for thousands of objects, WorkerThreadPool and thread groups, GDScript/C# hot paths, draw calls, lights, LOD,... |
| `godot-performance-optimization` | Expert blueprint for performance profiling and optimization (frame drops, memory leaks, draw calls) using Godot Profiler, object pooling, visibility culling, and bottleneck identification. Use when diagnosing lag, optimizing... |
| `gamedev-performance-optimization` | Imported awesome-gamedev-agent-skills guidance for performance-optimization workflows in game development projects. Use when profiling to find a bottleneck and applying fixes such as pooling, batching, LOD, and culling. |
| `performance-optimization` | Finds and fixes game frame-rate problems by measurement in Godot, Unity, Unreal or Roblox: CPU- vs GPU-bound, then the biggest fix (draw calls, pooling, GC spikes). Use for low FPS, stutter, a first-use hitch, or requests to... |
| `godot-profile-performance` | Detects performance bottlenecks in Godot projects including expensive _process functions, get_node() calls in loops, instantiations in _process, and provides optimization suggestions with Godot profiler integration |
| `godot-optimize-rendering` | Optimizes Godot 4.x rendering pipeline including renderer selection, 2D batching, occlusion culling, LOD configuration, draw call reduction, and material/shader optimization. Detects rendering bottlenecks and applies targeted... |
| `godot-console` | 提供Godot引擎控制台命令行工具的调用能力，支持运行Godot命令、执行脚本、导出项目等操作，适用于游戏开发和自动化任务。 |

## Export, publishing and release

Templates, presets, CI exports, store uploads and platform builds.

| Skill | Use for |
|---|---|
| `godot-export` | Exports Godot 4.7 projects: templates, export_presets.cfg for desktop, Web and Android, command-line exports and web COOP/COEP headers. Use on "No export template found", a blank web build, a SharedArrayBuffer error or files... |
| `godot-export-builds` | Expert patterns for multi-platform exports including export templates (Windows/Linux/macOS/Android/iOS/Web), command-line exports (headless mode), platform-specific settings (codesign, notarization, Android SDK), feature flags... |
| `godot-export-ci` | Ship Godot 4.7 games - export presets and feature tags, .NET vs standard templates, headless CLI export with artifact checks, PCK/patches, Windows/macOS/Linux/Android/iOS/Web/server specifics, signing via env vars, shader... |
| `godot-setup-export` | Use when setting up multi-platform exports for Godot projects, configuring export presets, icons, feature tags, build scripts, or CI/CD pipelines |
| `godot-prompter-export-pipeline` | Imported GodotPrompter guidance for export-pipeline workflows in game development projects. Use when configuring Godot export presets, platform templates, and automated or CI exports. |
| `steam-publish` | Publishes or updates a game on Steam with Steamworks and SteamPipe: depots, app_build .vdf scripts, steamcmd uploads, beta branches, SetLive, store review and Coming Soon. Use for steamcmd, ContentBuilder, "Failed to get... |
| `itch-publish` | Publishes and updates games on itch.io with the butler CLI: butler push to user/game:channel, channel platform tags, HTML5 builds, --userversion and CI uploads. Use for "upload to itch", an HTML5 game that downloads instead of... |
| `godot-mobile-web` | Mobile (Android, iOS) and Web games in Godot 4.7 - renderer choice, safe areas and notches, orientation, touch and virtual keyboard, app lifecycle and back button, battery limits, haptics, permissions, Android/iOS plugins,... |

## Editor tooling, addons and modding

Editor plugins, addon vetting, MCP bridge and mod/DLC support.

| Skill | Use for |
|---|---|
| `godot-editor-tooling` | Extend the Godot 4.7 editor - safe @tool/[Tool] scripts, configuration warnings, dynamic inspector properties, EditorScript, EditorPlugin with EditorDock (add_control_to_dock is deprecated), inspector plugins, gizmos,... |
| `godot-addons` | Finding, vetting, installing and maintaining Godot 4.7 addons - the in-editor Asset Store, editor plugins vs GDExtensions vs C# addons, compatibility and platform-binary checks, enabling plugins, versioning addons in git,... |
| `godot-create-plugin` | Use when creating Godot Editor plugins with custom docks, panels, and tools. Generates plugin.cfg configuration, EditorPlugin script templates, custom editor UI components, and integrates with ProjectSettings. Creates complete... |
| `godot-mcp-bridge` | High-capability Godot 4 MCP bridge (237 tools): scene edits through the live editor tree with undo, scene diffing, GDScript LSP, runtime play-test loop, headless export. Requires installing the Godot addon in your project... |
| `godot-modding-dlc` | Mod support, DLC and patches in Godot 4.7 - resource packs (PCK/ZIP) with load_resource_pack, load timing and file overrides, mod folders, manifests and load order, registries and a mod API, runtime loading of images, audio,... |

## Game design and documentation

GDDs, design decisions and implementation patterns.

| Skill | Use for |
|---|---|
| `game-developer` | Use when a task needs game-specific implementation or debugging involving gameplay systems, rendering loops, asset flow, or player-state behavior. |
| `game-docs` | Writes and maintains a game's design docs: a one-page GDD with a feature index and short feature notes, kept true to the code by a link and status checker. Use for "draft a GDD", "spec out this mechanic", or updating docs... |

## Review and research helpers

Cross-checks and docs lookup around the game lanes.

| Skill | Use for |
|---|---|
| `code-reviewer` | Use when a task needs a broader code-health review covering maintainability, design clarity, and risky implementation choices in addition to correctness. |
| `docs-researcher` | Use when a task needs documentation-backed verification of APIs, version-specific behavior, or framework options. |

## Other game-dev skills

Remaining game-related skills not slotted above.

| Skill | Use for |
|---|---|
| `game-development-category-pointer` | Pointer to a library of 20 specialized Game Development skills. Use when working on game-development-related tasks. |
| `godot` | Generate production-ready GDScript 2.0 for Godot 4.3+ with strict static typing. Auto-triggers on Godot, GDScript, or game development tasks. Enforces official style guide, modern architecture patterns, and version-safe... |
| `godot-setup-multiplayer` | Use when building multiplayer games in Godot 4.x that require networked gameplay, player synchronization, or RPC communication. Sets up the new High-Level Multiplayer API with MultiplayerSpawner, MultiplayerSynchronizer, and... |
| `godot-setup-navigation` | Use when setting up NavigationServer API, creating NavigationRegion2D/3D scenes, generating NavigationPolygon from TileMap, configuring NavigationAgent2D/3D, implementing obstacle avoidance with RVO, or creating pathfinding... |
| `godot-unix-timestamp-fix` | Godot Unix时间戳错误修复。当用户遇到Unix时间戳相关问题时使用。 |
