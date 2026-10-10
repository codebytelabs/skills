---
name: film-credit-optimizer
description: >-
  Credit optimizer for Higgsfield generation. Routes shots through draft → turbo
  → mid → hero model tiers (Kling Turbo, Seedance, Veo). Preflights get_cost.
  Triggers /credit-optimizer, save credits, draft then hero, model selector.
od.mode: utility
od.category: video-generation
triggers: credit optimizer, save credits, model selector, draft then hero, generation tier
---

# Film Credit Optimizer

Draft cheap → approve → hero expensive.

## Tier ladder (video)

| Tier | Model (Higgsfield) | Use |
|------|-------------------|-----|
| **0 Sketch** | `kling3_0_turbo` | Composition, motion test, timing |
| **1 Draft** | `seedance_2_0` short / identity test | Character lock, 5s tests |
| **2 Mid** | `kling3_0` | Multi-shot, audio, motion transfer |
| **3 Hero** | `veo` / `sora` / highest Seedance | Final export, 1–3 shots only |

## Tier ladder (image)

| Tier | Model | Use |
|------|-------|-----|
| Draft | `soul_cast` / fast Flux | Layout |
| Mid | `soul_2` one-off refs | Character refs |
| Hero | `soul_2` + `soul_id` / `nano_banana_pro` 4K | Finals, text-heavy |

## Workflow

1. Read `generation-plan.md` or shot list.
2. Assign tier per shot (hook + CTA often hero; B-roll draft).
3. Preflight: `generate_*` with `get_cost: true` for hero total.
4. If over budget → downgrade B-roll, shorten duration, reduce hero count.
5. Output updated plan:

```markdown
| Shot | Tier | Model | Est. credits | Gate |
|------|------|-------|--------------|------|
| 1 | 0 | kling3_0_turbo | 4 | User approves motion |
| 1 | 3 | seedance_2_0 | 15 | After PASS from video-critic |
```

## Rules

- Never hero-tier entire timeline on first pass.
- `balance` MCP before large batches.
- User says "final quality" → hero only named shots, rest stay mid.

## MCP

- `models_explore(action:'recommend')` when new model ships
- `get_cost: true` on every hero batch
- `show_plans_and_credits` if insufficient
