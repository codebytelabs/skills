# OpenArt models (MCP)

**Always refresh** with `openart_model_list`. This snapshot is a routing aid (session 2026-09-06).

Use **id**, never displayName, in generate calls.

## Image

| id | Display | Pick when |
|----|---------|-----------|
| `nano-banana-2-lite` | Nano Banana 2 Lite | Fast / cheap 1K |
| `nano-banana-2` | Nano Banana 2 | 4K detail, up to 14 refs |
| `nano-banana-pro` | Nano Banana Pro | In-image text, multi-subject |
| `gpt-image-2` | GPT Image 2 | Fashion / luxury / UI / multilingual layouts |
| `byte-plus-seedream-4-5` | Seedream 4.5 | Anime / 2D / posters |
| `byte-plus-seedream-5-lite` | Seedream 5 Lite | Stylized on a budget |
| `byte-plus-seedream-5-pro` | Seedream 5 Pro | Flagship stylized; `resolution: "2K"` costs more |
| `wan2-7-image` | Wan 2.7 Image | Faces + in-image text, up to 4K |
| `grok-imagine-image-2` | Grok Imagine Image 2.0 | Edit existing picture (region, bg remove, smart resize) |
| `kling-3-omni` | Kling 3 Omni | Also does video; 4K stills |

Modes: `text2image` | `image2image`.

## Video

| id | Display | Pick when |
|----|---------|-----------|
| `grok-imagine-1-5` | Grok Imagine 1.5 | Fast photo-animate, 1080p + audio |
| `gemini-omni-flash` | Gemini Omni Flash | Cinematic + native audio |
| `gemini-omni-1-1-flash` | Gemini Omni 1.1 Flash | 4K, start/end frame, **video** refs |
| `veo3-1` | Veo 3.1 | 4K 4/6/8s; `mode` form field lite/fast/normal |
| `kling-3-omni` | Kling 3 Omni | 4K, elements, start/end |
| `kling-v3` | Kling 3.0 | Plain t2v/i2v, no elements |
| `byte-plus-seedance-2-mini` | Seedance 2.0 Mini | Light Seedance |
| `byte-plus-seedance-2-fast` | Seedance 2.0 Fast | Default spoken/lip-sync clip |
| `byte-plus-seedance-2` | Seedance 2.0 | Hero realism + voice |
| `byte-plus-seedance-2-5` | Seedance 2.5 | ≤30s, huge ref budget, 1080p |
| `wan2-7` | Wan 2.7 | Stable i2v / camera |
| `wan3-0` | Wan 3.0 | Native 30s; params `mode` standard/prime |
| `minimax-h3` | MiniMax H3 | Native 2K short clips |
| `fal-h3-max` / `fal-h3-max-turbo` | H3 Max | Cheap POC |
| `pixverseV6` | PixVerse V6 | 3D-anime motion, cost |

Modes: `text2video` | `image2video` (literal first frame) | `element2video` (identity refs; prefer when unsure).

## Smart Shot

| id | Modes |
|----|--------|
| `smart-shot` | `preview-shot-plan` (image) · `generate-shot-video` (video) |

Not on MCP: Character Builder, 3D World.
