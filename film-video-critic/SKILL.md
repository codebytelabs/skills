---
name: film-video-critic
description: >-
  Critiques AI-generated video or image. Flags identity drift, lighting,
  composition, motion, pacing, lip sync, physics. Suggests improved regen prompt.
  Triggers /video-critic, critique video, identity drift, bad generation.
od.mode: utility
od.category: video-generation
triggers: video critic, critique video, identity drift, regen prompt, bad generation
---

# Film Video Critic

QC layer after generation.

## Input

- Generated asset URL, job_id, or user upload
- Original prompt + character bible entry
- Optional: Higgsfield `video_analysis_create` for structured breakdown

## Review dimensions

| Dimension | Look for |
|-----------|----------|
| Identity drift | Face/hair/body vs bible |
| Lighting | Motivation, exposure, continuity |
| Composition | Framing, headroom, subject weight |
| Motion | Too much / too little / jitter |
| Pacing | Holds too long, weak beat |
| Lip sync | Mouth vs audio (if dialogue) |
| Physics | Hands, hair, cloth, gravity |
| Artifacts | Morphing, extra fingers, flicker |
| Grade | Matches shot bible? |

## Output

```markdown
# Critique — Shot [N]

**Verdict:** PASS | REGEN | HERO REGEN (upgrade model)

## Issues
1. [Issue] — severity: high/med/low

## Suggested prompt delta
```
[Revised prompt — only changed clauses]
```

## Model suggestion
[draft retry | same model + seed | hero tier via credit-optimizer]

## Keep
[What worked — preserve in next prompt]
```

## MCP

- `video_analysis_create` + `video_analysis_status` for reference matching
- Regen via `generate_video` / `generate_image` with revised prompt

## Rules

- Be specific — quote prompt clauses to change.
- Don't blanket-regen; patch prompts surgically.
- Hero shots failing twice → escalate model tier per `film-credit-optimizer`.
