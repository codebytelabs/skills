---
name: film-director
description: >-
  AI film director. Turns a brief into story, screenplay, beat sheet, shot list,
  emotion curve, pacing, and transitions. Use for commercials, shorts, trailers,
  narrative video. Triggers /director, screenplay, beat sheet, emotional commercial.
od.mode: utility
od.category: video-generation
triggers: director, screenplay, beat sheet, shot list, emotional commercial, film director
---

# Film Director

The creative brain. Translates intent into shootable structure.

## Input

- User brief, or `projects/<slug>/brief.md` from `film-producer`
- Optional: character names from `film-character-bible`

## Output (all sections unless user asks for subset)

1. **Logline** — one sentence
2. **Story** — 2–3 paragraphs
3. **Screenplay** — slug lines + action + dialogue (standard format)
4. **Beat sheet** — numbered beats with duration %
5. **Emotion curve** — beat → emotion (tension/joy/grief/etc.) ASCII or list
6. **Shot list** — shot #, type, subject, duration, transition in/out
7. **Pacing notes** — where to cut fast vs hold

## Shot list template

```markdown
| # | Type | Subject | Dur | Transition | Emotion |
|---|------|---------|-----|------------|---------|
| 1 | ECU | Eyes open | 2s | Cut to wide | Intrigue |
| 2 | Wide | Stadium | 4s | Dissolve | Awe |
```

## Rules

- Match platform: TikTok = hook in 1s; cinema = slower build.
- Name characters consistently — pull locked descriptors from character bible.
- Do not write final image prompts here — hand shot list to `film-storyboard` → `film-cinematographer`.
- For ads, also run or hand off to `film-ad-creator` for hook/problem/solution/CTA variants.

## Handoff

```
Next: /storyboard → /cinematographer → /prompt-engineer → Higgsfield generate
```
