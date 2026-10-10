---
name: opus48-max-composer-fast
description: >-
  Premium Opus48 Max Composer Fast — Claude Opus 4.8 thinking Max plans, Composer
  2.5 Fast implements. Maximum Opus reasoning tier with fast/cheap build. Use
  with /opus48-max-composer-fast when hardest Anthropic planning is needed.
od.mode: utility
---

# Opus48 Max Composer Fast

**Plan:** Opus 4.8 thinking Max · **Build + Burst:** Composer 2.5 Fast

```
/opus48-max-composer-fast Add multi-tenant auth — plan then build
/opus48-max-composer-fast plan only: event-sourcing vs CRUD for orders
/opus48-max-composer-fast build from handoff: [paste O48MCF Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `o48mcf-planner` | `claude-opus-4-8-thinking-max` |
| Build | `o48mcf-builder` | `composer-2.5-fast` |
| Burst | `o48mcf-worker` | `composer-2.5-fast` |

Max Mode required (API pool). Handoff: **O48MCF Handoff**.

**vs `/opus48-composer-fast`:** same build tier; planner uses thinking **Max** instead of **High**.
