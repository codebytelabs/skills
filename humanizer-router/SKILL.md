---
name: humanizer-router
description: >-
  Routes humanize, deplagiarize, and style-voice rewrite tasks. Parses tone/style
  phrases, runs humanizer pipeline, optional HumanizerNinja API. Use for humanize
  text, AI detector, plagiarism, rewrite in author style, /humanizer.
od.mode: utility
triggers: humanizer router, humanize text, pass AI detector, rewrite my draft
---

# Humanizer Router

> Read first when user wants **human-sounding rewrite** of existing text.

## Route

| Signal | Skill |
|--------|-------|
| Humanize / detector / plagiarism / style rewrite | `humanizer` |
| Harsh prose QC (fiction) | `fiction-critic` |
| Write new story | `fiction-writer` |
| Ad copy | `copywriting` |

## Default

1. Parse tone/style from user message → [humanizer/references/style-presets.md](../humanizer/references/style-presets.md)
2. Read `humanizer/SKILL.md`
3. Run pipeline; quality gate before show user
4. Announce: `[Humanizer: tone X, style Y, passes N]`

## Manifest

`~/skills/HUMANIZER_SKILLS.md`
