---
name: sonnet5-xhigh-composer-fast
description: >-
  Sonnet5 XHigh Composer Fast — Claude Sonnet 5 thinking Extra High plans,
  Composer 2.5 Fast implements. Maximum Sonnet reasoning with fast build. Use with
  /sonnet5-xhigh-composer-fast.
od.mode: utility
---

# Sonnet5 XHigh Composer Fast

**Plan:** Sonnet 5 thinking Extra High · **Build + Burst:** Composer 2.5 Fast

```
/sonnet5-xhigh-composer-fast Design auth system — plan then build
/sonnet5-xhigh-composer-fast plan only: caching strategy
/sonnet5-xhigh-composer-fast build from handoff: [paste S5XCF Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `s5xcf-planner` | `claude-sonnet-5-thinking-xhigh` |
| Build | `s5xcf-builder` | `composer-2.5-fast` |
| Burst | `s5xcf-worker` | `composer-2.5-fast` |

Max Mode required (API pool). Handoff: **S5XCF Handoff**.

**vs `/sonnet5-max-composer-fast`:** same build tier; planner uses Extra High instead of Max.
