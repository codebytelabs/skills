---
name: film-sound-design
description: >-
  Sound designer for AI film. Outputs SFX lists, music prompts, atmosphere beds,
  transition audio, layering plan. Triggers /sounddesigner, sound design, sfx,
  music prompt.
od.mode: utility
od.category: audio-music
triggers: sound designer, sound design, sfx list, music prompt, atmosphere
---

# Film Sound Design

## Output per scene

```markdown
# Sound — [Scene]

## Music
- Mood: [tempo, key feel, reference artists]
- Higgsfield `generate_audio` prompt: `[prompt]`
- In/out: [fade at 0:03, swell at 0:12]

## SFX (timestamped)
| Time | SFX | Layer |
|------|-----|-------|
| 0:00 | Crowd roar L | -12dB |
| 0:04 | Whistle hit | -6dB |

## Atmosphere
- Bed: [rain, stadium reverb, office HVAC]

## Transitions
- Whoosh into shot 3, impact hit on smash cut
```

## Rules

- Sound-on platforms: design before final video lock.
- Dialogue scenes → `film-lipsync` owns voice; this skill handles everything else.
- Use `generate_audio` via Higgsfield MCP when available.
