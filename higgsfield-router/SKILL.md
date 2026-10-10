---
name: higgsfield-router
description: >-
  Master router for Higgsfield MCP image, video, and audio generation. Classifies
  creative task, calls models_explore when needed, routes to film-production
  skills, executes generate_* tools. Use for AI image gen, video gen, Soul
  characters, ads, shorts, lip sync, Higgsfield, Seedance, Kling, Veo, or any
  /higgsfield /director /cinematographer workflow.
od.mode: utility
od.category: video-generation
triggers: higgsfield, generate image, generate video, ai video, ai film, seedance, kling video, soul character
---

# Higgsfield Router

> **Read this first** for Higgsfield image/video/audio. For generic stills/clips on the OpenArt subscription, use `openart-router` instead (`OPENART.md`).

## Workflow (mandatory)

1. **Classify** — image | video | audio | character | ad workflow | analysis | edit.
2. **MCP** — Higgsfield tools available? Use them. See [mcp-quickref.md](references/mcp-quickref.md).
3. **Route** — consult `~/skills/FILM_SKILLS.md` → read 1–2 specialist `SKILL.md` files.
4. **Announce** — `[Higgsfield: specialist + model tier]`
5. **Preflight** — `get_cost: true` before expensive hero gens; run `film-credit-optimizer` on multi-shot projects.
6. **Generate** — `generate_image` / `generate_video` / `generate_audio`; poll job status if pending.
7. **QC** — `film-video-critic` on hero outputs; `film-continuity` before batch gen.

---

## Task → skill matrix

| User intent | Primary skill | MCP tools |
|-------------|---------------|-----------|
| New project from scratch | `film-producer` → `film-director` | `models_explore` |
| "Make me a 30s commercial" | `film-director` → `film-storyboard` | `get_workflow_instructions` |
| Single shot / still | `film-cinematographer` → `film-prompt-engineer` | `generate_image` or `generate_video` |
| "Use @CharacterName" | `film-character-bible` | `show_characters`, `soul_id` in params |
| Product / UGC ad | `film-ad-creator` | `marketing_studio_*`, workflows |
| YouTube / retention edit | `film-youtube-director` | `shorts_studio_*`, `virality_predictor` |
| Lip sync / dub | `film-lipsync` | `dubbing`, `generate_video` + audio medias |
| Critique bad output | `film-video-critic` | optional regen via `generate_*` |
| Clone style from reference video | `film-reverse-engineer` | `video_analysis_create` |
| Image → GLB / 3D mesh | `render-3d-router` | `generate_3d`, `models_explore(type:'3d')` |
| 20 variants / batch | `film-batch-generator` | multiple `generate_*` with plan |
| Credit savings | `film-credit-optimizer` | turbo first, hero last |

---

## New project pipeline (default)

When scope is unclear or multi-shot:

```
/producer  → brief + bibles + generation plan (write to projects/<slug>/)
/director  → story + beats + emotion curve
/storyboard → shot panels
/continuity → pre-flight check
/cinematographer + /prompt-engineer → per-shot prompts
/credit-optimizer → model per shot
→ Higgsfield generate_* 
/video-critic → QC hero shots
```

Skip gears user already completed. Small single-image request → cinematographer + prompt-engineer only.

---

## Media rules (Higgsfield MCP)

- **Local files in Cursor:** `media_upload_widget` immediately — never ask user to attach in chat.
- **URLs:** `media_import_url` → use returned `media_id` in `medias[].value`.
- **Unsure model:** `models_explore(action:'recommend')` with goal + inputs.
- **Templated video** (explainer, ad, UGC, podcast): `get_workflow_instructions` catalog first.
- **recovery_tool in response:** call it immediately.

---

## Project files

Default workspace: `~/AIGenerated-Image-FilmMaking-Workflows/projects/<slug>/`

`film-asset-manager` owns folder structure and naming. Write briefs and bibles to disk so downstream skills share one source of truth.

---

## Related docs

- User guide: `~/AIGenerated-Image-FilmMaking-Workflows/Docs/Complete_AI_Filmmaking_Guide_Higgsfield_MCP.md`
- Manifest: `~/skills/FILM_SKILLS.md`
