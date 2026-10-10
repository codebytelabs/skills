---
name: film-prompt-refiner
description: >-
  Grammarly for AI prompts. Polishes weak prompts into cinema-grade specs with
  lens, lighting, movement, and grade. Triggers /prompt-refiner, refine prompt,
  improve prompt.
od.mode: utility
od.category: video-generation
triggers: prompt refiner, refine prompt, improve prompt, polish prompt
---

# Film Prompt Refiner

Weak prompt → production-ready spec.

## Example

**In:** `Man talking in office.`

**Out:**
```
Medium shot. 35mm. Warm tungsten practicals on desk. Natural eye contact to lens.
Subtle handheld micro-movement. Late afternoon window fill. Muted Kodak 2383 grade.
Shallow depth of field. Minimal head movement. Professional corporate documentary tone.
```

## Workflow

1. Parse input for missing dimensions: scale, lens, light, motion, grade, subject detail.
2. Add only justified detail — no bloat.
3. Output refined block + optional Higgsfield one-liner.
4. If character in bible → replace face description with `@Name` / soul reference.

## Rules

- Preserve user intent — refine, don't redirect story.
- Flag ambiguity (time of day, era, genre) with one clarifying question max.
- Hand to `film-prompt-engineer` for multi-model export if needed.
