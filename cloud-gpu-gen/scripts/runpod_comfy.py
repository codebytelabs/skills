#!/usr/bin/env python3
"""Submit ComfyUI API-format workflows to RunPod Serverless (worker-comfyui) + audit costs.

Pay-per-use: with workers-min=0 nothing is billed between jobs. Stdlib only.
Auth: reads RUNPOD_API_KEY env var or ~/.runpod/config.toml (saved by `rp login`).

  runpod_comfy.py balance
  runpod_comfy.py audit
  runpod_comfy.py health [--endpoint ID]
  runpod_comfy.py run workflow_api.json [--endpoint ID] [--set 6.inputs.text="..."] [--image ref.png] [--out ./out]
  runpod_comfy.py status <job_id> [--endpoint ID]
  runpod_comfy.py cancel <job_id> [--endpoint ID]
"""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE = os.environ.get("RUNPOD_API_BASE", "https://api.runpod.ai/v2").rstrip("/")
GRAPHQL_URL = os.environ.get("RUNPOD_GRAPHQL_URL", "https://api.runpod.io/graphql")


def _load_runpod_key() -> str | None:
    if os.environ.get("RUNPOD_API_KEY"):
        return os.environ["RUNPOD_API_KEY"]
    cfg = Path.home() / ".runpod" / "config.toml"
    if not cfg.is_file():
        return None
    try:
        import tomllib
        data = tomllib.loads(cfg.read_text(encoding="utf-8"))
        profile = os.environ.get("RUNPOD_PROFILE", "default")
        if isinstance(data.get(profile), dict):
            for k in ("api_key", "apikey"):
                if data[profile].get(k):
                    return str(data[profile][k])
        for k in ("api_key", "apikey"):
            if data.get(k):
                return str(data[k])
    except Exception:
        return None
    return None


def _req(method: str, path: str, key: str, body: dict | None = None, timeout: int = 60) -> dict:
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(
        f"{BASE}/{path}", data=data, method=method,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": "runpod-comfy/1.1"},
    )
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} from RunPod: {e.read().decode(errors='replace')[:400]}")
    except urllib.error.URLError as e:
        raise SystemExit(f"Network error: {e.reason}")


def _graphql(key: str, query: str) -> dict:
    r = urllib.request.Request(
        GRAPHQL_URL,
        data=json.dumps({"query": query}).encode(),
        method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": "runpod-comfy/1.1"},
    )
    try:
        with urllib.request.urlopen(r, timeout=20) as resp:
            return json.loads(resp.read().decode())
    except Exception as e:
        return {"error": str(e)}


def _balance(key: str) -> dict:
    res = _graphql(key, "{ myself { clientBalance currentSpendPerHr } }")
    return (res.get("data") or {}).get("myself") or {}


def _ctx(a: argparse.Namespace) -> tuple[str, str]:
    key = _load_runpod_key()
    if not key:
        raise SystemExit("Set RUNPOD_API_KEY or run `rp login` (saves to ~/.runpod/config.toml).")
    ep = getattr(a, "endpoint", None) or os.environ.get("RUNPOD_ENDPOINT_ID")
    if not ep:
        raise SystemExit("Set RUNPOD_ENDPOINT_ID or pass --endpoint.")
    return key, ep


def _apply_sets(workflow: dict, sets: list[str]) -> None:
    """--set NODE.inputs.field=value  (value parsed as JSON when possible)."""
    for s in sets or []:
        path, sep, raw = s.partition("=")
        if not sep:
            raise SystemExit(f"--set needs PATH=VALUE, got {s!r}")
        try:
            val = json.loads(raw)
        except ValueError:
            val = raw
        keys = path.split(".")
        cur = workflow
        for k in keys[:-1]:
            if k not in cur:
                raise SystemExit(f"--set path {path!r}: no {k!r}")
            cur = cur[k]
        cur[keys[-1]] = val


