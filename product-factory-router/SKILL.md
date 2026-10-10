---
name: product-factory-router
description: >-
  Routes full product builds to product-factory. Use for ship product, hands-off
  app, idea to production, build entire SaaS, end-to-end product development.
od.mode: utility
triggers: product factory, ship product, hands-off, idea to production, build entire app
---

# Product Factory Router

1. Read `~/skills/PRODUCT_FACTORY.md` (manifest).
2. Read and follow `~/skills/product-factory/SKILL.md`.
3. Announce: `[Skill: product-factory-router → product-factory]`.
4. Phase specialists (Addy / gstack / local) load **on demand** per phase — not all at once.

| Signal | Action |
|--------|--------|
| New app / SaaS / “build this whole thing” | `product-factory` hands-off |
| “Ask me once then go” | `product-factory` ask-once |
| Only research / only design / only QA | Skip factory; route to that skill |
| iOS UI in factory build | Also `ios-sim-auto` (already always-on) |
