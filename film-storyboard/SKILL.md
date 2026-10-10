---
name: film-storyboard
description: >-
  Storyboard generator. Breaks scenes into numbered shots with type (wide, OTS,
  CU), subject, duration, and transitions. Professional panel layout. Triggers
  /storyboard, fight scene storyboard, shot breakdown.
od.mode: utility
od.category: video-generation
triggers: storyboard, shot breakdown, storyboard panels, ots, insert shot
---

# Film Storyboard

Scene → numbered panels ready for cinematographer.

## Input

- Scene description, screenplay beat, or director shot list
- Optional: `story-bible.md` for location/character context

## Output

```markdown
# Storyboard — [Scene name]

| Panel | Shot type | Subject / action | Dur | Lens hint | Transition |
|-------|-----------|------------------|-----|-----------|------------|
| 1 | Wide | Establish arena | 3s | 24mm | Cut |
| 2 | OTS | Hero sees opponent | 2s | 50mm | Cut |
| 3 | CU | Fist impact | 1s | 85mm | Smash cut |
| 4 | Reaction | Crowd gasp | 2s | 35mm | Cut |
| 5 | Insert | Glove detail | 1s | macro | Cut |
| 6 | Drone | Pull back reveal | 4s | wide | Fade |

## Panel notes
- **Screen direction:** [L→R consistent]
- **180° line:** [maintained / crossed intentionally at panel X]
- **VFX:** [if any]
```

## Shot type vocabulary

Wide, ECU, CU, MS, OTS, POV, Insert, Drone, Dutch, Two-shot, Establishing.

## Handoff

Each panel → `film-cinematographer` → `film-prompt-engineer` → generation.

For visual boards (optional): `generate_image` per panel as static comp — low-res draft OK.
