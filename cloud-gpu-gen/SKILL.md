---
name: cloud-gpu-gen
description: Master end-to-end cloud GPU generation orchestrator (zero local GPU load, pay-per-use only). Automatically chains /photoshoot (multi-shot character/lookbook series), Civitai model/LoRA/trigger-word resolution, prompt adaptation, reference images, Civitai Orchestration (Buzz-metered, 100k+ checkpoints/LoRAs, zero infra), and RunPod Serverless ComfyUI (scale-to-zero, per-second GPU billing, custom nodes/Network Volumes) with mandatory pre-run pricing and post-run $0/hr burn audits. Use whenever generating images/video/music on cloud GPUs, using RunPod or Civitai, deploying remote ComfyUI/Stable Diffusion, specifying checkpoints/LoRAs/reference photos, or combining /cloud-gpu-gen with /photoshoot.
argument-hint: "[brief, model/LoRA, ref image, settings, or 'audit']"
od:
  mode: utility
  category: image-generation
---

# `/cloud-gpu-gen` — Unified Cloud Generation Orchestrator

**One skill to rule them all** for zero-local-GPU, pay-per-use generation across **Civitai** and **RunPod**, automatically composing `/photoshoot` (consistent character series), model/LoRA resolution, prompt engineering, workflow patching, and burn-rate auditing.

---

## 1. Local vs Cloud Architecture (How It Actually Works)

| Layer | Where It Runs | What Happens | Local GPU/Disk Impact |
|---|---|---|---|
| **Orchestrator & Prompt Planner** | **Your Mac (local)** | `photoshoot.py` (stdlib text prompts, seeds, aspect ratios, motion cues), `cloud_orchestrator.py`, `civitai` CLI, `runpodctl`, `runpod_comfy.py` | **0% GPU, 0 GB model weights**, tiny HTTP/JSON calls |
| **Model Weights & Inference** | **Cloud (Civitai or RunPod)** | 100% of ComfyUI, Stable Diffusion, Flux, checkpoints, LoRAs, ControlNets, VAE, and CUDA/GPU compute | **Zero local heat/VRAM** |
| **Outputs** | **Downloaded to Mac** | Final PNG/JPG/MP4 files saved locally into `--out-dir` / `--out` | Only final image/video files |

---

## 2. Automatic Orchestration Pipeline (When User Invokes `/cloud-gpu-gen` + `/photoshoot` + Models/LoRAs/Refs)

When a user gives a high-level request like:
> *"/cloud-gpu-gen with /photoshoot — use Juggernaut XL + film grain LoRA at 0.7, ref photo `./me.jpg`, 4 lookbook shots in a Paris cafe, Kodak Portra, 2:3"*

Execute these **6 stages end-to-end** automatically:

### Stage 1 — Resolve Models, LoRAs, Ecosystem & Trigger Words
Read [references/photorealism-and-refs.md](references/photorealism-and-refs.md) for the live-verified photorealism checkpoint/LoRA catalog (`ZImageTurbo`, `Flux1` + `UltraReal Fine-Tune` + `Realistic Skin Texture`, `Krea2`, `Qwen`, `Flux1Kontext`, `SDXL`), Flux `guidance: 2.0–2.3` / `dpmpp_2m+beta` settings, SDXL ≤70-token rule, and reference-image workflows. Never guess version IDs or trigger words. Resolve live against Civitai's catalog:
```bash
python3 ~/skills/cloud-gpu-gen/scripts/cloud_orchestrator.py resolve \
  --checkpoint "Juggernaut XL" --lora "film grain:0.7"
# Or direct CLI:
civitai models search --query "Juggernaut XL" --type Checkpoint --limit 5 --json
civitai models get <model-id> --json           # list version IDs + trainedWords
civitai model-versions get <version-id> --json # exact baseModel + trainedWords
```
Extract: `version_id`, `base_model` → `ecosystem` (`SD1`, `SDXL`, `Pony`, `Illustrious`, `Flux1`, `Flux1Schnell`, `Flux1Kontext`, `Qwen`), and `trainedWords` (trigger words).

### Stage 2 — Pick the Optimal Cloud Backend
| Requirement | Pick Backend | Why |
|---|---|---|
| Any Civitai Checkpoint + LoRAs, Flux, SDXL, SD1, Pony, Illustrious, Flux1Kontext (reference image), Kling/Veo/Seedance video, Ace music | **Civitai (`civitai` CLI / Orchestration)** | Zero servers, zero cold start, 100k+ models live, pay exact Buzz per job (`1` Buzz SD1, `4` Buzz SDXL, `8` Buzz Flux). |
| Custom ComfyUI node graph, private/unlisted models, IP-Adapter/PuLID/ControlNet pipelines, LoRA training datasets, or using RunPod credits | **RunPod Serverless ComfyUI (`worker-comfyui`)** | Full ComfyUI API graph, per-second billing only during cold start + exec + 1–5s idle timeout, `$0/hr` when scaled down. |
| Interactive ComfyUI node graph building or populating a Network Volume | **RunPod Pod (temporary)** | Rent GPU/CPU pod only while editing/downloading, then **TERMINATE** immediately. |

