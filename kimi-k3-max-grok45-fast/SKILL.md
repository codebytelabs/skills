---
name: kimi-k3-max-grok45-fast
description: >-
  Premium KimiK3 Max Grok45 Fast — Kimi K3 Max plans, Cursor Grok 4.5 High Fast
  implements. Strong Moonshot planning with fast Grok build. Use with
  /kimi-k3-max-grok45-fast for plan-then-build routing.
od.mode: utility
---

# KimiK3 Max Grok45 Fast

**Plan:** Kimi K3 Max · **Build + Burst:** Cursor Grok 4.5 High Fast

```
/kimi-k3-max-grok45-fast Add multi-tenant auth — plan then build
/kimi-k3-max-grok45-fast plan only: event-sourcing vs CRUD for orders
/kimi-k3-max-grok45-fast build from handoff: [paste K3MG45F Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `k3mg45f-planner` | `kimi-k3-max` |
| Build | `k3mg45f-builder` | `cursor-grok-4.5-high-fast` |
| Burst | `k3mg45f-worker` | `cursor-grok-4.5-high-fast` |

Handoff: **K3MG45F Handoff**.

**vs `/opus5-xhigh-grok45-fast`:** same Grok build tier; planner is **Kimi K3 Max** (not Opus 5).  
**vs `/grok45-xhigh-composer-fast`:** Kimi plans; Grok is the **builder**, not the planner.  
**vs `/gpt55-xhigh-composer-fast`:** Kimi plan + Grok build (not Composer Fast).
