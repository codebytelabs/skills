---
name: film-lipsync
description: >-
  Lip sync specialist for AI video. Covers Seedance audio refs, ElevenLabs,
  Higgsfield dubbing, speech pacing, audio cleanup. Triggers /lipsync, lip sync,
  dubbing, talking head.
od.mode: utility
od.category: video-generation
triggers: lipsync, lip sync, dubbing, talking head, sync audio
---

# Film Lip Sync

## Best practices

| Do | Don't |
|----|-------|
| Frontal or 3/4 face, well lit | Heavy shadow on mouth |
| Audio -6 dBFS, 48kHz WAV | Compressed MP3 |
| Micro-pauses 150–400ms between phrases | Over-trim silence |
| Emotion anchors in prompt | Generic "natural speech" |
| Match mouth scale to character | Extreme profile |

## Workflow

1. Prepare dialogue script + pacing marks.
2. Generate or import voice (`generate_audio`, `create_voice`, ElevenLabs external).
3. **Higgsfield:** `dubbing` or `generate_video` with audio in `medias` role `audio` (check `models_explore` for model).
4. QC with `film-video-critic` — lip sync dimension.
5. Retry with reduced motion on face if drift.

## MCP tools

- `dubbing`, `voice_change`, `generate_audio`, `create_voice`, `list_voices`
- `generate_video` + Seedance audio reference per model schema

## Prompt add-on

```
Minimal head movement. Clear lip articulation. Stable jaw. Natural blink rate.
Audio-driven mouth movement. [emotion]: [determined / warm / urgent]
```
