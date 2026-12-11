#!/usr/bin/env python3
"""Submit ComfyUI API-format workflows to a RunPod Serverless endpoint (worker-comfyui).

Pay-per-use: with workers-min=0 nothing is billed between jobs. Stdlib only.

Env:  RUNPOD_API_KEY (required), RUNPOD_ENDPOINT_ID (or --endpoint),
      RUNPOD_API_BASE (default https://api.runpod.ai/v2, for tests only)

  runpod_comfy.py health
  runpod_comfy.py run workflow_api.json [--set 6.inputs.text="a cat"] [--out ./out] [--timeout 600]
  runpod_comfy.py status <job_id>
  runpod_comfy.py cancel <job_id>
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE = os.environ.get("RUNPOD_API_BASE", "https://api.runpod.ai/v2").rstrip("/")


def _req(method: str, path: str, key: str, body: dict | None = None, timeout: int = 60) -> dict:
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(
        f"{BASE}/{path}", data=data, method=method,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(r, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} from RunPod: {e.read().decode(errors='replace')[:400]}")
    except urllib.error.URLError as e:
        raise SystemExit(f"Network error: {e.reason}")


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
        path, _, raw = s.partition("=")
        if not _:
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


def cmd_health(a):
    key, ep = _ctx(a)
    print(json.dumps(_req("GET", f"{ep}/health", key), indent=2))


def cmd_run(a):
    key, ep = _ctx(a)
    wf = json.loads(Path(a.workflow).read_text())
    _apply_sets(wf, a.set)
    job = _req("POST", f"{ep}/run", key, {"input": {"workflow": wf}})
    jid = job.get("id")
    print(f"submitted job {jid} ({job.get('status')})", file=sys.stderr)
    deadline = time.time() + a.timeout
    while time.time() < deadline:
        st = _req("GET", f"{ep}/status/{jid}", key)
        s = st.get("status")
        if s == "COMPLETED":
            files = _save_outputs(st.get("output") or {}, Path(a.out))
            print(json.dumps({"job": jid, "executionTime_ms": st.get("executionTime"),
                              "delayTime_ms": st.get("delayTime"), "files": [str(f) for f in files]}, indent=2))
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
    sub.add_parser("health").set_defaults(fn=cmd_health)
    r = sub.add_parser("run")
    r.add_argument("workflow")
    r.add_argument("--set", action="append", help="NODE.inputs.field=value")
    r.add_argument("--out", default="./runpod-out")
    r.add_argument("--timeout", type=int, default=600)
    r.add_argument("--poll", type=float, default=2.0)
    r.set_defaults(fn=cmd_run)
    for n, f in (("status", cmd_status), ("cancel", cmd_cancel)):
        s = sub.add_parser(n)
        s.add_argument("job_id")
        s.set_defaults(fn=f)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
