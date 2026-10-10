---
name: film-producer
description: >-
  Pre-production producer for AI film projects. Outputs creative brief, story
  bible, shot bible, generation plan with model/credit estimates, and
  post-production checklist. Use before first generation on any multi-shot
  film, ad, trailer, or YouTube project. Triggers /producer, pre-production,
  creative brief, story bible, generation plan.
od.mode: utility
od.category: video-generation
triggers: producer, pre-production, creative brief, story bible, generation plan
---

# Film Producer

Outputs the **pre-production package** — single source of truth before any Higgsfield generation.

## When to run

- New film, ad, trailer, YouTube piece, or influencer series
- User says `/producer` or starts with vague "make me a video about…"
- Before `/director` on greenfield projects

## Workflow

1. Clarify (max 3 questions if needed): audience, platform, duration, tone, budget tier.
2. Create project slug → `~/AIGenerated-Image-FilmMaking-Workflows/projects/<slug>/`
3. Write five documents (templates below).
4. Hand off to `film-director` or `film-storyboard` per user priority.

## Output files

| File | Contents |
|------|----------|
| `brief.md` | Audience, objective, platform, duration, tone, constraints |
| `story-bible.md` | Characters, locations, props, visual rules, locked vocabulary |
| `shot-bible.md` | Camera language, lenses, movement, lighting, color palette |
| `generation-plan.md` | Per-shot: model, draft vs hero, est. credits, dependencies |
| `post-checklist.md` | Edit, audio, color, captions, export specs |

## brief.md template

```markdown
# Creative Brief — [Title]

## Objective
[What success looks like]

## Audience
[Who, where they watch]

## Platform & format
[9:16 / 16:9, duration, silent vs sound-on]

## Tone & mood
[3–5 adjectives]

## Mandatories
[Logo, CTA, legal, brand colors]

## Anti-goals
[What to avoid]
```

## generation-plan.md template

```markdown
# Generation Plan

| Shot | Purpose | Draft model | Hero model | Est. credits | Notes |
|------|---------|-------------|------------|--------------|-------|
| 1 | Hook | kling3_0_turbo | seedance_2_0 | 6→15 | identity lock |
```

Use `film-credit-optimizer` tiers. Preflight with Higgsfield `get_cost: true`.

## Rules

- Do not call `generate_*` in this skill — planning only.
- Reference `film-character-bible` if characters exist.
- Link to `FILM_SKILLS.md` downstream skills in handoff note.
