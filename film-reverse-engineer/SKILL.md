---
name: film-reverse-engineer
description: >-
  Reverse engineer reference video into prompt, camera, lighting, lens, movement,
  transitions, and likely model. Uses Higgsfield video_analysis. Triggers
  /reverse-engineer, analyze video style, recreate this video.
od.mode: utility
od.category: video-generation
triggers: reverse engineer, analyze video, recreate style, video to prompt
---

# Film Reverse Engineer

Generalized style analyzer — like Higgsfield video analyzer, model-agnostic output.

## Workflow

1. **Import video**
   - URL → `media_import_url`
   - Local → `media_upload_widget`
2. **Analyze** — `video_analysis_create` → poll `video_analysis_status`
3. **Synthesize report:**

```markdown
# Reverse Engineer — [source]

## Summary
[Genre, mood, 1 paragraph]

## Prompt (recreation)
```
[Full generative prompt]
```

## Camera
- Lens estimate: [35mm / anamorphic / etc.]
- Movement: [dolly, handheld, static]
- Composition: [framing notes]

## Lighting
- Key/fill/rim, color temp, motivated sources

## Color & grade
[Stock / look tokens → hand to film-colorist]

## Transitions
[Cut rhythm, speed ramps]

## Likely model
[Seedance / Kling / live action / etc. — hypothesis]

## Higgsfield regen plan
1. Draft: [model + prompt]
2. Hero: [model after critic PASS]
```

## Handoff

- Prompt → `film-prompt-engineer` for multi-model
- Look → `film-cinematographer` for shot-by-shot rebuild
- Execute → `higgsfield-router`
