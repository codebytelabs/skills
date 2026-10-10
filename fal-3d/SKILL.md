---
name: fal-3d
description: >-
  Generate 3D meshes via fal.ai (Meshy / Trellis-class image-to-3d) when
  Higgsfield generate_3d is unavailable or the user names fal/Meshy. Game
  assets, AR, product sculpts. Prefer render-3d-router first.
triggers:
  - fal 3d
  - meshy
  - trellis
  - hunyuan3d
  - text to 3d
  - image to 3d
od:
  mode: image
  category: 3d-shaders
  upstream: "https://github.com/fal-ai-community/skills"
---

# fal-3d

Announce: `[Skill: fal-3d]`

Prefer **Higgsfield `generate_3d`** via `render-3d-router` when that MCP is connected. This skill is the fal.ai fallback.

## When to use

- User names fal / Meshy / Trellis / Hunyuan3D specifically.
- Higgsfield 3D MCP error or no credits.
- Batch game-asset pipeline already on fal keys.

## How

1. Confirm `FAL_KEY` (or project fal MCP) exists. If missing, say so — do not fake a mesh.
2. Image-to-3d: upload image → `fal-ai/meshy/v6/image-to-3d` (rigging optional).
3. Text-to-3d only if the chosen fal model supports it; otherwise generate an orthographic image first (`fal-generate` / Higgsfield `generate_image`) then image-to-3d.
4. Download GLB. Do not claim print-ready CAD — that is `cad-render`.

Reference recipe (character roster, expensive): `_vendor/fal-ai-skills/skills/fal-regenerate-3d/SKILL.md`.

Upstream catalog: https://github.com/fal-ai-community/skills
