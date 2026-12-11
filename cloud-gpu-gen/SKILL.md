---
name: cloud-gpu-gen
description: Generate images/video on cloud GPUs instead of the local machine, billed only for usage. RunPod Serverless ComfyUI (scale-to-zero, per-second billing), RunPod Pods (stop/terminate discipline), and Civitai Orchestration (Buzz-metered, no infra). Use for "generate on the cloud", "RunPod", "deploy ComfyUI/Stable Diffusion remotely", "Civitai generate", "don't use my local GPU", "how much will this cost", or running Civitai-hosted checkpoints/LoRAs remotely.
od:
  mode: utility
  category: image-generation
---

# cloud-gpu-gen — pay-per-use generation (RunPod + Civitai)

## Pick the path

| Need | Use | Billing |
|---|---|---|
| Any ComfyUI workflow / your own checkpoints+LoRAs, bursty use | **RunPod Serverless** (`runpod/worker-comfyui`) | Per second a worker is *running*; scaled-down = free |
| Interactive ComfyUI UI session, experiments | **RunPod Pod** | Per second while running; stopped pod still bills volume disk |
| Civitai checkpoints/LoRAs or hosted engines (Flux, video, etc.), zero infra | **Civitai Orchestration** | Buzz per job; `whatif` prices first |
| Browse/find models, get AIR ids | **Civitai site MCP** (`civitai`) | Free (anonymous reads) |

## MCP servers (already in `mcp_config.json` for Antigravity, Windsurf, Cursor, LM Studio)

| Server | URL | Auth |
|---|---|---|
| `runpod` | `https://mcp.runpod.io/` | OAuth ("Sign in with Runpod"): browser prompt on first use. Local alt: `npx @runpod/mcp-server@latest add --local` with `RUNPOD_API_KEY` |
| `runpod-docs` | `https://docs.runpod.io/mcp` | none |
| `civitai` (site) | `https://mcp.civitai.com/mcp` | Browse tools anonymous; writes need `Authorization: Bearer ${env:CIVITAI_TOKEN}` |
| `civitai-orchestration` (generate) | `https://orchestration.civitai.com/mcp/v2` | Bearer `${env:CIVITAI_TOKEN}` (always) |

One-time: create a key at https://civitai.com/user/account, then
`echo 'export CIVITAI_TOKEN=...' >> ~/.zshenv` and `launchctl setenv CIVITAI_TOKEN ...` (GUI apps don't read shell rc), restart the IDE. Never paste keys into chat or commit them.

Orchestration MCP flow: `find_services` → `get_input_schema(service | resources=[AIR…])` → `run_step(stepType, input)` (**prices only by default**; call again with `whatif:false` to run) → `run_workflow(steps)` to chain.

## RunPod Serverless ComfyUI: cost model (from docs.runpod.io)

- A worker is billed only while **running**: cold start (incl. loading model into VRAM) + execution + **idle-timeout wait**. Scaled-down ("Idle" in console) = not billed.
- Image pull and *cached/baked-in* models happen before billing starts; a model **downloaded in the handler at startup is billed**. So bake models into the image or use a network volume / model caching.
- **Active workers (min) = 0** → no cost when unused. Any min>0 bills 24/7.
- Keep **idle timeout** short (default 5 s; valid 1–3600) and enable **FlashBoot**; set an **execution timeout** to cap runaway jobs; cap **max workers**.
- Network volume: $0.07/GB/mo (<1 TB), mounted at `/runpod-volume`, pins the endpoint to that datacenter. Good for many checkpoints/LoRAs without rebuilding images.
- Prepaid credits; balance 0 stops/terminates resources.

Deploy (any of): Hub listing `runpod-workers/worker-comfyui` (ships FLUX.1-dev-fp8 only) · images `runpod/worker-comfyui:<ver>-base|flux1-schnell|flux1-dev|sdxl|sd3` · custom Dockerfile from `-base` adding nodes/models (see worker-comfyui `docs/customization.md`).

```bash
# runpodctl (docs: runpodctl serverless create) — scale-to-zero endpoint
runpodctl serverless create --name comfy-gen --template-id <TPL> --gpu-id "NVIDIA GeForce RTX 4090" \
  --workers-min 0 --workers-max 2 --idle-timeout 5 --flash-boot true --execution-timeout 600 \
  [--network-volume-id <VOL>]
runpodctl gpu list        # live GPU ids/availability/pricing
```
Or ask the `runpod` MCP to create/inspect endpoints, check spend, and list GPU pricing.

Run a job (export a workflow with ComfyUI "Save (API Format)"; key auto-reads `RUNPOD_API_KEY` or `~/.runpod/config.toml` from `rp login`):
```bash
export RUNPOD_ENDPOINT_ID=...
S=~/skills/cloud-gpu-gen/scripts/runpod_comfy.py
python3 $S health
python3 $S run workflow_api.json --set 6.inputs.text="a lighthouse at dusk" --out ./out
python3 $S cancel <job_id>
```
Result images come back as base64 in `output.images[].data` (script decodes to files). Raw API: `POST https://api.runpod.ai/v2/<ENDPOINT_ID>/run` body `{"input":{"workflow":{...}}}`, poll `GET /status/<id>`.

## RunPod Pods (interactive)

Billed per second while running. **Stop** keeps `/workspace` but bills volume disk at $0.20/GB/mo; **terminate** deletes everything and stops all billing (network volume, $0.07/GB/mo, survives either). Always terminate or stop when done; use a network volume for models you want to keep.

## Civitai generation (no servers)

Installed CLI (`civitai` via `brew install civitai/tap/civitai`, OAuth via `civitai login --scopes generate`):
```bash
civitai whoami
civitai buzz
civitai generate "a sunlit lighthouse at dusk" --dry-run   # price estimate, 0 Buzz
civitai generate "a sunlit lighthouse at dusk"             # spends Buzz
```

Or raw REST API (`$CIVITAI_TOKEN`):
```http
POST https://orchestration.civitai.com/v2/consumer/workflows?whatif=true     # price, no charge
POST https://orchestration.civitai.com/v2/consumer/workflows?whatif=false&wait=60
Authorization: Bearer $CIVITAI_TOKEN
{"steps":[{"$type":"imageGen","input":{"engine":"flux","prompt":"…","width":1024,"height":1024}}]}
```
Poll `GET /v2/consumer/workflows/{id}` if `wait` elapses (202). Civitai resources: pass AIR strings (e.g. `urn:air:sdxl:checkpoint:civitai:257749@290640`); get them from `civitai` MCP `search_models`. `GET /v2/consumer/free-tier` + `"tier":"free"` for the free quota. Docs: https://developer.civitai.com/llms.txt

## Rules

- Always price first (`whatif`, or compute: GPU $/s × (cold start + exec + idle timeout)).
- Never leave `workers-min>0`, a running Pod, or an unbounded `max workers` unattended; report what was left running.
- Never log or echo tokens; read them from env only.
- Adults only; follow Civitai/RunPod content policies.
- GPU hourly prices change: read them live (`runpodctl gpu list` / `runpod` MCP), don't quote from memory.
