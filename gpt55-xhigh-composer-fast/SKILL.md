---
name: gpt55-xhigh-composer-fast
description: >-
  Premium GPT55 XHigh Composer Fast — GPT-5.5 Extra High plans, Composer 2.5 Fast
  implements. Maximum OpenAI reasoning tier with fast/cheap build. Use with
  /gpt55-xhigh-composer-fast when hardest planning is needed on GPT-5.5.
od.mode: utility
---

# GPT55 XHigh Composer Fast

**Plan:** GPT-5.5 Extra High · **Build + Burst:** Composer 2.5 Fast

```
/gpt55-xhigh-composer-fast Design distributed cache layer — plan then build
/gpt55-xhigh-composer-fast plan only: migration strategy for monolith split
/gpt55-xhigh-composer-fast build from handoff: [paste G55XCF Handoff]
```

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `g55xcf-planner` | `gpt-5.5-extra-high` |
| Build | `g55xcf-builder` | `composer-2.5-fast` |
| Burst | `g55xcf-worker` | `composer-2.5-fast` |

Max Mode required (API pool). Handoff: **G55XCF Handoff**.

**vs `/gpt55-composer-fast`:** same build tier; planner uses Extra High instead of High.
