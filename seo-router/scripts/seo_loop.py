#!/usr/bin/env python3
"""Closed-loop SEO & GEO Audit Runner combining Agentic-SEO-Skill + python-seo-analyzer.

Runs both engines in conjunction (or individually), writes round snapshots into
`./seo-loop/round-NN/`, and diffs issue counts / warnings against the previous round
so an agent can iterate Audit -> Code Fix -> Deploy -> Re-Audit until clean.

Usage:
  seo_loop.py audit https://yourapp.com [--mode both|agentic|crawler] [--out ./seo-loop]
  seo_loop.py diff  [--out ./seo-loop]
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

SEO_SKILL_DIR = Path.home() / "skills" / "seo"
AUDIT_RUNNER = SEO_SKILL_DIR / "scripts" / "audit_runner.py"


def _next_round_dir(base: Path) -> tuple[int, Path]:
    base.mkdir(parents=True, exist_ok=True)
    existing = sorted(
        int(p.name.split("-")[1])
        for p in base.glob("round-*")
        if p.is_dir() and p.name.split("-")[1].isdigit()
    )
    n = (existing[-1] + 1) if existing else 1
    d = base / f"round-{n:02d}"
    d.mkdir(parents=True, exist_ok=True)
    return n, d


def _run_agentic(url: str, round_dir: Path) -> dict:
    json_out = round_dir / "agentic-audit.json"
    html_out = round_dir / "SEO-REPORT.html"
    md_out = round_dir / "FULL-AUDIT-REPORT.md"
    plan_out = round_dir / "ACTION-PLAN.md"
    cmd = [
        sys.executable, str(AUDIT_RUNNER), url,
        "--json", str(json_out),
        "--html", str(html_out),
        "--markdown", str(md_out),
        "--action-plan", str(plan_out),
    ]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=240)
    res: dict = {"ok": p.returncode == 0, "returncode": p.returncode,
                 "artifacts": {k: str(v) for k, v in (
                     ("json", json_out), ("html", html_out),
                     ("markdown", md_out), ("action_plan", plan_out)) if v.exists()}}
    if json_out.exists():
        try:
            data = json.loads(json_out.read_text(encoding="utf-8"))
            scores = data.get("scores") or {}
            res["score"] = scores.get("overall") if isinstance(scores, dict) else data.get("score")
            res["categories"] = scores.get("categories") if isinstance(scores, dict) else None
            res["issues_count"] = len(data.get("issues") or data.get("findings") or [])
        except Exception as e:
            res["parse_error"] = str(e)
    if p.returncode != 0:
        res["stderr"] = p.stderr.strip()[-500:]
    return res


def _run_crawler(url: str, round_dir: Path, sitemap: str | None, follow_links: bool) -> dict:
    exe = shutil.which("python-seo-analyzer")
    if not exe:
        return {"ok": False, "error": "python-seo-analyzer not installed (run: uv tool install pyseoanalyzer)"}
    cmd = [exe, url, "--output-format", "json", "--analyze-headings", "--analyze-extra-tags"]
    if sitemap:
        cmd += ["--sitemap", sitemap]
    if not follow_links:
        cmd.append("--no-follow-links")
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=240)
    out_file = round_dir / "crawler-audit.json"
    res: dict = {"ok": p.returncode == 0, "returncode": p.returncode}
    if p.stdout.strip().startswith("{"):
        out_file.write_text(p.stdout, encoding="utf-8")
        res["artifact"] = str(out_file)
        try:
            data = json.loads(p.stdout)
            pages = data.get("pages") or []
            warnings = sum(len(pg.get("warnings") or []) for pg in pages)
            res["pages_crawled"] = len(pages)
            res["warnings_count"] = warnings
            res["top_keywords"] = (data.get("keywords") or [])[:10]
        except Exception as e:
            res["parse_error"] = str(e)
    else:
        res["stderr"] = (p.stderr or p.stdout).strip()[-500:]
    return res


def _summarize_diff(base: Path) -> dict:
    rounds = sorted(p for p in base.glob("round-*") if (p / "summary.json").is_file())
    if len(rounds) < 2:
        return {"message": f"Need >=2 rounds in {base} to diff (found {len(rounds)})."}
    prev = json.loads((rounds[-2] / "summary.json").read_text(encoding="utf-8"))
    curr = json.loads((rounds[-1] / "summary.json").read_text(encoding="utf-8"))
    return {
        "prev_round": prev.get("round"),
        "curr_round": curr.get("round"),
        "agentic_score": {"prev": (prev.get("agentic") or {}).get("score"),
                          "curr": (curr.get("agentic") or {}).get("score")},
        "agentic_issues": {"prev": (prev.get("agentic") or {}).get("issues_count"),
                           "curr": (curr.get("agentic") or {}).get("issues_count")},
        "crawler_warnings": {"prev": (prev.get("crawler") or {}).get("warnings_count"),
                             "curr": (curr.get("crawler") or {}).get("warnings_count")},
    }


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    sp_a = sub.add_parser("audit", help="Run SEO/GEO audit round (both engines or single engine)")
    sp_a.add_argument("url", help="Target deployed URL (e.g. https://example.com)")
    sp_a.add_argument("--mode", choices=["both", "agentic", "crawler"], default="both")
    sp_a.add_argument("--sitemap", help="Optional sitemap URL for python-seo-analyzer")
    sp_a.add_argument("--follow-links", action="store_true", help="Crawl linked internal pages (default single URL)")
    sp_a.add_argument("--out", default="./seo-loop", help="Output directory for round snapshots")

    sp_d = sub.add_parser("diff", help="Diff latest two SEO audit rounds")
    sp_d.add_argument("--out", default="./seo-loop")

    a = p.parse_args()
    base = Path(a.out)
    if a.cmd == "diff":
        print(json.dumps(_summarize_diff(base), indent=2))
        return

    rnd, rdir = _next_round_dir(base)
    summary: dict = {"round": rnd, "url": a.url, "mode": a.mode, "dir": str(rdir)}
    if a.mode in ("both", "agentic"):
        summary["agentic"] = _run_agentic(a.url, rdir)
    if a.mode in ("both", "crawler"):
        summary["crawler"] = _run_crawler(a.url, rdir, a.sitemap, a.follow_links)
    (rdir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    if rnd >= 2:
        summary["diff_vs_prev"] = _summarize_diff(base)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
