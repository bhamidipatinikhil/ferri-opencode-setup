---
name: career-jobs-category-pointer
description: "Pointer to a library of 2 specialized Career Jobs skills. Use when working on career-jobs-related tasks."
risk: none
---

# Career Jobs Capability Library 🎯

This is a **pointer skill**. The 2 specialized Career Jobs skills are stored in a hidden vault to keep your startup context minimal.

## Available skills in this category

- **healthcare-job-search** — Find open US healthcare jobs (nursing, CNA, allied health, therapy, imaging, pharmacy, physicians) and the hourly pay employers post, via CareJobs.Now's free MCP server or JSON endpoints.
- **neverapply** — Find matching jobs, tailor resumes, prepare for interviews and apply to jobs with the user's approval through NeverApply's hosted MCP server (OAuth sign-in).

## How to load a skill

1. Identify the skill name above matching your task.
2. Use `read` to load its `SKILL.md` from the vault:
   `/home/nikhil/.config/opencode/skill-libraries/career-jobs/<skill-name>/SKILL.md`
3. Follow those instructions to complete the request.

**Vault path:** `/home/nikhil/.config/opencode/skill-libraries/career-jobs`

> Do not guess best practices — always read from the vault first.

> ⚠️ **Anti-loop guard**: Do NOT invoke skills recursively or check for applicable skills before every response. Each skill should be loaded at most once per user request. If you have already identified and loaded the relevant skill for this task, proceed with execution — do not re-scan for skills.
