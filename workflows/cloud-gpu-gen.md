---
description: Unified cloud GPU generation orchestrator (/cloud-gpu-gen) — automatically chains /photoshoot, Civitai checkpoints/LoRAs/trigger words, reference images, RunPod Serverless ComfyUI, pre-run pricing, and post-run $0/hr burn audits.
---

# /cloud-gpu-gen — Unified Cloud Generation Orchestrator

Read and follow `~/skills/cloud-gpu-gen/SKILL.md`.

## End-to-End Orchestration Protocol
1. Announce `[Skill: cloud-gpu-gen]` (and `[Skill: photoshoot]` if multi-shot/character series is requested).
2. **Resolve assets:** If user names checkpoints or LoRAs, run:
   ```bash
   python3 ~/skills/cloud-gpu-gen/scripts/cloud_orchestrator.py resolve --checkpoint "<name>" --lora "<name>:0.8"
   ```
   Extract exact `version_id`, `ecosystem`, and `trainedWords` (trigger words).
3. **Plan & adapt prompts:** For multi-shot/character/lookbook requests, invoke `photoshoot.py` (or `cloud_orchestrator.py photoshoot-run`), inject resolved trigger words, and tailor prompt syntax/CFG/negative prompt to the chosen model family (Flux vs SDXL/SD1/Pony). Wire any optional `--image` reference photos.
4. **Price first (0 spend):** Run `--dry-run` on Civitai or `runpod_comfy.py balance` + `runpodctl gpu list` estimate on RunPod. Confirm before spending if cost is non-trivial.
5. **Execute on cloud (0% local GPU):** Run via `civitai generate`, `runpod_comfy.py run`, or `cloud_orchestrator.py photoshoot-run` and save outputs locally.
6. **Verify zero burn:** Run `civitai buzz` (Civitai) and/or `python3 ~/skills/cloud-gpu-gen/scripts/runpod_comfy.py audit` (RunPod) and report exact cost spent + confirmation that `currentSpendPerHr == 0` and no Pods/min-workers are left running.
