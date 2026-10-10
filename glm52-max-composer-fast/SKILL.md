---
name: glm52-max-composer-fast
description: >-
  GLM52 Max Composer Fast — GLM 5.2 Max plans, Composer 2.5 Fast implements.
  Budget-friendly frontier planning with fast build tier. Use with
  /glm52-max-composer-fast. Same stack as economical-intelligence with explicit
  Max model slug.
od.mode: utility
---

# GLM52 Max Composer Fast

**Plan:** GLM 5.2 Max · **Build + Burst:** Composer 2.5 Fast

```
/glm52-max-composer-fast Add webhook retry logic — plan then build
/glm52-max-composer-fast plan only: folder structure for billing module
/glm52-max-composer-fast build from handoff: [paste G52MCF Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `g52mcf-planner` | `glm-5.2-max` |
| Build | `g52mcf-builder` | `composer-2.5-fast` |
| Burst | `g52mcf-worker` | `composer-2.5-fast` |

Enable **GLM 5.2** in Settings → Models. Handoff: **G52MCF Handoff**.

**Alias:** `/economical-intelligence` — same budget tier, uses `eir-*` subagents (`glm-5.2` slug).
