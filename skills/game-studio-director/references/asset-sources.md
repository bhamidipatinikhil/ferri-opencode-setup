# Asset Sources

Free/CC0 art and audio sources available on this machine. Use when a task needs
placeholder or production assets (sprites, tiles, UI, icons, audio) and the
project has no commissioned art yet.

## Kenney (CC0) - canonical props, UI, icons, audio

- **Root:** `${KENNEY_ASSETS_DIR:-/home/nikhil/Downloads/season 1/Downloads 3/Kenney Game Assets All-in-1 3.8.0}`
  Override `KENNEY_ASSETS_DIR` on other machines.
- **Layout:** `2D assets/` (~160 packs), `UI assets/` (10 packs), `Audio/`
  (16 packs), `Icons/` (8 packs), `3D assets/` (56 packs). Every pack ships a
  `License.txt`; `Overview.html` at the root indexes the whole collection.
- **Pick by need:**
  - 2D environments / prototype tiles: `2D assets/Tiny Town`, `Tiny Farm`,
    `RPG Urban`, `Roguelike City`.
  - UI: `UI assets/UI Pack`, `UI Pack - Adventure`, `Fantasy UI Borders`.
  - Icons: `Icons/Board Game Icons`, `Icons/Game Icons`.
  - Audio (SFX + music jingles): the `Audio/` packs.
- **Usage:** copy only the files you need into
  `godot/assets/kenney/<pack>/`, keep the pack's `License.txt` next to them,
  record source + version in the project registry, and list it in the gate's
  provenance proof. Never import a whole asset tree into the project.

## itch.io generator apps - local random asset tools

- **Root:** `${ITCH_APPS_DIR:-/home/nikhil/.config/itch/apps}`
  Override `ITCH_APPS_DIR` on other machines. ~22 generator apps installed
  locally; most are browser apps (`index.html`), a couple are native.
- **How to run:** serve the app folder over local HTTP
  (`python3 -m http.server` inside the app directory), then drive it with
  `playwright` or `browsermcp` - randomize/generate until the result fits,
  then use the app's export button or screenshot the canvas and save the PNG.
- **Which generator for which need:**
  - Tiles / tilesets: `procedural-tileset-generator`, `random-tileset-generator`,
    `tileset-explorer`, `tile-generator`, `tilegraphx`,
    `free-tiled-map-generator` (full maps; pair with a TileMapLayer import).
  - One-off sprites / props / characters: `pixel-sprite-generator`,
    `random-sprite-generator`, `random-sprite-generator 2`, `random-spr`,
    `sprite-randomizer`, `pixeldudesmaker`, `pixel-sprite-mixer`.
  - Card-style UI: `tcg-cards-generator`.
  - Only when the art direction calls for them: `pixel-planet-generator`,
    `pixel-planet-generator 3`, `space-background-generator`, `starscapes`,
    `spaceship-generator`, `pixelart-landscape-generator`,
    `procedural-orb-generator`.
- **Usage (same provenance discipline as Kenney):** copy only the exported
  PNG(s) into `godot/assets/itch/<generator>/`, and record generator name +
  itch.io author/page + date in the project registry. Per-author itch.io
  licenses must be checked before committing generated output.

## Provenance

Every asset - Kenney, itch.io generator, or otherwise - gets a registry entry
(source, author, license, date, files copied). The template and the gate proof
requirements live in `production-pipeline.md` ("Asset provenance").
