---
name: lifestyle-category-pointer
description: "Pointer to a library of 1 specialized Lifestyle skills. Use when working on lifestyle-related tasks."
risk: none
---

# Lifestyle Capability Library 🎯

This is a **pointer skill**. The 1 specialized Lifestyle skills are stored in a hidden vault to keep your startup context minimal.

## Available skills in this category

- **party-planning** — Estimate party food and drink quantities, select games, and draft hosting timelines using HostPartyPlay's published planning heuristics.

## How to load a skill

1. Identify the skill name above matching your task.
2. Use `read` to load its `SKILL.md` from the vault:
   `/home/nikhil/.config/opencode/skill-libraries/lifestyle/<skill-name>/SKILL.md`
3. Follow those instructions to complete the request.

**Vault path:** `/home/nikhil/.config/opencode/skill-libraries/lifestyle`

> Do not guess best practices — always read from the vault first.

> ⚠️ **Anti-loop guard**: Do NOT invoke skills recursively or check for applicable skills before every response. Each skill should be loaded at most once per user request. If you have already identified and loaded the relevant skill for this task, proceed with execution — do not re-scan for skills.
