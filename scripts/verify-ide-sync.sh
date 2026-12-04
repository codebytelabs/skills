#!/usr/bin/env bash
# Verify skills, MCP, rules, and workflows sync across all harnesses on this Mac.
set -euo pipefail

SKILLS_ROOT="${SKILLS_ROOT:-$HOME/skills}"
WINDSURF_MCP="${WINDSURF_MCP:-$HOME/.codeium/windsurf/mcp_config.json}"
GLOBAL_RULES="$SKILLS_ROOT/rules/global_rules.md"
CANONICAL_COUNT="$(find "$SKILLS_ROOT" -maxdepth 2 -name 'SKILL.md' -not -path '*/node_modules/*' 2>/dev/null | wc -l | tr -d ' ')"

echo "=== Skills symlinks (expect -> $SKILLS_ROOT) ==="
for path in \
  "$HOME/.cursor/skills" \
  "$HOME/.codeium/windsurf/skills" \
  "$HOME/.claude/skills" \
  "$HOME/ClaudeCode/.claude/skills" \
  "$HOME/.gemini/config/plugins/unified-skills-plugin/skills" \
  "$HOME/.codex/skills" \
  "$HOME/.opencode/skills" \
  "$HOME/.config/opencode/skills" \
  "$HOME/.lmstudio/skills" \
  "$HOME/.roo/skills"; do
  if [ -L "$path" ] && [ "$(readlink "$path")" = "$SKILLS_ROOT" ]; then
    echo "OK   $path"
  elif [ -e "$path" ]; then
    echo "BAD  $path (not symlinked to $SKILLS_ROOT)"
  else
    echo "MISS $path"
  fi
done

echo
echo "Canonical top-level skill count: $CANONICAL_COUNT"

echo
echo "=== Universal Global Rules (expect -> $GLOBAL_RULES) ==="
for rule_link in \
  "$HOME/.gemini/GEMINI.md" \
  "$HOME/.codeium/windsurf/memories/global_rules.md" \
  "$HOME/.claude/rules/00-unified-rules.md" \
  "$HOME/.clinerules/00-unified-rules.md" \
  "$HOME/.roo/rules/00-unified-rules.md" \
  "$HOME/.config/opencode/AGENTS.md" \
  "$HOME/.codex/AGENTS.md" \
  "$HOME/.AGENTS.md"; do
  if [ -L "$rule_link" ] && [ "$(readlink "$rule_link")" = "$GLOBAL_RULES" ]; then
    echo "OK   $rule_link"
  elif [ -e "$rule_link" ]; then
    echo "BAD  $rule_link (not symlinked to $GLOBAL_RULES)"
  else
    echo "MISS $rule_link"
  fi
done

echo
echo "=== Cursor modular .mdc symlinks ==="
for mdc in "$SKILLS_ROOT"/rules/mdc/*.mdc; do
  name="$(basename "$mdc")"
  target="$HOME/.cursor/rules/$name"
  if [ -L "$target" ] && [ "$(readlink "$target")" = "$mdc" ]; then
    echo "OK   $target"
  else
    echo "BAD  $target"
  fi
done

echo
echo "=== Workflows sync ==="
for wf_dir in \
  "$HOME/.gemini/config/workflows" \
  "$HOME/.gemini/config/global_workflows" \
  "$HOME/.cursor/commands" \
  "$HOME/.claude/commands" \
  "$HOME/.roo/commands"; do
  count="$(find -L "$wf_dir" -maxdepth 1 -name '*.md' 2>/dev/null | wc -l | tr -d ' ')"
  echo "OK   $wf_dir ($count workflows)"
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

echo
echo "Re-sync everything from ~/skills: python3 ~/skills/scripts/sync-harnesses.py"
