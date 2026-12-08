# QA and Release

Commands verified on this machine with Godot 4.6.3: headless import exits 0; headless boot exits 0 only when `run/main_scene` is set (otherwise it exits 1 with "no main scene defined").

## Headless checks

```bash
godot --headless --path . --import        # required after adding/moving assets or scripts
godot --headless --path . --quit          # boot the main scene once, print errors
godot --headless --path . --check-only -s res://scripts/some_script.gd  # parse check one script
```

Run the import step before tests every time. A stale import cache produces false failures.

## Tests (GUT)

Install GUT under `addons/gut/`, enable the plugin, and keep tests in `tests/unit` and `tests/integration`.

```bash
godot --headless -s addons/gut/gut_cmdln.gd -gdir=res://tests -gexit
godot --headless -s addons/gut/gut_cmdln.gd -gdir=res://tests/unit -gexit
```

Check your GUT version's flags with `godot --headless -s addons/gut/gut_cmdln.gd -gh`. Exit code must be 0 before a task is called done. Use `godot-generate-tests` to scaffold suites.

## Export

```bash
godot --headless --path . --export-release "Linux/X11" build/game.x86_64
godot --headless --path . --export-release "Windows Desktop" build/game.exe
godot --headless --path . --export-release "Web" build/web/index.html
```

- Export templates must be installed; if missing, stop and report.
- Presets live in `export_presets.cfg` (commit it; keep credentials in the environment).
- After export, run the artifact: native binary directly; web build via a local server plus `playwright`.

## Web smoke test

```bash
python3 -m http.server 8080 --directory build/web
```

Then open `http://localhost:8080` with `playwright`, check the console for errors, click through the main menu, and screenshot. For threaded web builds, serve with `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp`.

## Visual verification

- godot-mcp connected: use its screenshot and runtime inspection tools while the editor is open.
- Otherwise: run `godot --path .`, play the scene, and capture the window; or export web and screenshot with `playwright`.
- Attach the screenshot path to the gate report. No screenshot means the visual gate did not pass.

## Performance

- Use the editor Profiler (Debugger -> Profiler) for frame time and script hotspots.
- Add a temporary debug overlay: `Performance.get_monitor(Performance.TIME_FPS)`, `OBJECT_NODE_COUNT`, `RENDER_TOTAL_DRAW_CALLS_IN_FRAME`.
- Targets for a 2D vertical slice: stable 60 FPS at 1280x720 on integrated graphics; draw calls under ~100 per scene; no per-frame allocations.
- Load `godot-profile-performance` and `godot-optimize-rendering` for the optimization pass.

## Release checklist

- [ ] Version bumped in `project.godot` / `version.gd`, tag created.
- [ ] Changelog written.
- [ ] All tests green; import log clean.
- [ ] Exports built for every target and launched once.
- [ ] Icons, splash, and store metadata ready.
- [ ] Save migration tested against an old save.
- [ ] Asset registry complete (source, license, date).
- [ ] Branch pushed, tags pushed, backup remote or bundle exists.
- [ ] Artifacts archived outside the repo.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `Can't run project: no main scene defined` | `run/main_scene` missing | set it in Project Settings |
| `Class "X" hides a global script class` | duplicate `class_name` | rename one class |
| `Parse Error: Identifier not found` | missing class, typo, or stale cache | reimport; check `class_name` |
| Cyclic reference / preload error | resources preload each other | load lazily with `load()` or split |
| Asset missing only in export | `res://` path case or runtime file access | match case exactly; use `ResourceLoader`; never read `res://` files at runtime |
| `Invalid call. Nonexistent function` | API from another Godot version | check `godot --version` and docs |
| Export fails: no templates | export templates missing | install them in the editor |
| Web build blank page | SharedArrayBuffer / MIME / path | serve with COOP+COEP headers, correct directory |
| Physics jitter | movement in `_process` | move in `_physics_process` |
| Memory grows every frame | nodes/streams created and not freed | pool, `queue_free()`, disconnect signals |
| Signal fires multiple times | connected repeatedly | connect once in `_ready`, use `CONNECT_ONE_SHOT` if needed |
| `UID` mismatch after moving files | stale import metadata | let Godot reimport; do not hand-edit `.uid` |
| Import errors after engine change | stale `.godot/` cache | delete `.godot/` and reimport |
| godot-mcp handshake rejected | not a Godot project / editor not running / addon missing | open the project in the editor with the addon enabled |
