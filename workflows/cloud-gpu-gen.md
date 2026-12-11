---
description: Generate images/video on RunPod (serverless ComfyUI, pods) or Civitai Orchestration so nothing runs on the local machine; pay only for usage.
---

# /cloud-gpu-gen — cloud generation, metered by use

Read and follow `~/skills/cloud-gpu-gen/SKILL.md`.

1. Announce `[Skill: cloud-gpu-gen]`.
2. Choose path (RunPod Serverless / Pod / Civitai Orchestration), **price first** (`whatif`, `runpodctl gpu list`), then run.
3. ComfyUI on RunPod: `python3 ~/skills/cloud-gpu-gen/scripts/runpod_comfy.py run workflow_api.json --set NODE.inputs.field=value`.
4. Report cost drivers and anything left running (min workers, pods).
