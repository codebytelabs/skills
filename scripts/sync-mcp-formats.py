#!/usr/bin/env python3
"""Push Windsurf mcp_config.json into Codex, Claude Code, and OpenCode configs."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HOME = Path.home()
WINDSURF_MCP = Path(sys.argv[1]) if len(sys.argv) > 1 else HOME / ".codeium/windsurf/mcp_config.json"

CODEX_CONFIG = HOME / ".codex/config.toml"
CLAUDE_CONFIG = HOME / ".claude.json"
OPENCODE_CONFIG = HOME / ".config/opencode/opencode.jsonc"


def load_windsurf() -> dict:
    data = json.loads(WINDSURF_MCP.read_text())
    return data.get("mcpServers") or {}


def toml_value(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    if isinstance(value, list):
        inner = ", ".join(toml_value(v) for v in value)
        return f"[ {inner} ]"
    if isinstance(value, dict):
        inner = ", ".join(f"{k} = {toml_value(v)}" for k, v in value.items())
        return f"{{ {inner} }}"
    return '""'


def server_to_toml(name: str, cfg: dict) -> list[str]:
    lines: list[str] = []
    key = name if re.match(r"^[A-Za-z0-9_/-]+$", name) else f'"{name}"'
    lines.append(f"[mcpServers.{key}]")

    for field in ("command", "url", "disabled", "registry", "fromGalleryId"):
        if field in cfg:
            lines.append(f"{field} = {toml_value(cfg[field])}")

    if "args" in cfg:
        args = ", ".join(toml_value(a) for a in cfg["args"])
        lines.append(f"args = [ {args} ]")

    env = cfg.get("env") or {}
    if env:
        env_inner = ", ".join(f"{k} = {toml_value(v)}" for k, v in env.items())
        lines.append(f"env = {{ {env_inner} }}")

    disabled_tools = cfg.get("disabledTools")
    if disabled_tools:
        tools = ", ".join(toml_value(t) for t in disabled_tools)
        lines.append(f"disabledTools = [ {tools} ]")

    lines.append("")
    return lines


def sync_codex(servers: dict) -> None:
    if not CODEX_CONFIG.exists():
        print("SKIP Codex (no ~/.codex/config.toml)")
        return

    lines = CODEX_CONFIG.read_text().splitlines()
    prefix: list[str] = []
    suffix: list[str] = []
    in_mcp = False

    for line in lines:
        if line.startswith("[mcpServers"):
            in_mcp = True
            continue
        if in_mcp:
            if line.startswith("[") and not line.startswith("[mcpServers"):
                in_mcp = False
                suffix.append(line)
            continue
        if not in_mcp and not suffix:
            prefix.append(line)
        else:
            suffix.append(line)

    blocks: list[str] = []
    for name, cfg in servers.items():
        blocks.extend(server_to_toml(name, cfg))

    body = "\n".join(prefix).rstrip()
    tail = "\n".join(suffix).strip()
    out = body + "\n\n" + "\n".join(blocks)
    if tail:
        out += tail + "\n"
    else:
        out += "\n"

    CODEX_CONFIG.write_text(out)
    print(f"OK   Codex ({len(servers)} servers) -> {CODEX_CONFIG}")


def to_claude_server(cfg: dict) -> dict:
    out = dict(cfg)
    out.pop("registry", None)
    if "url" in out:
        out.setdefault("type", "http")
    else:
        out.setdefault("type", "stdio")
    out.setdefault("env", {})
    return out


def sync_claude(servers: dict) -> None:
    if not CLAUDE_CONFIG.exists():
        print("SKIP Claude Code (no ~/.claude.json)")
        return

    data = json.loads(CLAUDE_CONFIG.read_text())
    data["mcpServers"] = {name: to_claude_server(cfg) for name, cfg in servers.items()}
    CLAUDE_CONFIG.write_text(json.dumps(data, indent=2) + "\n")
    print(f"OK   Claude Code ({len(servers)} servers) -> {CLAUDE_CONFIG}")


def sync_opencode(servers: dict) -> None:
    OPENCODE_CONFIG.parent.mkdir(parents=True, exist_ok=True)
    if OPENCODE_CONFIG.exists():
        try:
            data = json.loads(OPENCODE_CONFIG.read_text())
        except json.JSONDecodeError:
            data = {"$schema": "https://opencode.ai/config.json"}
    else:
        data = {"$schema": "https://opencode.ai/config.json"}

    data["mcpServers"] = servers
    OPENCODE_CONFIG.write_text(json.dumps(data, indent=2) + "\n")
    print(f"OK   OpenCode ({len(servers)} servers) -> {OPENCODE_CONFIG}")


def main() -> None:
    servers = load_windsurf()
    if not servers:
        raise SystemExit(f"No mcpServers found in {WINDSURF_MCP}")

    sync_codex(servers)
    sync_claude(servers)
    sync_opencode(servers)


if __name__ == "__main__":
    main()
