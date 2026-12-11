#!/usr/bin/env python3
"""Unified Cloud Generation Orchestrator: /photoshoot + Civitai + RunPod Serverless.

Zero local GPU usage. Resolves Civitai checkpoints/LoRAs + trigger words, generates
multi-shot consistent character prompts via ~/skills/photoshoot/scripts/photoshoot.py,
prices first (--dry-run), executes on Civitai or RunPod Serverless ComfyUI, and audits cost.

Examples:
  # 1. Resolve checkpoint + LoRA names to Civitai version IDs, ecosystem, & trigger words
  cloud_orchestrator.py resolve --checkpoint "Juggernaut XL" --lora "detail tweaker"

  # 2. Price a 4-shot /photoshoot series on Civitai (0 Buzz spent!)
  cloud_orchestrator.py photoshoot-run \\
    --brief "woman in her early 30s in a Paris cafe, Kodak Portra" \\
    --recipe Lookbook --photos 4 --provider civitai --ecosystem SDXL --dry-run

  # 3. Execute a /photoshoot series on RunPod Serverless ComfyUI with custom workflow
  cloud_orchestrator.py photoshoot-run \\
    --brief "streetwear fashion shoot at night" --pack streetwear_y2k --photos 3 \\
    --provider runpod --endpoint 5mw3am4ua695k0 --workflow wf.json --prompt-node 6 --seed-node 31 --out ./shoot-out
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

SKILLS = Path.home() / "skills"
PHOTOSHOOT_CLI = SKILLS / "photoshoot" / "scripts" / "photoshoot.py"
RUNPOD_CLI = SKILLS / "cloud-gpu-gen" / "scripts" / "runpod_comfy.py"

BASE_TO_ECOSYSTEM = {
    "SD 1.5": "SD1",
    "SD 1.4": "SD1",
    "SDXL 1.0": "SDXL",
    "SDXL Turbo": "SDXL",
    "SDXL Lightning": "SDXL",
    "SDXL Hyper": "SDXL",
    "SDXL Distilled": "SDXL",
    "Pony": "Pony",
    "Illustrious": "Illustrious",
    "NoobAI": "NoobAI",
    "Flux.1 D": "Flux1",
    "Flux.1 S": "Flux1Schnell",
    "Flux.1 Kontext": "Flux1Kontext",
    "Qwen": "Qwen",
}


def _run_json(cmd: list[str]) -> dict | list:
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"Command failed ({p.returncode}): {' '.join(cmd)}\n{p.stderr.strip()}")
    return json.loads(p.stdout)


def _resolve_civitai_asset(spec: str, asset_type: str, base_model: str | None = None) -> dict:
    """Resolve either a numeric version ID or search query into Civitai metadata."""
    weight = None
    query = spec
    if asset_type == "LORA" and ":" in spec:
        query, w = spec.rsplit(":", 1)
        try:
            weight = float(w)
        except ValueError:
            query = spec

    if query.isdigit():
        ver = _run_json(["civitai", "model-versions", "get", query, "--json"])
        base = ver.get("baseModel") or ""
        return {
            "query": spec,
            "type": asset_type,
            "model_name": (ver.get("model") or {}).get("name") or ver.get("name"),
            "version_name": ver.get("name"),
            "version_id": ver.get("id"),
            "base_model": base,
            "ecosystem": BASE_TO_ECOSYSTEM.get(base, base),
            "trigger_words": ver.get("trainedWords") or [],
            "weight": weight,
            "air": f"urn:air:{BASE_TO_ECOSYSTEM.get(base, 'sdxl').lower()}:{asset_type.lower()}:civitai:{ver.get('modelId')}@{ver.get('id')}",
        }

    cmd = ["civitai", "models", "search", "--query", query, "--type", asset_type, "--limit", "10", "--json"]
    if base_model:
        cmd += ["--base-model", base_model]
    data = _run_json(cmd)
    items = data.get("items") if isinstance(data, dict) else data
    if not items and base_model:
        # Retry without base_model constraint if none matched
        data = _run_json(["civitai", "models", "search", "--query", query, "--type", asset_type, "--limit", "10", "--json"])
        items = data.get("items") if isinstance(data, dict) else data
    if not items:
        raise SystemExit(f"No Civitai {asset_type} found matching {query!r}")

    want_inpaint = "inpaint" in query.lower()
    tokens = [t for t in query.lower().split() if t]

    def _score(m: dict) -> tuple[int, int, int]:
        name = (m.get("name") or "").lower()
        inpaint_pen = 0 if (want_inpaint or "inpaint" not in name) else -1
        exact_all = 1 if all(t in name for t in tokens) else 0
        dl = int(((m.get("stats") or {}).get("downloadCount")) or 0)
        return (inpaint_pen, exact_all, dl)

    items_sorted = sorted(items, key=_score, reverse=True)
    top = items_sorted[0]
    vers = top.get("modelVersions") or []
    # Prefer a version matching base_model and Public availability
    v = next((x for x in vers if (not base_model or x.get("baseModel") == base_model) and x.get("availability") == "Public"),
             vers[0] if vers else {})
    base = v.get("baseModel") or ""
    return {
        "query": spec,
        "type": asset_type,
        "model_id": top.get("id"),
        "model_name": top.get("name"),
        "version_name": v.get("name"),
        "version_id": v.get("id"),
        "base_model": base,
        "ecosystem": BASE_TO_ECOSYSTEM.get(base, base),
        "trigger_words": v.get("trainedWords") or [],
        "weight": weight,
        "air": f"urn:air:{BASE_TO_ECOSYSTEM.get(base, 'sdxl').lower()}:{asset_type.lower()}:civitai:{top.get('id')}@{v.get('id')}",
    }


def _lora_search_base(cp_base: str | None) -> str | None:
    if not cp_base:
        return None
    if cp_base.startswith("SDXL"):
        return "SDXL 1.0"
    return cp_base


def cmd_resolve(a: argparse.Namespace) -> None:
    out: dict = {"checkpoint": None, "loras": [], "all_trigger_words": []}
    cp_base = None
    if a.checkpoint:
        cp = _resolve_civitai_asset(a.checkpoint, "Checkpoint")
        out["checkpoint"] = cp
        cp_base = _lora_search_base(cp.get("base_model"))
        out["all_trigger_words"].extend(cp["trigger_words"])
    for raw in a.lora or []:
        lr = _resolve_civitai_asset(raw, "LORA", base_model=cp_base)
        out["loras"].append(lr)
        out["all_trigger_words"].extend(lr["trigger_words"])
    # Deduplicate trigger words preserving order
    seen = set()
    out["all_trigger_words"] = [w for w in out["all_trigger_words"] if w and not (w in seen or seen.add(w))]
    print(json.dumps(out, indent=2, ensure_ascii=False))


def _generate_photoshoot(a: argparse.Namespace) -> list[dict]:
    if a.shoot_json:
        cmd = [sys.executable, str(PHOTOSHOOT_CLI), "render", a.shoot_json, "--json"]
    else:
        cmd = [sys.executable, str(PHOTOSHOOT_CLI), "brief", a.brief, "--render", "--json"]
    if a.recipe:
        cmd += ["--recipe", a.recipe]
    if a.photos:
        cmd += ["--photos", str(a.photos)]
    if a.look:
        cmd += ["--look", a.look]
    if a.mood_arc:
        cmd += ["--mood-arc", a.mood_arc]
    if a.seed is not None:
        cmd += ["--seed", str(a.seed)]
    if a.aspect:
        cmd += ["--aspect", a.aspect]
    for pk in a.pack or []:
        cmd += ["--pack", pk]
    data = _run_json(cmd)
    return data.get("photos") or []


def cmd_photoshoot_run(a: argparse.Namespace) -> None:
    if not a.brief and not a.shoot_json:
        raise SystemExit("Provide --brief or --shoot-json.")

    cp = _resolve_civitai_asset(a.checkpoint, "Checkpoint") if a.checkpoint else None
    cp_base = _lora_search_base(cp.get("base_model")) if cp else None
    loras = [_resolve_civitai_asset(x, "LORA", base_model=cp_base) for x in (a.lora or [])]
    triggers: list[str] = []
    if cp:
        triggers.extend(cp["trigger_words"])
    for lr in loras:
        triggers.extend(lr["trigger_words"])
    seen = set()
    triggers = [t.strip() for t in triggers if t.strip() and not (t.strip() in seen or seen.add(t.strip()))]
    trigger_prefix = ", ".join(triggers)

    shots = _generate_photoshoot(a)
    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "provider": a.provider,
        "dry_run": a.dry_run,
        "checkpoint": cp,
        "loras": loras,
        "injected_triggers": triggers,
        "shot_count": len(shots),
        "shots": [],
    }

    if a.provider == "civitai":
        eco = a.ecosystem or (cp["ecosystem"] if cp else ("Flux1Kontext" if a.image else "SDXL"))
        summary["ecosystem"] = eco
        for sh in shots:
            prompt = f"{trigger_prefix}, {sh['prompt']}" if trigger_prefix else sh["prompt"]
            cmd = ["civitai", "generate", prompt, "--ecosystem", eco]
            if cp and cp.get("version_id"):
                cmd += ["--checkpoint", str(cp["version_id"])]
            for lr in loras:
                if lr.get("version_id"):
                    w = lr["weight"] if lr.get("weight") is not None else 0.8
                    cmd += ["--lora", f"{lr['version_id']}:{w}"]
            for img in a.image or []:
                cmd += ["--image", img]
            if a.aspect:
                cmd += ["--aspect-ratio", a.aspect]
            if a.buzz_type:
                cmd += ["--buzz-type", a.buzz_type]
            if a.max_cost:
                cmd += ["--max-cost", str(a.max_cost)]
            if a.dry_run:
                cmd.append("--dry-run")
            else:
                cmd += ["--yes", "--out-dir", str(out_dir), "--out-name", f"shot-{sh['photo']:02d}-{{n}}{{ext}}"]
            p = subprocess.run(cmd, capture_output=True, text=True)
            summary["shots"].append({
                "photo": sh["photo"],
                "framing": sh["framing"],
                "prompt": prompt,
                "motion": sh.get("motion"),
                "returncode": p.returncode,
                "stdout": p.stdout.strip()[-600:],
                "stderr": p.stderr.strip()[-300:],
            })
        if not a.dry_run:
            buzz = subprocess.run(["civitai", "buzz"], capture_output=True, text=True)
            summary["buzz_after"] = buzz.stdout.strip()
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return

    # Provider: RunPod Serverless ComfyUI
    if not a.endpoint or not a.workflow:
        raise SystemExit("RunPod mode requires --endpoint <ID> and --workflow <workflow_api.json>.")
    for sh in shots:
        prompt = f"{trigger_prefix}, {sh['prompt']}" if trigger_prefix else sh["prompt"]
        sets = [f"{a.prompt_node}.inputs.text={json.dumps(prompt)}"]
        if a.seed_node:
            sets.append(f"{a.seed_node}.inputs.seed={sh['seed']}")
        if a.size_node:
            sets.append(f"{a.size_node}.inputs.width={sh['width']}")
            sets.append(f"{a.size_node}.inputs.height={sh['height']}")
        if a.dry_run:
            summary["shots"].append({
                "photo": sh["photo"], "framing": sh["framing"],
                "width": sh["width"], "height": sh["height"], "seed": sh["seed"],
                "prompt": prompt, "motion": sh.get("motion"), "sets": sets,
            })
            continue
        cmd = [sys.executable, str(RUNPOD_CLI), "--endpoint", a.endpoint, "run", a.workflow,
               "--out", str(out_dir / f"shot-{sh['photo']:02d}")]
        for s in sets:
            cmd += ["--set", s]
        for img in a.image or []:
            cmd += ["--image", img]
        p = subprocess.run(cmd, capture_output=True, text=True)
        summary["shots"].append({
            "photo": sh["photo"], "framing": sh["framing"], "returncode": p.returncode,
            "result": json.loads(p.stdout) if p.returncode == 0 and p.stdout.strip().startswith("{") else p.stdout.strip(),
            "stderr": p.stderr.strip()[-300:],
        })
    if not a.dry_run:
        aud = subprocess.run([sys.executable, str(RUNPOD_CLI), "audit"], capture_output=True, text=True)
        summary["runpod_audit"] = json.loads(aud.stdout) if aud.stdout.strip().startswith("{") else aud.stdout.strip()
    print(json.dumps(summary, indent=2, ensure_ascii=False))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    sp_res = sub.add_parser("resolve", help="Resolve Civitai checkpoint/LoRA names or version IDs + trigger words")
    sp_res.add_argument("--checkpoint", help="Checkpoint name or version ID")
    sp_res.add_argument("--lora", action="append", help="LoRA name or version ID, optional :weight (repeatable)")
    sp_res.set_defaults(fn=cmd_resolve)

    sp_run = sub.add_parser("photoshoot-run", help="Orchestrate /photoshoot series -> Civitai or RunPod Serverless")
    sp_run.add_argument("--brief", help="One-sentence English shoot brief")
    sp_run.add_argument("--shoot-json", help="Existing photoshoot-shoot/1 JSON")
    sp_run.add_argument("--recipe", help="Editorial, Lookbook, Headshots, Selfie, Anchor Set, etc.")
    sp_run.add_argument("--pack", action="append", help="Starter wardrobe pack (repeatable)")
    sp_run.add_argument("--look", help="Film look (e.g. 'Kodak Portra', 'Cinestill 800T')")
    sp_run.add_argument("--mood-arc", help="Mood arc (Joy, Dominance, Drama)")
    sp_run.add_argument("--photos", type=int, default=4)
    sp_run.add_argument("--seed", type=int)
    sp_run.add_argument("--aspect", help="Aspect ratio (e.g. 2:3, 1:1, 9:16)")
    sp_run.add_argument("--provider", choices=["civitai", "runpod"], default="civitai")
    sp_run.add_argument("--ecosystem", help="Civitai ecosystem override (SD1, SDXL, Flux1, Flux1Kontext, Pony, Illustrious...)")
    sp_run.add_argument("--checkpoint", help="Civitai checkpoint name or version ID")
    sp_run.add_argument("--lora", action="append", help="Civitai LoRA name or version ID[:weight] (repeatable)")
    sp_run.add_argument("--image", action="append", help="Local reference image path (repeatable)")
    sp_run.add_argument("--buzz-type", choices=["blue", "yellow", "green"], help="Civitai Buzz wallet")
    sp_run.add_argument("--max-cost", type=int, help="Max Buzz estimate per shot")
    sp_run.add_argument("--endpoint", help="RunPod Serverless endpoint ID")
    sp_run.add_argument("--workflow", help="ComfyUI workflow_api.json for RunPod")
    sp_run.add_argument("--prompt-node", default="6", help="ComfyUI CLIPTextEncode node ID (default 6)")
    sp_run.add_argument("--seed-node", help="ComfyUI KSampler node ID (e.g. 31)")
    sp_run.add_argument("--size-node", help="ComfyUI EmptyLatent node ID (e.g. 27)")
    sp_run.add_argument("--out", default="./cloud-shoot-out")
    sp_run.add_argument("--dry-run", action="store_true", help="Price & inspect full pipeline without spending")
    sp_run.set_defaults(fn=cmd_photoshoot_run)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
