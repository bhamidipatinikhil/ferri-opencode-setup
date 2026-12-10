# Universal Routing Matrix

Source of truth for UNIVERSAL lanes. For GAME lanes, **delegate** to `../game-studio-director/references/routing-matrix.md` — do not duplicate those rows here.

Match the request to one or more rows, load primary skills in order, then supporting. Skill names below were checked against `ls ~/.config/opencode/skills` (277 entries: 106 godot-*, 114 *-category-pointer, 57 concrete) plus plugin-runtime workflow skills (`brainstorming`, `writing-plans`, `executing-plans`, `tdd`, `systematic-debugging`, `verification-before-completion`, `simplify`, `codebase-design`, `domain-modeling`, `frontend-design`, `ai-slop`, `security-review`, `sharp-edges`, `design-patterns` — available even when not under `skills/`). Concrete `superpowers-*` variants live in `skills/`; prefer the generic name, fall back to `superpowers-*`, and say which you used.

Agent roles: orchestrator, designer, explorer, fixer, oracle, observer. Model names come from the director SKILL.md table.

## Delegation

| Family | Action |
|---|---|
| Any GAME family (BOOTSTRAP, ARCHITECTURE, FEATURE, BUG, REFACTOR, UI-game, LEVEL, ANIMATION, AUDIO-game, MULTIPLAYER, 3D, NARRATIVE, RPG/CARD, SHADER, TEST-game, PERF-game, EXPORT, PUBLISH, REVIEW-game) | DELEGATE to `game-studio-director`: load its SKILL.md, open its routing-matrix row, run its pipeline/gates. Do not re-route here. |

## Universal rows

| Family | Primary skills (load in order) | Supporting | MCP/tools | Agent | Model/effort |
|---|---|---|---|---|---|
| WEB-FRONTEND | `frontend-category-pointer`, `front-end-category-pointer`, `frontend-design` | `ai-slop`, `web-development-category-pointer`, `web-category-pointer`, `design-category-pointer` | playwright for screenshots; browsermcp for user Chrome; context7 for lib docs | designer | muse high |
| BACKEND-API | `backend-category-pointer`, `api-integration-category-pointer`, `database-category-pointer` | `csharp-developer`, `docs-researcher`, `code-reviewer`, `fullstack-category-pointer` | context7 then donsetch/exa fallback | fixer | beam high |
| DEVOPS-CLOUD | `devops-category-pointer`, `cloud-category-pointer` | `automation-category-pointer`, `reliability-category-pointer`, `orchestration-category-pointer` | exa for provider docs; local shell | orchestrator | beam high |
| SECURITY-REVIEW | `security-review`, `code-reviewer` | `sharp-edges`, `security-category-pointer`, `pentest-tools-category-pointer`, `requesting-code-review` pattern | none (read-only diff) | oracle | deepseek max |
| DATA-AI-ML | `data-category-pointer`, `ai-ml-category-pointer`, `ai-agents-category-pointer` | `data-ai-category-pointer`, `data-science-category-pointer`, `ml-ops-category-pointer`, `research-category-pointer` | donsetch/exa/context7 | oracle | deepseek high |
| DOCS-RESEARCH | `docs-researcher`, `research` (plugin) | `company-research`, `search` (exa skill), `context-manager` | tiered research ladder (below): T0 `websearch` (SearXNG) → T1 donsetch/exa single-fetch → T2 `tools/deep_crawl.py` site crawl → T3 `deep_crawl.py --stealth` | explorer | hy4 low; subq high for huge docs |
| COMPANY-LEADS | `company-research`, `lead-generation` | `business-category-pointer`, `marketing-category-pointer`, `seo-category-pointer` | `websearch` (SearXNG) or exa search skill; donsetch fetch; `deep_crawl.py` for multi-page company-site pulls | explorer | hy4 low |
| CONTENT-MEDIA | `media-category-pointer`, `content-category-pointer`, `design-category-pointer` | `create-game-assets`, `pixelforge`, `writing-category-pointer` | pixelforge for PNG; playwright for capture | designer | muse high |
| APP-BUILD | `app-builder-category-pointer`, `mobile-category-pointer`, `productivity-category-pointer` | `project-management-category-pointer`, `writing-plans` | playwright/browsermcp as needed | orchestrator | beam high |
| AUDIO-NONGAME | `audio-design`, `game-audio-mixdown` | `godot-audio` (bus technique only), `media-category-pointer` | mixdown MCP → WAV/OGG + audition | fixer | muse medium |
| 3D-REMOTE | `almighty-3d` | `media-category-pointer`, `graphics-processing-category-pointer` | almighty-3d when enabled; else manual GLB import | fixer | deepseek high |
| VFX-REMOTE | `vfxsmith` | `shader-programming`, `pixelforge` | vfxsmith when enabled; else shader/pixelforge fallback | designer | muse medium |
| BROWSER-AUTO | `browser-automation-category-pointer` | `test-automation-category-pointer`, `testing-category-pointer` | playwright first; camoufox for JS-heavy/anti-bot pages; browsermcp for user session | fixer | beam high |
| TEST-QA | `testing-category-pointer`, `test-automation-category-pointer` | `tdd`, `verification-before-completion`, `code-reviewer` | playwright for web smoke | fixer | beam high |
| WORKFLOW-META | `writing-plans` / `brainstorming` / `systematic-debugging` as fits | `executing-plans`, `subagent-driven-development`, `dispatching-parallel-agents`, `verification-before-completion`, `context-manager`, `meta-category-pointer`, `skill-authoring-category-pointer` | none | orchestrator | muse high for plans; hy4 low for background |
| SKILL-AUTHORING | `opencode-skill-creator`, `skill-authoring-category-pointer` | `writing-skills`, `writing-for-agents` (plugin if present), `code-reviewer` | none | orchestrator | muse high |
| AGENT-SYSTEM | `agent-orchestration-category-pointer`, `agent-persona-category-pointer`, `agent-tooling-category-pointer` | `orchestration-category-pointer`, `workflow-category-pointer`, `context-manager` | none | orchestrator | deepseek high |

