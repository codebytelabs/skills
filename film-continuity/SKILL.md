---
name: film-continuity
description: >-
  Scene continuity checker before AI generation. Validates lighting, wardrobe,
  screen direction, props, weather, time of day across shots. Triggers
  /continuity, continuity check, screen direction.
od.mode: utility
od.category: video-generation
triggers: continuity, continuity check, screen direction, wardrobe continuity
---

# Film Continuity

Pre-flight gate before burning credits.

## Input

- Storyboard or shot list with cinematographer specs
- Character bible + story bible

## Checklist (report pass/fail per shot)

| Check | Question |
|-------|----------|
| Lighting | Same time of day / motivated sources across sequence? |
| Wardrobe | Outfit matches bible for this scene? |
| Hair / makeup | Locked tokens unchanged? |
| Screen direction | Eyelines and movement L/R consistent? |
| 180° rule | Crossed only on purpose? |
| Props | Present in all shots that need them? |
| Weather | Rain/sun/wind consistent? |
| Location | Same set dressing vocabulary? |
| Color grade | Same stock/grade terms in prompts? |

## Output

```markdown
# Continuity Report — [Scene]

| Shot | Status | Issues | Fix |
|------|--------|--------|-----|
| 3 | FAIL | Wardrobe: jacket in 2, t-shirt in 3 | Add "denim jacket" to shot 3 prompt |
| 4 | PASS | — | — |

## Blockers
[List must-fix before generate]

## Approved for generation
[Shot numbers]
```

## Rules

- Block hero-tier `generate_*` on FAIL blockers.
- Auto-fix prompt deltas when obvious; else ask user once.
- Re-run after storyboard or wardrobe changes.
