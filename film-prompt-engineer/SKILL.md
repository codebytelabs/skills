---
name: film-prompt-engineer
description: >-
  Expands a creative idea into optimized prompts for Higgsfield, Kling, Seedance,
  Veo, Sora, Flux, GPT Image, and related models. Use when user has a scene idea
  but not a production prompt. Triggers /prompt-engineer, expand prompt, multi
  model prompt.
od.mode: utility
od.category: video-generation
triggers: prompt engineer, expand prompt, higgsfield prompt, kling prompt, veo prompt
---

# Film Prompt Engineer

Idea in → model-specific prompts out.

## Input

- Plain-language scene (e.g. "girl walking through rain")
- Optional: cinematographer spec, character bible entry, target model

## Output format

```markdown
## Scene
[One-line summary]

### OpenArt (default generate)
**Image id:** `nano-banana-pro` / `gpt-image-2` / `byte-plus-seedream-5-pro` / …
**Video id:** `byte-plus-seedance-2-fast` / `kling-3-omni` / `veo3-1` / …
```
[prompt]
```

### Higgsfield (Soul / studio / 3D path)
**Image:** `soul_2` / `seedance_2_0` / …
```
[prompt]
```

### Kling 3.0
```
[prompt]
```

### Seedance 2.0
```
[prompt]
```

### Veo 3.1
```
[prompt]
```

### Flux / GPT Image (still)
```
[prompt]
```

### Negative / avoid
- [list]
```

## Rules

- OpenArt is default execution when MCP `user-openart` is connected (`openart-router`).
- Higgsfield when Soul / 3D / marketing studio / user named it.
- Use locked character vocabulary from `film-character-bible` — same hair/eyes/clothes tokens every time.
- Video prompts: motion + camera + lighting + duration hint.
- Image prompts: composition + lens + grade + subject.
- Weak input → run `film-prompt-refiner` first.
- Before OpenArt generate: `openart_model_list` + `openart_model_form_get`. Before Higgsfield: `models_explore` if model unclear.

## Chain

`film-director` → `film-cinematographer` → **this skill** → `openart-router` or Higgsfield `generate_*`
