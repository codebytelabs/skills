# OpenArt MCP quickref

Server URL: `https://mcp.openart.ai/mcp`  
Cursor namespace: `user-openart`  
Docs: https://openart.ai/mcp/

Authenticate via OAuth (Connect in Settings → MCP). No API key.

## Tools

| Tool | When |
|------|------|
| `openart_account_get` | Plan / credits |
| `openart_project_list` / `_create` | Target `projectId` (`canGenerate`) |
| `openart_model_list` | Pick model **id** + mode |
| `openart_model_form_get` | Params schema for that pair |
| `openart_model_cost` | Credits; no args = catalog cheapest-first |
| `openart_generate_image` | Image modes |
| `openart_generate_video` | Video modes |
| `openart_upload_pick` | Widget hosts — user picks files |
| `openart_upload_sign` | CLI/Cursor with local bytes → PUT to `signURL` |
| `openart_upload_list` / `_metadata_get` | Library refs / strict dimension models |
| `openart_creation_list` | History (one call, all media types) |
| `openart_creation_show` | Re-open a card (not after generate) |
| `openart_creation_get` | Text status only |
| `openart_creation_wait` | Headless poll until COMPLETED / STILL_RUNNING |

## Generate params

Always: `{ model, mode, params }` matching `openart_model_form_get`. Example stills form (`nano-banana-2` / `text2image`): `prompt` (required), `imageCount` 1–8, `aspectRatio`, `resolution` 1K/2K/4K, `autoEnhancePrompt`.

Smart Shot preview: `sceneDescription`; refs as **plain URL strings**, not visualReference objects.

## Host behavior

- **Cursor with result card:** generate → stop. Card polls itself.
- **No card:** `openart_creation_wait`. Retry on STILL_RUNNING.

CLI (optional, not required for MCP): https://github.com/OpenArt-AI/cli — `openart login` then `openart generate image "…" --model nano-banana-2`.
