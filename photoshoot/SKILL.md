---
name: photoshoot
description: Consistent multi-shot portrait, fashion, editorial, and couple photoshoot prompt series generator (standalone ComfyUI-Photoshoot engine, zero ComfyUI needed). Varies framing, perspective, pose, 94 FACS expressions, lighting, set, wardrobe packs, aspect ratio, and Kronecker seeds while preserving character identity. Outputs ready-to-generate prompts + dimensions + seeds + I2V motion cues for OpenArt, Higgsfield, fal-generate, Imagen, FreeLLM, or ComfyUI. Use on "/photoshoot", "character photoshoot", "consistent character series", "lookbook prompts", "headshot series", or multi-angle portrait shoots.
argument-hint: "[brief | list | pack | render | validate | director-prompt]"
od:
  mode: utility
  category: image-generation
---

# /photoshoot — Consistent Character Multi-Shot Series Engine

Standalone Python stdlib engine from `ComfyUI-Photoshoot` (`v3.2.0`, MIT) adapted into an agent CLI (`~/skills/photoshoot/scripts/photoshoot.py`). Generates deterministic, render-tested English portrait/fashion/couple prompt series **without running ComfyUI**, ready to pipe into `openart-router`, `higgsfield-router`, `fal-generate`, `imagen`, `imagegen`, or FreeLLM (`http://localhost:3001/models/image`).

## Core Rules
- **Consistent character + wardrobe, deterministic seeds:** Kronecker sequence keeps photo #N reproducible while varying framing, pose, expression, lighting, and location.
- **Framing-coupled shortening:** Tight close-ups drop shoes/bottoms automatically; wide/full-body shots trim facial micro-detail so camera distance stays obeyed.
- **Adults only (18+):** Enforced natively (`MINDESTALTER = 18`).
- **Send images via active generator:** Once prompts + dimensions are generated, pass `--json` or `--prompts-only` outputs to `openart-router` (default), `higgsfield-router` (Soul ID / Motion), `fal-generate`, or FreeLLM image API.

## Commands (`python3 ~/skills/photoshoot/scripts/photoshoot.py`)

| Command | Purpose |
|---|---|
| `list <recipes\|packs\|styles\|lighting\|locations\|person\|pose\|expression>` | Browse all built-in English preset tokens & recipes |
| `pack <slug>` | Inspect outfits & custom garments in a starter pack (`streetwear_y2k`, `evening_couture`, `gothic_editorial`, `kawaii`, `maenner`, `uniformen`, `vintage`, `aerobic_80er`) |
| `brief "<text>" [flags]` | Generate validated `photoshoot-shoot/1` JSON from an English brief (`--render` renders prompts immediately) |
| `render <shoot.json> [flags]` | Render prompts, dimensions (`width`x`height`), seeds, and I2V `motion` cues (`--photo N`, `--all`, `--json`, `--prompts-only`) |
| `validate <shoot.json>` | Normalize & strictly validate any hand-edited or LLM-composed shoot JSON |
| `director-prompt "<brief>"` | Emit the full LLM schema + preset catalogue for custom 1–4 outfit shoots |

## References
- `docs/GUIDE.md` — empirical prompt engineering findings & token ordering
- `docs/workflows.md` — draft → selects → anchor-set → LoRA workflows
- `packs/README.md` — visual showcase & structure of all 8 starter packs
