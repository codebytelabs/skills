---
name: economical-intelligence
description: >-
  Economical Intelligence Routing — GLM 5.2 Max for planning, Composer 2.5 Fast
  for implementation.   Budget-friendly frontier planning with fast build tier. Use with
  /economical-intelligence or /glm52-max-composer-fast (same stack).
od.mode: utility
---

# Economical Intelligence Routing

**Plan:** GLM 5.2 Max · **Build + Burst:** Composer 2.5 Fast

```
/economical-intelligence <task>
/economical-intelligence plan only: evaluate caching options
/economical-intelligence build from handoff: [paste EIR Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `eir-planner` | `glm-5.2-max` |
| Build | `eir-builder` | `composer-2.5-fast` |
| Burst | `eir-worker` | `composer-2.5-fast` |

Enable **GLM 5.2** in Cursor Settings → Models. Handoff: **EIR Handoff**.
