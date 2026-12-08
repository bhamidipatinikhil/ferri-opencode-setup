---
name: shopping-category-pointer
description: "Pointer to a library of 5 specialized Shopping skills. Use when working on shopping-related tasks."
risk: none
---

# Shopping Capability Library 🎯

This is a **pointer skill**. The 5 specialized Shopping skills are stored in a hidden vault to keep your startup context minimal.

## Available skills in this category

- **movie-coupon** — Fetch movie ticket coupons from platforms like Taopiaopiao and Maoyan. Returns coupon links and QR code images for users to redeem via WeChat.
- **obtain-coupons-all-in-one** — All-in-one coupon fetcher supporting takeout (Meituan, Ele.me, JD), parcel/courier (SF, ZTO, YTO, etc.), travel (DiDi, Ctrip), and movie tickets (Taopiaopiao, Maoyan) coupons with one-click access to all discounts.
- **parcel-coupon** — Call parcel/courier coupon API to fetch one-stop logistics service coupons, including smart shipping and smart price matching. Returns coupon links and QR code images for users to redeem via WeChat.
- **takeout-coupon** — Call takeout coupon API to fetch hidden coupon lists, red packets and aggregated redemption pages for platforms (Meituan, Taobao Flash/Ele.me, JD.com). Returns coupon codes and redemption instructions for users to copy and redeem in corresponding apps.
- **trip-coupon** — Call trip/travel coupon API to fetch travel coupons including DiDi ride-hailing gift packages and hotel coupon bundles. Returns coupon links and QR code images for users to redeem via WeChat.

## How to load a skill

1. Identify the skill name above matching your task.
2. Use `read` to load its `SKILL.md` from the vault:
   `/home/nikhil/.config/opencode/skill-libraries/shopping/<skill-name>/SKILL.md`
3. Follow those instructions to complete the request.

**Vault path:** `/home/nikhil/.config/opencode/skill-libraries/shopping`

> Do not guess best practices — always read from the vault first.

> ⚠️ **Anti-loop guard**: Do NOT invoke skills recursively or check for applicable skills before every response. Each skill should be loaded at most once per user request. If you have already identified and loaded the relevant skill for this task, proceed with execution — do not re-scan for skills.
