---
name: fiction-router
description: >-
  Master router for narrative fiction writing. Routes to fiction-writer (5-phase
  bible→outline→draft→critique), fiction-critic (adversarial gate), film-director
  when output is for video production. Use for write a story, novel, short fiction,
  story bible, fiction slop, continue my story, /fiction.
od.mode: utility
od.category: documents
triggers: fiction router, write fiction, short story, novel, story bible, narrative fiction
---

# Fiction Router

> Read first for any **narrative fiction** task (prose, not marketing copy).

## Classify

| Signal | Route |
|--------|-------|
| New story from idea | `fiction-writer` Phases 1→5 |
| Revise flat / AI slop draft | `fiction-writer` Phase 5 → `fiction-critic` |
| Publication / harsh QC | `fiction-critic` after draft |
| Screenplay for **filming** | `fiction-writer` bible → `film-director` |
| Ad copy / landing page | `copywriting` — **not** this router |

## Default pipeline

```
/fiction [idea]
  → Phase 1 intake (batch questions)
  → Phase 2 story bible (confirm)
  → Phase 3 outline (confirm)
  → Phase 4 draft (craft rules inline)
  → Phase 5 self-critique
  → optional fiction-critic (adversarial)
  → deliver
```

## Project files

```
~/Writing/projects/<slug>/
├── story-bible.md
├── outline.md
├── draft-v01.md
└── critique-v01.md
```

## Manifest

`~/skills/FICTION_SKILLS.md`

## Announce

`[Fiction: fiction-writer]` or `[Fiction: fiction-critic]`