def _encode_images(paths: list[str] | None) -> list[dict]:
    items: list[dict] = []
    for raw in paths or []:
        # Allow optional "target_name=local_path" or plain "local_path"
        if "=" in raw and not Path(raw).exists():
            name, local = raw.split("=", 1)
        else:
            local = raw
            name = Path(raw).name
        p = Path(local).expanduser()
        if not p.is_file():
            raise SystemExit(f"Reference image not found: {p}")
        mime = mimetypes.guess_type(str(p))[0] or "image/png"
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        items.append({"name": name, "image": f"data:{mime};base64,{b64}"})
    return items


def _save_outputs(output: dict, out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []
    for i, img in enumerate((output or {}).get("images") or []):
        name = img.get("filename") or f"image_{i}.png"
        data = img.get("data") or ""
        dest = out_dir / Path(name).name
        if data.startswith("http"):
            with urllib.request.urlopen(data, timeout=120) as r:
                dest.write_bytes(r.read())
        else:
            dest.write_bytes(base64.b64decode(data.split(",", 1)[-1]))
        saved.append(dest)
    return saved


def cmd_balance(_a):
    key = _load_runpod_key()
    if not key:
        raise SystemExit("Set RUNPOD_API_KEY or run `rp login`.")
    print(json.dumps(_balance(key), indent=2))


def cmd_audit(_a):
    key = _load_runpod_key()
    if not key:
        raise SystemExit("Set RUNPOD_API_KEY or run `rp login`.")
    bal = _balance(key)
    report: dict = {"balance_usd": bal.get("clientBalance"), "current_spend_per_hr": bal.get("currentSpendPerHr"),
                    "endpoints": [], "pods": [], "network_volumes": [], "warnings": []}

    def _rp_json(args: list[str]):
        try:
            out = subprocess.check_output(["runpodctl"] + args, stderr=subprocess.DEVNULL, text=True)
            return json.loads(out) if out.strip() else []
        except Exception:
            return []

    endpoints = _rp_json(["serverless", "list"])
    for ep in endpoints if isinstance(endpoints, list) else []:
        eid = ep.get("id")
        wmin = ep.get("workersMin", 0)
        health = _req("GET", f"{eid}/health", key) if eid else {}
        running = (health.get("workers") or {}).get("running", 0)
        report["endpoints"].append({
            "id": eid, "name": ep.get("name"), "gpuIds": ep.get("gpuIds"),
            "workersMin": wmin, "workersMax": ep.get("workersMax"),
            "idleTimeout": ep.get("idleTimeout"), "runningWorkers": running,
            "idleWorkers": (health.get("workers") or {}).get("idle", 0),
        })
        if wmin and wmin > 0:
            report["warnings"].append(f"Endpoint {eid} ({ep.get('name')}) has workersMin={wmin} (bills 24/7!)")
        if running and running > 0:
            report["warnings"].append(f"Endpoint {eid} currently has {running} running worker(s).")

    pods = _rp_json(["pod", "list"])
    for pod in pods if isinstance(pods, list) else []:
        st = pod.get("desiredStatus") or pod.get("status")
        report["pods"].append({"id": pod.get("id"), "name": pod.get("name"), "status": st,
                               "volumeInGb": pod.get("volumeInGb"), "costPerHr": pod.get("costPerHr")})
        if str(st).upper() == "RUNNING":
            report["warnings"].append(f"Pod {pod.get('id')} ({pod.get('name')}) is RUNNING (${pod.get('costPerHr')}/hr)!")
        elif (pod.get("volumeInGb") or 0) > 0:
            report["warnings"].append(f"Stopped Pod {pod.get('id')} still bills volume disk ({pod.get('volumeInGb')}GB @ $0.20/GB/mo).")

    vols = _rp_json(["network-volume", "list"])
    for v in vols if isinstance(vols, list) else []:
        gb = v.get("size") or 0
        report["network_volumes"].append({"id": v.get("id"), "name": v.get("name"), "size_gb": gb,
                                          "est_monthly_usd": round(gb * 0.07, 2), "dataCenterId": v.get("dataCenterId")})

    if (bal.get("currentSpendPerHr") or 0) > 0:
        report["warnings"].append(f"Live currentSpendPerHr is ${bal.get('currentSpendPerHr')}/hr.")

    print(json.dumps(report, indent=2))
    if report["warnings"]:
        raise SystemExit(2)


def cmd_health(a):
    key, ep = _ctx(a)
    print(json.dumps(_req("GET", f"{ep}/health", key), indent=2))


def cmd_run(a):
    key, ep = _ctx(a)
    wf = json.loads(Path(a.workflow).read_text())
    _apply_sets(wf, a.set)
    payload: dict = {"input": {"workflow": wf}}
    imgs = _encode_images(a.image)
    if imgs:
        payload["input"]["images"] = imgs

    bal_before = _balance(key).get("clientBalance") if not a.no_balance else None
    job = _req("POST", f"{ep}/run", key, payload)
    jid = job.get("id")
    print(f"submitted job {jid} ({job.get('status')})", file=sys.stderr)
    deadline = time.time() + a.timeout
    while time.time() < deadline:
        st = _req("GET", f"{ep}/status/{jid}", key)
        s = st.get("status")
        if s == "COMPLETED":
            files = _save_outputs(st.get("output") or {}, Path(a.out))
            bal_after = _balance(key).get("clientBalance") if not a.no_balance else None
            spent = round(bal_before - bal_after, 6) if (bal_before is not None and bal_after is not None) else None
            print(json.dumps({
                "job": jid,
                "executionTime_ms": st.get("executionTime"),
                "delayTime_ms": st.get("delayTime"),
                "balance_before_usd": bal_before,
                "balance_after_usd": bal_after,
                "spent_usd_immediate": spent,
                "files": [str(f) for f in files],
            }, indent=2))
            return
        if s in ("FAILED", "CANCELLED", "TIMED_OUT"):
            raise SystemExit(f"job {jid} {s}: {json.dumps(st.get('error') or st)[:500]}")
        time.sleep(a.poll)
    raise SystemExit(f"timeout after {a.timeout}s; job {jid} still running (cancel it: runpod_comfy.py cancel {jid})")


def cmd_status(a):
    key, ep = _ctx(a)
    print(json.dumps(_req("GET", f"{ep}/status/{a.job_id}", key), indent=2)[:4000])


def cmd_cancel(a):
    key, ep = _ctx(a)
    print(json.dumps(_req("POST", f"{ep}/cancel/{a.job_id}", key), indent=2))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--endpoint")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("balance", help="Print live RunPod credit balance & currentSpendPerHr").set_defaults(fn=cmd_balance)
    sub.add_parser("audit", help="Audit all endpoints, pods, volumes & live burn rate (exits 2 if anything is burning)").set_defaults(fn=cmd_audit)
    sub.add_parser("health", help="Check Serverless endpoint worker/queue health").set_defaults(fn=cmd_health)
    r = sub.add_parser("run", help="Submit a ComfyUI API-format workflow JSON and download outputs")
    r.add_argument("workflow")
    r.add_argument("--set", action="append", help="NODE.inputs.field=value (repeatable)")
    r.add_argument("--image", action="append", help="Local reference image (or target_name=path) uploaded into input.images (repeatable)")
    r.add_argument("--out", default="./runpod-out")
    r.add_argument("--timeout", type=int, default=600)
    r.add_argument("--poll", type=float, default=2.0)
    r.add_argument("--no-balance", action="store_true", help="Skip GraphQL balance snapshot before/after")
    r.set_defaults(fn=cmd_run)
    for n, f in (("status", cmd_status), ("cancel", cmd_cancel)):
        s = sub.add_parser(n)
        s.add_argument("job_id")
        s.set_defaults(fn=f)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
