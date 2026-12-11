# Photorealism Models, Settings & Reference-Image Guide (Civitai + RunPod)

> Empirical guide for avoiding "waxy/plastic AI look" and locking character identity with reference photos across Civitai and RunPod Serverless ComfyUI.

---

## 1. Common Pitfalls That Produce Below-Average Images

1. **Vanilla `flux1-dev-fp8` at `FluxGuidance 3.5` + 20 steps `euler/simple`:** Produces plastic skin and "Flux chin".
   - **Fix:** Lower `FluxGuidance` to **`2.0–2.3`**, increase `steps` to **`28–32`**, switch sampler/scheduler to **`dpmpp_2m` + `beta`** (or `deis` + `beta`), and pair with a realism checkpoint/LoRA (`UltraReal Fine-Tune`, `XLabs Flux Realism`, `Realistic Skin Texture`).
2. **Long 120–150 word prompts on SDXL:** SDXL's CLIP encoder truncates/dilutes after ~75 tokens.
   - **Fix:** Keep SDXL prompts crisp (**≤70 tokens**), always add a realism/skin LoRA + `--negative-prompt "plastic skin, airbrushed, cgi, 3d render, smooth skin, waxy"`. Use full long natural-language `photoshoot.py` prompts on **Krea 2**, **Flux**, **Z-Image Turbo**, or **Qwen**.
3. **No second pass:** Base 1-pass generations soften eyes/pores at full-body framing.
   - **Fix:** Use `image/imageFaceFix` / `image/imageUpscaler` on Civitai, or **FaceDetailer + 4x-UltraSharp / Latent Hires Fix** (`denoise 0.30–0.40`) in ComfyUI on RunPod.

---

## 2. Live-Verified Civitai Photorealism Catalog

| Ecosystem (`--ecosystem`) | Approx. Buzz | Top Checkpoints (Version ID) | Recommended Realism LoRAs (Version ID & Triggers) | Best For |
|---|---|---|---|---|
| `ZImageTurbo` | **8** | `Zenith [Z-Image Turbo] [Photorealistic]` (`3508657`), `Moody Pro Mix` (`3161628`), `Z Image Turbo` (`2442439`) | Usually none needed | Best photoreal quality-per-Buzz, fast 8-step |
| `Flux1` | **10** | `UltraReal Fine-Tune` (`1413133`), `Fluxed Up` (`3273057`), `FLUX Dev` (`691639`) | `Realistic Skin Texture` (`1081450`, triggers: `skin texture style, realism`), `XLabs Flux Realism` (`706528`), `Detailed Perfection` (`931225`) | Natural pores, complex natural-language prompts |
| `Krea2` | **45** | Native `krea2/raw` / `krea2/turbo` | Built-in | Native target of `photoshoot.py` prompts |
| `Qwen` | **23** | `Qwen-Image-2512` (`2552908`), `Jib Mix Qwen` (`2753478`) | — | High prompt adherence + instruction editing |
| `SDXL` | **4–5** | `epiCRealism XL` (`2514955`), `RealVisXL V5.0` (`789646`), `CyberRealistic XL` (`2840768`), `Juggernaut XL` (`1759168`) | `Realistic Skin Texture XL` (`707763`), `Skin Realism` (`340833`), `Realism Lora By Stable Yogi` (`1236430`) | Cheapest customizable photoreal (keep prompts ≤70 tokens + negative prompt) |
| `Seedream` | **53** | `seedream/v4.5`, `seedream/v5.5` | N/A | Editorial polish + multi-ref |
| `OpenAI` | **69** | `gpt-image-2.5-sunburst` | N/A | Instruction following + editing |
| `NanoBanana` | **160** | `google/nano-banana-3` | N/A | Native Nano Banana 3 via Civitai |

### Tuning Steps, CFG & Sampler on Civitai CLI
Default `civitai generate` flags don't expose `steps`/`cfgScale`/`seed`; use `--print-input` + `--input -`:
```bash
civitai generate "<prompt>" --ecosystem SDXL --checkpoint 2514955 --lora 707763:0.6 \
  --negative-prompt "plastic skin, airbrushed, cgi, 3d render, waxy" --print-input > graph.json
jq '.steps = 30 | .cfgScale = 4.5 | .seed = 777' graph.json | civitai generate --input - --yes --out-dir ./out
```

---

## 3. Reference-Image Generation (Identity Lock)

### On Civitai (`--image ./ref.jpg`, repeatable)
Always specify `--ecosystem` alongside `--image` (without `--ecosystem`, the server won't promote to image-edit mode):

| Ecosystem | Cost | Notes |
|---|---|---|
| `Qwen` (`qwen/20b/editImage`) | **23 Buzz** | Cheapest strong instruction-based reference-photo editing; preserves grain & lighting |
| `Flux1Kontext` | **45 Buzz** | Strong character & lighting preservation across new scenes/outfits |
| `Krea2` (`krea2/edit/editImage`) | **45 Buzz** | Photorealistic editorial editing aligned with `photoshoot.py` |
| `Seedream` (`v4.5` / `v5.5`) | **53 Buzz** | Strong multi-reference editorial consistency |
| `OpenAI` (`gpt-image-2.5-sunburst/editImage`) | **69 Buzz** | ChatGPT image editing |
| `NanoBanana` (`google/nano-banana-3`) | **160 Buzz** | Nano Banana 3 via Civitai |

```bash
civitai generate "Keep the exact character from the reference photo. Place her in a sunlit Paris cafe wearing a cream wool coat, candid 85mm Kodak Portra photo, natural skin texture." \
  --ecosystem Flux1Kontext --image ./ref1.jpg --aspect-ratio 2:3 --dry-run
```

### On RunPod Serverless ComfyUI
Pass `--image ./ref1.jpg` to `runpod_comfy.py run` (uploads into `worker-comfyui`'s `input.images` so ComfyUI `LoadImage` reads `"ref1.jpg"`):
1. **Flux.1-Kontext / Qwen-Image-Edit workflow:** Native instruction-based reference editing in ComfyUI.
2. **PuLID for Flux (`ComfyUI-PuLID-Flux`):** Best zero-shot face-identity injection for Flux — feeds 1–3 reference portraits into `ApplyPulidFlux` while preserving UltraReal/Flux skin texture.
3. **Custom Character LoRA (for 40+ consistent `/photoshoot` shots):** Train once from 15–20 reference images of an original/authorized character, store `.safetensors` on a RunPod Network Volume (`/runpod-volume/models/loras/`), and load at `0.7–0.9` weight in every Serverless job (`$0/hr` idle).

---

## 4. Safety & Consent
- Only use reference photos of **fictional/AI-generated characters** or **consenting adults** for appropriate, non-exploitative imagery. Never generate sexually suggestive, revealing, or non-consensual imagery of real people from their photos.
