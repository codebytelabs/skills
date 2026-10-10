---
name: sonnet5-max-composer-fast
description: >-
  Sonnet5 Max Composer Fast — Claude Sonnet 5 thinking Max plans, Composer 2.5 Fast
  implements. Balanced frontier planning with fast build tier. Use with
  /sonnet5-max-composer-fast.
od.mode: utility
---

# Sonnet5 Max Composer Fast

**Plan:** Sonnet 5 thinking Max · **Build + Burst:** Composer 2.5 Fast

```
/sonnet5-max-composer-fast Refactor API layer — plan then build
/sonnet5-max-composer-fast plan only: state management approach
/sonnet5-max-composer-fast build from handoff: [paste S5MCF Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `s5mcf-planner` | `claude-sonnet-5-thinking-max` |
| Build | `s5mcf-builder` | `composer-2.5-fast` |
| Burst | `s5mcf-worker` | `composer-2.5-fast` |

Max Mode recommended (API pool). Handoff: **S5MCF Handoff**.
