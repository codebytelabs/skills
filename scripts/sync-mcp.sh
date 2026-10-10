#!/usr/bin/env bash
# Sync MCP servers from Windsurf (source of truth) to all other IDEs except Antigravity.
set -euo pipefail

WINDSURF_MCP="${WINDSURF_MCP:-$HOME/.codeium/windsurf/mcp_config.json}"
SKILLS_ROOT="${SKILLS_ROOT:-$HOME/skills}"

if [[ ! -f "$WINDSURF_MCP" ]]; then
  echo "ERROR: Windsurf MCP config not found at $WINDSURF_MCP" >&2
  exit 1
fi

link_json_mcp() {
  local target="$1"
  local label="$2"
  local dir
  dir="$(dirname "$target")"
  mkdir -p "$dir"

  if [[ -e "$target" && ! -L "$target" ]]; then
    mv "$target" "${target}.bak.$(date +%Y%m%d%H%M%S)"
    echo "Backed up $label -> ${target}.bak.*"
  elif [[ -L "$target" ]]; then
    rm "$target"
  fi

  ln -sf "$WINDSURF_MCP" "$target"
  echo "OK   $label -> $WINDSURF_MCP"
}

echo "=== MCP sync (source: $WINDSURF_MCP) ==="
echo

echo "--- JSON symlinks ---"
link_json_mcp "$HOME/.cursor/mcp.json" "Cursor"
link_json_mcp "$HOME/.lmstudio/mcp.json" "LMStudio"

echo
echo "--- Format-specific sync (Codex, Claude Code, OpenCode) ---"
python3 "$SKILLS_ROOT/scripts/sync-mcp-formats.py" "$WINDSURF_MCP"

echo
echo "Skipped: Antigravity (~/.gemini/config/mcp_config.json)"
echo "Done. Restart IDEs to pick up MCP changes."
