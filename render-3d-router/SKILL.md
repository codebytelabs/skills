---
name: render-3d-router
description: >-
  Route any 3D generation or render request to the right stack: Higgsfield
  image-to-GLB, fal/Meshy game assets, parametric CAD (build123d), or HTML
  device mockups. Use when the user asks for a 3D model, GLB, mesh, Trellis,
  Hunyuan3D, Meshy, turntable, text-to-3d, image-to-3d, or /render-3d.
od.mode: utility
od.category: 3d-shaders
triggers: 3d model, generate 3d, image to 3d, text to 3d, GLB, mesh, trellis, hunyuan, meshy, turntable, cad part, /render-3d
---

# Render 3D Router

Announce: `[Skill: render-3d-router → <leaf>]`

MCP first. Do not invent a Meshy/Blender pipeline when Higgsfield `generate_3d` is live.

## Route

| Intent | Leaf | How |
|--------|------|-----|
| Photo / concept art → textured GLB (product, character, prop) | **Higgsfield** `generate_3d` | `models_explore(type:'3d')` then `generate_3d`. Local file → `media_upload_widget`. URL → `media_import_url`. Preflight `get_cost:true`. |
| 2–4 views of same object | Higgsfield `multi_image_to_3d` | Better geometry than single view |
| Rig / animate existing GLB | Higgsfield `3d_rigging` + `animation_actions` | Pass prior job_id or https GLB |
| Game asset / AR via fal.ai (no Higgsfield) | `fal-3d` | fal Meshy / Trellis-class endpoints |
| Mechanical / printable / exact dims (gear, bracket, case) | `cad-render` | build123d + viewer `:3123` |
| iPhone/Mac mock with real UI in “screens” | `mockup-device-3d` | HTML/CSS 3D, not a mesh |
| Interactive 3D character roster site | `fal-regenerate-3d` (vendor) | Niche; only if they want that experience |
| Blender turntable / product film | Optional [kevinbadi/blender-skills](https://github.com/kevinbadi/blender-skills) | Needs Blender MCP + Meshy key — do not install silently |

## Higgsfield 3D (default for organic / product mesh)

1. `models_explore` with `type:'3d'` (or `action:'recommend'`).
2. Image-only models ignore text prompts except `sam_3_3d` (object disambiguation). To change clothes/props: `generate_image` first, then convert.
3. `generate_3d` with `model` id + `medias[{value, role}]`.
4. Poll job if pending. Deliver GLB URL / reveal generation.

Manifest: `~/skills/RENDER_3D.md`

## Do not

- Use `cad-render` for characters or photogrammetry.
- Pass raw https URLs in Higgsfield `medias[].value`.
- Promise Blender Cycles photoreal unless Blender MCP is connected.