### Stage 3 — Generate & Adapt Prompts (Auto-Chain `/photoshoot` When Multi-Shot)
- For multi-shot consistent character / lookbook / editorial / headshot series, invoke **`~/skills/photoshoot/scripts/photoshoot.py`** (or `cloud_orchestrator.py photoshoot-run` which chains it automatically):
  - Keeps character identity, wardrobe packs (`streetwear_y2k`, `maenner`, `vintage`, `evening_couture`, `gothic_editorial`, `kawaii`, `uniformen`, `aerobic_80er`), Kronecker seeds, and framing-coupled shortening.
- **Adapt prompts to the chosen model architecture:**
  - **Flux (`Flux1`, `Flux1Schnell`, `Flux1Kontext`, `flux1-dev-fp8`):** Keep natural-language sentences from `photoshoot.py`; CFG `1.0` + `FluxGuidance 3.5`; empty negative prompt.
  - **SDXL / SD1.5 / Pony / Illustrious:** Prepend resolved LoRA/checkpoint `trainedWords` (trigger words), add style/quality tags if needed, and supply a concise `--negative-prompt`.
  - **Reference images (`--image`):**
    - On **Civitai**: pass `--image ./ref.png --ecosystem Flux1Kontext` (or compatible i2i ecosystem; `civitai` uploads the local file automatically).
    - On **RunPod**: pass `--image ref.png` to `runpod_comfy.py run` (base64-uploads into `input.images` so ComfyUI `LoadImage` reads `"ref.png"`).

### Stage 4 — Mandatory Pre-Spend Price Gate (Price First, Always)
- **Civitai:** Run `--dry-run` (spends **0 Buzz**):
  ```bash
  civitai buzz
  civitai generate "<prompt>" --ecosystem SDXL --checkpoint <ver-id> --lora <ver-id>:0.7 --dry-run
  # Or price an entire /photoshoot series:
  python3 ~/skills/cloud-gpu-gen/scripts/cloud_orchestrator.py photoshoot-run \
    --brief "..." --recipe Lookbook --photos 4 --provider civitai --checkpoint "Juggernaut XL" --dry-run
  ```
- **RunPod:** Check live GPU rate + balance (`runpod_comfy.py balance`, `runpodctl gpu list`), estimate `GPU $/sec × (cold_start_s + exec_s + idle_timeout_s)`.
- If total cost is non-trivial or user hasn't explicitly authorized spend, show the estimate and confirm before submitting.

### Stage 5 — Execute & Download
- **Single Civitai image / video / music:**
  ```bash
  civitai generate "<prompt>" --ecosystem SDXL --checkpoint <ver-id> --lora <ver-id>:0.8 \
    --aspect-ratio 2:3 --buzz-type blue --max-cost 10 --yes --out-dir ./out
  # With reference image (image-to-image / character edit):
  civitai generate "<edit prompt>" --ecosystem Flux1Kontext --image ./ref.png --yes --out-dir ./out
  # Custom steps/seed/cfgScale/sampler via raw graph:
  civitai generate "<prompt>" --ecosystem SDXL --print-input > graph.json
  jq '.steps = 25 | .seed = 42 | .cfgScale = 5.5' graph.json | civitai generate --input - --yes --out-dir ./out
  ```
- **Single RunPod Serverless ComfyUI job:**
  ```bash
  # Deployed pay-per-use FLUX.1-dev-fp8 endpoint: 5mw3am4ua695k0 (workersMin=0, idleTimeout=1s)
  python3 ~/skills/cloud-gpu-gen/scripts/runpod_comfy.py --endpoint 5mw3am4ua695k0 run workflow_api.json \
    --set 6.inputs.text='"a cinematic portrait..."' --set 31.inputs.seed=42 --set 31.inputs.steps=20 \
    --image ./ref.png --out ./runpod-out
  ```
- **Full `/photoshoot` + Cloud Orchestrator (one command end-to-end):**
  ```bash
  # On Civitai:
  python3 ~/skills/cloud-gpu-gen/scripts/cloud_orchestrator.py photoshoot-run \
    --brief "woman in her early 30s in a Paris cafe, Kodak Portra" --recipe Lookbook --photos 4 \
    --provider civitai --checkpoint "Juggernaut XL" --lora "detail tweaker:0.6" --buzz-type blue --out ./paris-shoot

  # On RunPod Serverless:
  python3 ~/skills/cloud-gpu-gen/scripts/cloud_orchestrator.py photoshoot-run \
    --brief "streetwear fashion shoot at night" --pack streetwear_y2k --photos 4 \
    --provider runpod --endpoint 5mw3am4ua695k0 --workflow workflow_api.json \
    --prompt-node 6 --seed-node 31 --size-node 27 --out ./tokyo-shoot
  ```

