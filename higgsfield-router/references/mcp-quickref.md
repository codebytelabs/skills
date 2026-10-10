# Higgsfield MCP quick reference

Server: `higgsfield` (plugin). Read tool schemas before calling.

## Generation (core)

| Tool | Use |
|------|-----|
| `generate_image` | Images — Soul 2, marketing_studio_image, nano_banana_pro, etc. |
| `generate_video` | Video — seedance_2_0, kling3_0, kling3_0_turbo, veo, marketing_studio_video |
| `generate_audio` | Music, SFX, voiceover beds |
| `generate_3d` | Image → GLB mesh |

## Model selection

| Tool | Use |
|------|-----|
| `models_explore` | `action:'recommend'` with user goal before first generate |
| `get_cost: true` | Preflight credits on `generate_*` params — no job submitted |

## Media I/O

| Tool | Use |
|------|-----|
| `media_upload_widget` | **Cursor Apps UI** — local photo/video/audio (do not ask chat attach) |
| `media_import_url` | Web URL → `media_id` (never pass raw URLs in `medias[].value`) |
| `media_upload` + `media_confirm` | Bytes available in code env only |

## Characters & elements

| Tool | Use |
|------|-----|
| `show_characters` | List / train Soul characters (`action:'train'` when user has 5–20 refs) |
| `show_reference_elements` | Elements library for scene consistency |

## Workflows (templated video)

| Tool | Use |
|------|-----|
| `get_workflow_instructions` | No arg = catalog; with name = load workflow |
| `get_workflow_bundle_file` | Template/script when workflow requires it |
| `explainer_video` | Narrated explainers |
| `shorts_studio_create` | Short-form reels |

## Post / analysis

| Tool | Use |
|------|-----|
| `video_analysis_create` + `video_analysis_status` | Reverse-engineer style from video |
| `virality_predictor` | Hook / retention / engagement prediction |
| `upscale_image` / `upscale_video` | 2K/4K enhance |
| `outpaint_image` | Expand canvas |
| `reframe` | Change video aspect ratio |
| `remove_background` | Cutout |
| `motion_control` | Motion transfer / puppeteer |
| `dubbing` / `voice_change` | Audio swap |

## Billing

| Tool | Use |
|------|-----|
| `balance` | Credit check |
| `show_plans_and_credits` | Recovery when `recovery_tool` returned — call immediately |

## Defaults (from tool descriptions)

**Image:** `soul_2`+`soul_id` trained character; `soul_cast` text-only avatar; `marketing_studio_image` ads/product; portraits → `soul_2`.

**Video:** Identity shots → `seedance_2_0`; multi-shot/audio → `kling3_0`; fast draft → `kling3_0_turbo`; ads → `marketing_studio_video`.

## Recovery rule

If any `generate_*` returns `recovery_tool`, call it **immediately** — do not explain first.
