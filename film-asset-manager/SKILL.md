---
name: film-asset-manager
description: >-
  Asset manager for AI film projects. Tracks characters, props, backgrounds,
  locations, logos, voice IDs, Soul characters, reference images, folder structure,
  and naming conventions. Triggers /asset-manager, project structure, asset registry.
od.mode: utility
od.category: video-generation
triggers: asset manager, project structure, naming convention, asset registry
---

# Film Asset Manager

Project filesystem + registry — underrated glue.

## Standard tree

```
~/AIGenerated-Image-FilmMaking-Workflows/projects/<slug>/
├── brief.md
├── story-bible.md
├── shot-bible.md
├── generation-plan.md
├── post-checklist.md
├── characters/          # film-character-bible YAML/md per character
├── locations/
├── props/
├── storyboards/
├── prompts/               # shot-001-higgsfield.txt
├── assets/
│   ├── images/
│   ├── videos/
│   ├── audio/
│   └── refs/
├── exports/
│   └── hero/
└── registry.json          # machine-readable index
```

## Naming conventions

| Asset | Pattern | Example |
|-------|---------|---------|
| Shot prompt | `shot-{NNN}-{model}.txt` | `shot-004-seedance.txt` |
| Image export | `{slug}-s{NNN}-{tier}-v{VV}.png` | `football-s003-hero-v02.png` |
| Video export | `{slug}-s{NNN}-{tier}-v{VV}.mp4` | |
| Character ref | `char-{name}-ref-{NN}.png` | |

## registry.json template

```json
{
  "project": "football-commercial",
  "characters": [{ "name": "Arjun", "soul_id": "", "bible": "characters/arjun.md" }],
  "shots": [{ "id": 1, "prompt": "prompts/shot-001.txt", "job_ids": [], "hero_url": "" }],
  "voices": [],
  "elements": []
}
```

## Workflow

1. On new project → scaffold folders + `registry.json`.
2. After each `generate_*` → append `job_id`, URLs to registry.
3. Link Higgsfield `show_characters` / `show_reference_elements` IDs.
4. Report missing assets before generation batch.

## Rules

- Never scatter exports on Desktop — always `exports/`.
- Deduplicate refs — one canonical path per image.
- Hand registry to `film-continuity` and `film-video-critic`.
