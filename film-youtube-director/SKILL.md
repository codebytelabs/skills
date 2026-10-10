---
name: film-youtube-director
description: >-
  YouTube director for AI video. Optimizes retention, pattern interrupts, hooks,
  B-roll timing, emotional beats, thumbnail concepts. Triggers /youtube-director,
  youtube video, retention, hook, b-roll plan.
od.mode: utility
od.category: video-generation
triggers: youtube director, retention, pattern interrupt, b-roll, thumbnail idea
---

# Film YouTube Director

## Output

```markdown
# YouTube Plan — [Title]

## Hook (0–30s)
- Pattern interrupt at: [0:00, 0:08, 0:22]
- Open loop: [question withheld until min 4]

## Retention map
| Segment | Beat | Visual | Risk |
|---------|------|--------|------|
| 0:00 | Cold open | ECU + text | drop-off if slow |

## B-roll list
[Timestamped inserts — hand to storyboard]

## Zoom / emphasis timing
[Editor notes]

## Thumbnail (3 concepts)
1. [face + 3 words + contrast color]

## Shorts cut
[Vertical reframes — `reframe` MCP post]
```

## MCP

- `shorts_studio_create` for reel variants
- `virality_predictor` on rough cut
- `get_youtube_explainer_presets` if explainer format

## Chain

Often pairs with `film-producer` + `film-director` for long-form; `film-batch-generator` for thumbnail variants.
