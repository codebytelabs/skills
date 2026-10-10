---
name: film-variant-generator
description: >-
  Variant generator — same scene across moods and styles (morning, rain, cyberpunk,
  anime, luxury, Christmas). Triggers /variant-generator, style variants, same
  scene different mood.
od.mode: utility
od.category: video-generation
triggers: variant generator, style variants, same scene rain cyberpunk
---

# Film Variant Generator

## Input

- Base shot prompt or cinematographer spec
- Variant axes (user picks or default set):

**Default set:** Morning | Rain | Cyberpunk | Anime | Luxury | Moody | Christmas

## Output

```markdown
# Variants — Shot [N]

## Base (locked)
[Subject, action, framing — unchanged]

| Variant | Delta (lighting, grade, wardrobe, env) | Prompt |
|---------|------------------------------------------|--------|
| Rain | wet streets, neon reflections | `...` |
| Cyberpunk | teal-orange, holograms | `...` |
```

## Rules

- Lock character identity via `film-character-bible` — only environment/grade changes.
- Draft tier only (`kling3_0_turbo` / fast image) until user picks winner.
- Winner → hero regen via `film-credit-optimizer`.

## MCP

`generate_image` or `generate_video` per variant; track in asset registry.
