---
name: opus48-composer-fast
description: >-
  Premium Opus48 Composer Fast — Claude Opus 4.8 High plans, Composer 2.5 Fast
  implements. Deepest planning with fast/cheap build tier. Use with
  /opus48-composer-fast.
od.mode: utility
---

# Opus48 Composer Fast

**Plan:** Opus 4.8 High · **Build + Burst:** Composer 2.5 Fast

```
/opus48-composer-fast Add OAuth — plan then build
/opus48-composer-fast plan only: database migration strategy
/opus48-composer-fast build from handoff: [paste O48CF Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `o48cf-planner` | `claude-opus-4-8-thinking-high` |
| Build | `o48cf-builder` | `composer-2.5-fast` |
| Burst | `o48cf-worker` | `composer-2.5-fast` |

Max Mode required for Opus planner. Handoff: **O48CF Handoff**.
