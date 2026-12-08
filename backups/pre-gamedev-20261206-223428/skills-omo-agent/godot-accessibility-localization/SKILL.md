---
name: godot-accessibility-localization
description: "Accessibility and localization for Godot 4 games: screen-reader support, high-contrast themes, subtitles/RTL, localization QA with Loc Audit, StraySpark dialog system i18n, Magnum Game UI (13 languages), Dreamcatcher accessibility metadata, lightsoutgames/godot-accessibility. Use when adding i18n, a11y, or translation handoffs."
---

# Godot Accessibility & Localization

## Quick wins
- **Loc Audit** (free Lite on GitHub): detects overflow, unused, undefined, and hardcoded localization keys. Install via Godot Asset Library. Run before every release.
- **StraySpark Dialog System**: i18n, voice-over, accessibility UI. https://www.strayspark.studio/docs/godot-dialog-system
- **Magnum Game UI**: 13 languages, RTL, subtitles, high contrast. https://posthuman-interactive.itch.io/magnum-game-ui
- **Dreamcatcher**: accessibility metadata for UI. https://jbhprods.itch.io/dreamcatcher-for-godot
- **lightsoutgames/godot-accessibility**: screen-reader integration. https://github.com/lightsoutgames/godot-accessibility
- **Godot Localization Workbench** (StraySpark, paid): 31 MCP/JSON tools for localization QA, fingerprinted plans, recovery of interrupted writes. Godot 4.7.2. https://www.strayspark.studio/products/godot-localization-workbench

## Godot built-in
- Use `TranslationServer` and `.csv`/`.po` catalogs in `res://` locale folders.
- Set `Project Settings > Internationalization > Locale` defaults.
- Test with `--locale` CLI flag: `godot --headless --locale=fr`.

## Accessibility checklist
- All interactive controls reachable via keyboard/gamepad.
- Color is never the only signal (add icons/text).
- Subtitles for all audio; adjustable text size.
- Respect `OS.get_locale()` and reduced-motion settings.

## Localization QA
1. Run Loc Audit.
2. Export pseudo-locale to catch layout overflow.
3. Verify RTL (Arabic/Hebrew) with Magnum UI or custom Control mirroring.
