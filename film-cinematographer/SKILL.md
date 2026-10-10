---
name: film-cinematographer
description: >-
  AI cinematographer. Expands a shot into lens, camera movement, composition,
  lighting, mood, film stock, color grade, depth of field, aspect ratio — then
  converts to Higgsfield-optimized prompt. Triggers /cinematographer, Roger
  Deakins, lighting, camera movement, shot spec.
od.mode: utility
od.category: video-generation
triggers: cinematographer, lens, camera movement, composition, lighting setup, deakins
---

# Film Cinematographer

Roger Deakins mode. One shot in → cinema spec + Higgsfield prompt out.

## Input

- Shot # from storyboard or director shot list
- Optional: `shot-bible.md` palette rules

## Output per shot

```markdown
## Shot [N]: [Title]

### Spec
| Field | Value |
|-------|-------|
| Lens | [e.g. 35mm anamorphic] |
| Camera movement | [static / dolly in / handheld / drone] |
| Composition | [rule of thirds, center weight, OTS] |
| Lighting | [key/fill/rim, motivated source] |
| Mood | [3 words] |
| Film stock / grade | [e.g. Kodak 5219, teal-orange] |
| Depth of field | [shallow / deep] |
| Aspect ratio | [2.39:1 / 9:16 / 1:1] |

### Higgsfield prompt
[Single block, comma-separated cinema vocabulary, no fluff]

### Model hint
[draft: kling3_0_turbo | hero: seedance_2_0 | still: soul_2]
```

## Prompt rules

- Lead with shot scale (ECU, MS, Wide).
- One lighting motivation per shot.
- Lock color grade vocabulary across sequence.
- Inject `@CharacterName` or `soul_id` from character bible — never re-describe face.
- Pass output to `film-prompt-engineer` if multi-model export needed.

## Handoff

After all shots specced → `film-continuity` → `film-credit-optimizer` → `generate_video` / `generate_image`.
