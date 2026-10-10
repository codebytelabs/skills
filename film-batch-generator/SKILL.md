---
name: film-batch-generator
description: >-
  Batch generator for AI prompts and assets. Creates N prompts, outfits, poses,
  thumbnails, or hooks in one structured pass. Triggers /batch-generator, batch
  prompts, 20 thumbnails.
od.mode: utility
od.category: video-generation
triggers: batch generator, batch prompts, 20 outfits, bulk generate
---

# Film Batch Generator

## Modes

| Mode | Output |
|------|--------|
| `prompts` | N shot prompts from one scene |
| `outfits` | N wardrobe variants, same character |
| `poses` | N still poses for ref sheet |
| `thumbnails` | N YouTube thumb concepts |
| `hooks` | N opening lines / first-frame ideas |

## Output format

```markdown
# Batch — [mode] × [N]

| # | Prompt / concept | Model tier | Character |
|---|------------------|------------|-----------|
| 1 | ... | draft | @Arjun |
```

## Execution

1. Run `film-credit-optimizer` — all batch items default **draft** unless user says hero.
2. Write to `prompts/batch-{date}-{mode}.md`
3. Execute via Higgsfield `generate_*` sequentially or in small parallel batches (watch `balance`).
4. Register outputs in `film-asset-manager` registry.

## Rules

- Cap N at 20 per batch unless user confirms credits.
- Preflight total cost with `get_cost: true` × N estimate.