### Stage 6 — Post-Run Cost & Zero-Burn Audit (Mandatory!)
Always prove exact cost spent and confirm **nothing is left burning**:
```bash
# Civitai exact remaining Buzz:
civitai buzz
# RunPod exact balance + full resource burn audit (exits 2 if ANY pod/worker/min>0 is active!):
python3 ~/skills/cloud-gpu-gen/scripts/runpod_comfy.py audit
```

---

## 3. Using Any Custom Models, LoRAs & Custom Nodes on RunPod Serverless

The default Hub ComfyUI endpoint (`cm862p99s000008ilegk86af6`, e.g. `5mw3am4ua695k0`) ONLY has `flux1-dev-fp8.safetensors` baked in. To run **any checkpoint, LoRA, ControlNet, or custom node** on RunPod Serverless at `$0/hr` idle:

### Option A — Pre-baked Official `worker-comfyui` Images (Fastest, $0 storage fee)
Deploy a Serverless endpoint from Docker Hub image (`runpod/worker-comfyui:<ver>-sdxl`, `-flux1-schnell`, `-flux1-dev`, `-sd3`, `-base`), or build a custom Dockerfile starting from `-base` via **ComfyUI-to-API** (`https://docs.runpod.io/community-solutions/comfyui-to-api/overview`).

### Option B — RunPod Network Volume (Swap ANY Models/LoRAs Anytime!)
1. Create a Network Volume (`$0.07/GB/month`, e.g. 50 GB = `$3.50/mo`) in a datacenter with `ADA_24` / `RTX 4090` / `A40` stock:
   ```bash
   runpodctl network-volume create --name comfy-models --size 50 --data-center-id US-TX-3
   ```
2. Spin up a tiny temporary CPU/cheap GPU Pod attached to that volume, download any Civitai checkpoints/LoRAs straight into ComfyUI layout, then **TERMINATE the Pod**:
   ```bash
   # Inside the temporary pod:
   civitai download <checkpoint-version-id> --layout comfyui --root /runpod-volume
   civitai download <lora-version-id>       --layout comfyui --root /runpod-volume
   # Then exit and terminate pod:
   runpodctl pod delete <pod-id>
   ```
3. Attach the Network Volume (`--network-volume-id <vol-id>`) to a Serverless endpoint (`--workers-min 0 --idle-timeout 1 --flash-boot`). Workers mount it at `/runpod-volume` (zero download time during cold start!). Pass any filename via `--set 30.inputs.ckpt_name="my_model.safetensors"` or LoRA node `--set 12.inputs.lora_name="my_lora.safetensors"`.

---

## 4. Billing & Safety Guardrails (Never Burn Credits)

- **RunPod Serverless (`$0/hr` idle):** Always set `--workers-min 0`, `--workers-max 1` (or `2`), `--idle-timeout 1` (or `5`), `--flash-boot`, `--execution-timeout 300`. Billed per second ONLY for `cold_start + execution + idle_timeout`. Never download models inside the handler at cold start (that download time is billed).
- **RunPod Pods:** Billed per second while running; **stopped Pods STILL bill volume disk at `$0.20/GB/mo`**. Always **terminate (`runpodctl pod delete`)** when done — keep persistent models on a Network Volume (`$0.07/GB/mo`), not on Pod disk.
- **Delete unused Serverless endpoints (optional):** `runpodctl serverless delete <endpoint-id>` (even kept at `workersMin=0` costs `$0/hr`, deleting keeps the account tidy).
- **Civitai Buzz:** `--dry-run` is free; `--max-cost N` aborts locally if estimate exceeds `N`; `--buzz-type blue` spends free Blue Buzz first before Yellow Buzz.
- **Auth & Secrets:** RunPod key lives in `~/.runpod/config.toml` (`rp login`, `-rw-------`) or `RUNPOD_API_KEY`; Civitai OAuth token lives in `~/Library/Application Support/civitai/config.yaml` (`civitai login --scopes generate`) or `CIVITAI_TOKEN`. Never echo tokens or paste into git/chat.
- **MCP Servers Configured:** `runpod` (`https://mcp.runpod.io/`), `runpod-docs` (`https://docs.runpod.io/mcp`), `civitai` (`https://mcp.civitai.com/mcp`), `civitai-orchestration` (`https://orchestration.civitai.com/mcp/v2`).
