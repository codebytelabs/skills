---
description: Run unified SEO, GEO (AI search), AEO, schema, Core Web Vitals, and closed-loop webapp ranking optimization via seo-router (Agentic-SEO-Skill + python-seo-analyzer).
---

# /seo — Unified SEO / GEO Rank-Loop Orchestrator

Read and follow `~/skills/seo-router/SKILL.md` (which orchestrates `~/skills/seo/SKILL.md` + `python-seo-analyzer`).

## Quick Execution
1. Announce `[Skill: seo-router]` (plus active `~/skills/seo/resources/skills/seo-*.md` sub-skill).
2. Run baseline combined audit:
   ```bash
   python3 ~/skills/seo-router/scripts/seo_loop.py audit <url> --mode both --out ./seo-loop
   ```
3. Apply P0 → P1 → P2 → P3 fixes directly in the webapp codebase, verify build/deploy, then re-run `seo_loop.py audit` + `seo_loop.py diff` until critical/high issues hit zero.
