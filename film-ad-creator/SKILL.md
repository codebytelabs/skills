---
name: film-ad-creator
description: >-
  Ad creator for AI video. Given product or brand, outputs hook, problem, solution,
  CTA, and platform variants (UGC, luxury, TikTok, Instagram, YouTube). Uses
  Higgsfield marketing workflows. Triggers /ad-creator, product ad, ugc ad,
  commercial.
od.mode: utility
od.category: marketing-creative
triggers: ad creator, product ad, ugc ad, commercial, cta, hook problem solution
---

# Film Ad Creator

## Input

Product, URL, or one-line offer (e.g. "protein powder").

## Output

```markdown
# Ad Package — [Product]

## Core script (30s)
- Hook (0–3s): 
- Problem (3–8s):
- Solution (8–20s):
- CTA (20–30s):

## Variants
| Variant | Hook | Visual style | Platform |
|---------|------|--------------|----------|
| UGC | | handheld, creator | TikTok 9:16 |
| Luxury | | studio, slow mo | Instagram |
| Direct response | | text overlay | YouTube pre-roll |

## Shot list
[→ hand to film-storyboard]

## Higgsfield path
- Product URL → `show_marketing_studio` / `marketing_studio_video`
- Or `get_workflow_instructions` for UGC / Unboxing presets
```

## MCP

- `get_workflow_instructions` — ad / UGC workflows
- `generate_video` with `marketing_studio_video`
- `virality_predictor` on hero cut

## Chain

`film-ad-creator` → `film-director` (short form) → storyboard → generate
