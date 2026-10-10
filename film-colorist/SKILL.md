---
name: film-colorist
description: >-
  Color grading advisor for AI film. Suggests film stocks and grades — Kodak, ARRI,
  Blade Runner, Interstellar, Dune, cyberpunk. Maps to prompt tokens for
  Higgsfield. Triggers /colorist, color grade, film stock, teal orange.
od.mode: utility
od.category: video-generation
triggers: colorist, color grade, film stock, kodak, arri, blade runner grade
---

# Film Colorist

## Look library (prompt tokens)

| Look | Prompt fragment |
|------|-----------------|
| Kodak 5219 night | `Kodak 5219, tungsten halation, rich shadows, warm skin` |
| ARRI natural | `ARRI Alexa natural, soft highlight roll-off, neutral grade` |
| Blade Runner | `neon noir, cyan-magenta split, wet streets, high contrast` |
| Interstellar | `IMAX clarity, desaturated earth tones, dust in light beams` |
| Dune | `sand-washed palette, bronze highlights, minimal saturation` |
| Cyberpunk | `teal-orange, neon rim, rain reflections` |
| Luxury product | `high-key, clean whites, soft box, subtle gold accents` |

## Workflow

1. Read `shot-bible.md` or ask genre/mood once.
2. Assign palette to sequence (not per-shot random).
3. Inject same grade clause into every shot prompt in scene.
4. Post: note if `upscale_video` + external grade in Resolve needed.

## Handoff

Pass grade tokens to `film-cinematographer` and `film-prompt-engineer`.
