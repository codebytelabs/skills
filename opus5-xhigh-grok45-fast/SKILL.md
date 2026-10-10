---
name: opus5-xhigh-grok45-fast
description: >-
  Premium Opus5 XHigh Grok45 Fast — Claude Opus 5 thinking Extra High plans,
  Cursor Grok 4.5 High Fast implements. Hard Anthropic planning with fast Grok
  build. Use with /opus5-xhigh-grok45-fast for plan-then-build routing.
od.mode: utility
---

# Opus5 XHigh Grok45 Fast

**Plan:** Opus 5 Extra High · **Build + Burst:** Cursor Grok 4.5 High Fast

```
/opus5-xhigh-grok45-fast Add multi-tenant auth — plan then build
/opus5-xhigh-grok45-fast plan only: event-sourcing vs CRUD for orders
/opus5-xhigh-grok45-fast build from handoff: [paste O5XG45F Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `o5xg45f-planner` | `claude-opus-5-thinking-high` (Extra High slug unavailable in pool; High is current Opus 5 max) |
| Build | `o5xg45f-builder` | `cursor-grok-4.5-high-fast` |
| Burst | `o5xg45f-worker` | `cursor-grok-4.5-high-fast` |

Max Mode required for Opus 5 Extra High planner (API pool). Handoff: **O5XG45F Handoff**.

**vs `/opus48-max-composer-fast`:** Opus **5** Extra High plans; build is **Grok 4.5 High Fast** (not Composer Fast).  
**vs `/grok45-xhigh-composer-fast`:** Opus plans; Grok is the **builder**, not the planner.
