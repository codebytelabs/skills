#!/usr/bin/env bash
# Verify skills, MCP, and rules sync across IDEs on this Mac.
set -euo pipefail

SKILLS_ROOT="${SKILLS_ROOT:-$HOME/skills}"
WINDSURF_MCP="${WINDSURF_MCP:-$HOME/.codeium/windsurf/mcp_config.json}"
CANONICAL_COUNT="$(find "$SKILLS_ROOT" -name 'SKILL.md' -not -path '*/node_modules/*' 2>/dev/null | wc -l | tr -d ' ')"

echo "=== Skills symlinks (expect -> $SKILLS_ROOT) ==="
for path in \
  "$HOME/.cursor/skills" \
  "$HOME/.codeium/windsurf/skills" \
  "$HOME/.gemini/config/plugins/unified-skills-plugin/skills" \
  "$HOME/.codex/skills" \
  "$HOME/.opencode/skills" \
  "$HOME/.lmstudio/skills" \
  "$HOME/ClaudeCode/.claude/skills"; do
  if [ -L "$path" ] && [ "$(readlink "$path")" = "$SKILLS_ROOT" ]; then
    linked_count="$(find -L "$path" -name 'SKILL.md' -not -path '*/node_modules/*' 2>/dev/null | wc -l | tr -d ' ')"
    echo "OK   $path ($linked_count skills)"
  elif [ -e "$path" ]; then
    echo "BAD  $path (not symlinked to $SKILLS_ROOT)"
  else
    echo "MISS $path"
  fi
done

echo
echo "Canonical skill count: $CANONICAL_COUNT"

echo
echo "=== Global rules ==="
if [ -L "$HOME/.codeium/windsurf/memories/global_rules.md" ]; then
  echo "OK   Windsurf global_rules.md -> $(readlink "$HOME/.codeium/windsurf/memories/global_rules.md")"
else
  echo "BAD  Windsurf global_rules.md is not symlinked to ~/skills/rules/global_rules.md"
fi
if [ -f "$HOME/.cursor/rules/vibe-coding-standards.mdc" ]; then
  echo "OK   Cursor user rule: ~/.cursor/rules/vibe-coding-standards.mdc"
else
  echo "MISS Cursor user rule: ~/.cursor/rules/vibe-coding-standards.mdc"
fi
for rule in skill-router auto-skill-dispatch graphify caveman-default token-efficiency ios-sim-auto product-factory frontier-habits anti-ai-slop-ui premium-ui-files; do
  if [ -f "$HOME/.cursor/rules/${rule}.mdc" ]; then
    echo "OK   Cursor user rule: ~/.cursor/rules/${rule}.mdc"
  else
    echo "MISS Cursor user rule: ~/.cursor/rules/${rule}.mdc"
  fi
done

echo
echo "=== MCP sync (source: $WINDSURF_MCP) ==="
for path in \
  "$HOME/.cursor/mcp.json" \
  "$HOME/.lmstudio/mcp.json"; do
  if [ -L "$path" ] && [ "$(readlink "$path")" = "$WINDSURF_MCP" ]; then
    echo "OK   $path -> $WINDSURF_MCP"
  elif [ -e "$path" ]; then
    echo "BAD  $path (not symlinked to Windsurf MCP)"
  else
    echo "MISS $path"
  fi
done

python3 - <<'PY'
import json
import re
from pathlib import Path

home = Path.home()
windsurf = home / ".codeium/windsurf/mcp_config.json"
w_servers = set(json.loads(windsurf.read_text()).get("mcpServers", {}).keys())

def check(label, loader):
    try:
        servers = loader()
    except Exception as exc:
        print(f"BAD  {label}: {exc}")
        return
    only = sorted(servers - w_servers)
    missing = sorted(w_servers - servers)
    if servers == w_servers:
        print(f"OK   {label} ({len(servers)} servers match Windsurf)")
    else:
        print(f"BAD  {label} ({len(servers)} servers)")
        if missing:
            print(f"     missing vs Windsurf: {', '.join(missing)}")
        if only:
            print(f"     extra vs Windsurf: {', '.join(only)}")

check("Codex", lambda: {
    name.strip('"') for name in re.findall(
        r"^\[mcpServers\.([^\]]+)\]", (home / ".codex/config.toml").read_text(), re.M
    )
})
check("Claude Code", lambda: set(json.loads((home / ".claude.json").read_text()).get("mcpServers", {}).keys()))
check("OpenCode", lambda: set(json.loads((home / ".config/opencode/opencode.jsonc").read_text()).get("mcpServers", {}).keys()))

antigravity = home / ".gemini/config/mcp_config.json"
if antigravity.exists() and not antigravity.is_symlink():
    try:
        a = set(json.loads(antigravity.read_text()).get("mcpServers", {}).keys())
        print(f"SKIP Antigravity ({len(a)} servers, independent config)")
    except json.JSONDecodeError:
        print("SKIP Antigravity (independent config, non-JSON or multi-doc file)")
PY

echo
echo "Re-sync MCP from Windsurf: ~/skills/scripts/sync-mcp.sh"
