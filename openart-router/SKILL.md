---
name: openart-router
description: >-
  Master router for OpenArt MCP image and video generation. Use when the user
  names OpenArt, or for stills/clips using their OpenArt subscription (Seedream,
  Nano Banana, GPT Image, Kling, Seedance, Veo, Wan, Grok Imagine, Smart Shot).
  Not for Higgsfield-only features (Soul ID, generate_3d, marketing studio,
  shorts studio). Triggers: openart, /openart, nano banana, seedream, seedance,
  generate image, generate video, AI image, AI video.
od.mode: utility
od.category: image-generation
triggers: openart, /openart, nano banana, seedream, seedance, kling omni, gpt image 2, smart shot, generate image, generate video
---

# OpenArt Router

Announce: `[Skill: openart-router → <model>]`

Namespace: `user-openart`. Server already in `~/.cursor/mcp.json` (`https://mcp.openart.ai/mcp`). Credits = same pool as openart.ai. **No API key** — OAuth.

Live catalog: always call `openart_model_list` before picking a model (list changes). Snapshot + pick table: [references/models.md](references/models.md). Tools: [references/mcp-quickref.md](references/mcp-quickref.md).

## vs Higgsfield

| Need | Use |
|------|-----|
| Stills, posters, ads-with-text, image2image, most clips | **This skill** (paid OpenArt sub) |
| Shot plan / storyboard sheet from a scene | OpenArt **Smart Shot** |
| Soul identity, Higgsfield Skills/UGC presets, `generate_3d`, marketing studio, lipsync/dubbing MCP, shorts studio, video_analysis | **`higgsfield-router`** |
| User names a vendor | That vendor |
| Unsure + generic “make an image/video” | **OpenArt first** |

Film craft (`film-director`, `film-cinematographer`, `film-prompt-engineer`) still applies. Only the **generate** step switches MCP.

## Mandatory generate loop

1. Optional: `openart_account_get` if credits/plan matter. Preflight hero jobs with `openart_model_cost({ model, mode, params })`.
2. `openart_model_list` — pick **id** (not displayName) + **mode**.
3. `openart_model_form_get(model, mode)` — fill `params` to that schema only.
4. Expand the user’s brief into a full prompt unless they said verbatim.
5. References: widget host → `openart_upload_pick`. Cursor/CLI with a local path → `openart_upload_sign` then PUT bytes, then pass the returned reference into the form field. Reuse library → `openart_creation_list` / `openart_upload_list`.
6. `openart_generate_image` or `openart_generate_video` with `model`, `mode`, `params`. Optional `projectId` from `openart_project_list` (`canGenerate: true`).
7. **Cursor / ChatGPT:** generate tools mount a self-polling card. Do **not** call `openart_creation_get`, `_show`, or `_wait` right after generate. Tell the user it is running and stop.
8. **Cline / CLI / no card:** `openart_creation_wait(historyId)`. If `STILL_RUNNING`, wait `pollAfterSeconds` and call wait again (video often needs more than one window).

## Mode rules (video)

- `image2video` = that picture **is** frame 1 (same framing). Animate-this-photo only.
- `element2video` = those images are **identity refs**; new scene/background. When unsure, pick **element2video**.
- `text2video` = no image.

## Smart Shot

- Explore staging: `smart-shot` + `preview-shot-plan` (`sceneDescription`, optional URL strings in `characterReferenceImageUrls` / `environmentReferenceImageUrl` — **not** visualReference objects).
- Commit: `generate-shot-video` (plan + video; costs both). Prefer preview first.

Not on MCP yet: Character Builder, 3D World (per OpenArt FAQ).

## Defaults (Starter-friendly)

| Job | Start with |
|-----|------------|
| Fast cheap still | `nano-banana-2-lite` text2image |
| Hero still / in-image text | `nano-banana-pro` or `gpt-image-2` |
| Anime / poster layout | `byte-plus-seedream-5-lite` then 5-pro |
| Animate a photo | `grok-imagine-1-5` image2video |
| Spoken / lip-sync clip | `byte-plus-seedance-2-fast` (audio element) or Seedance 2.5 for ≤30s |
| Shot planning | `smart-shot` |

Quote `openart_model_cost` config when stating a price. Example measured this session: Nano Banana 2 Lite 1×1:1 still = **15 credits**; Seedance 2.0 Fast 5s 720p + audio = **350 credits**.

## After generate

QC stills/clips with `film-video-critic` when it is a hero. Brand boards still go through `brandkit` / `logo-creator` — OpenArt is the generator, not the identity system.