## Tiered research ladder (DOCS-RESEARCH / COMPANY-LEADS)

Escalate only when the lower tier fails. All tiers target the repo venv `~/.local/share/opencode-research-venv` (NixOS: prefix browser launches with `LD_LIBRARY_PATH=$HOME/.nix-profile/lib:/run/current-system/sw/lib`).

- **T0 instant:** `websearch` (self-hosted SearXNG at `SEARXNG_URL`, default `http://127.0.0.1:8080`) for link discovery; single-page reads via donsetch `web_fetch` or exa fetch.
- **T1 single-fetch:** `browsermcp` (user's Chrome) or `playwright` snapshot for one JS-heavy page; `camoufox` MCP only when T0/T1 hits bot checks.
- **T2 site crawl:** `tools/deep_crawl.py` standard engine (Crawlee PlaywrightCrawler, headless Chromium, same-hostname + `--allow-pattern`, cap `--max-pages 15`, `--concurrency 2`). Output: per-page `NN-slug.md` + `_index.md` manifest in the given `--out-dir`.
- **T3 stealth crawl:** same tool with `--stealth` (Camoufox `AsyncNewBrowser` + semaphore BFS, depth 2). Use for anti-bot, fingerprinting, or login-wall-adjacent public pages. Never for paywalled content or credential-gated flows without explicit user approval.
- **Evidence rule:** every tier writes its artifact path into the report (search query + hit count for T0, fetched URL for T1, `_index.md` path + page count for T2/T3).

## Fallback rules (mirror game director)
- **MCP/server not connected:** use the fallback in `toolchain.md` (e.g. Tiled files as text, docs via the other search server, screenshots via the other browser tool).
- **Specialized skill missing:** fall back to the pointer category + `docs-researcher`, and say what was missing.
- **Pointer vault expansion:** open `skill-libraries/<group>/` (108 groups, ~2604 skills) only when the pointer description is insufficient; load at most 2–3 vault skills per task.
- **No test suite yet:** generate/run the smallest check that proves the claim (build, lint, unit, or smoke) before claiming verification.
- **Ambiguous request spanning rows:** load the process skill first (`brainstorming` new idea, `systematic-debugging` failure, `writing-plans` multi-step), then the domain rows.

## Example routing

| Prompt | Row(s) | First skills |
|---|---|---|
| "Build a landing page for my bakery" | WEB-FRONTEND | `brainstorming` → `frontend-category-pointer` → `frontend-design` → playwright screenshot |
| "Add auth to my API" | BACKEND-API | `writing-plans` → `backend-category-pointer` → `api-integration-category-pointer` |
| "Review this branch for security holes" | SECURITY-REVIEW | `security-review` → `code-reviewer` → `sharp-edges` |
| "Research competitors for X" | COMPANY-LEADS | `company-research` → exa search |
| "Find docs for library Y v3" | DOCS-RESEARCH | `docs-researcher` → donsetch/exa → context7 |
| "Make a sword hit sound" (non-game use) | AUDIO-NONGAME | `audio-design` → `game-audio-mixdown` → mixdown MCP |
| "Automate this browser form" | BROWSER-AUTO | `browser-automation-category-pointer` → playwright |
| "Start a new Godot platformer" | GAME-BOOTSTRAP | DELEGATE → `game-studio-director` BOOTSTRAP row |
| "Player falls through floor" | GAME-BUG | DELEGATE → `game-studio-director` BUG row |
