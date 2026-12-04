#!/usr/bin/env bash
# Bootstrap repo-local AI harness files (VS Code GitHub Copilot, Antigravity .agents, universal AGENTS.md)
# Usage: ~/skills/scripts/init-project-harness.sh [project_root]
set -euo pipefail

SKILLS_ROOT="${SKILLS_ROOT:-$HOME/skills}"
PROJECT_DIR="${1:-$(pwd)}"

if [ ! -d "$PROJECT_DIR" ]; then
  echo "ERROR: Project directory not found: $PROJECT_DIR" >&2
  exit 1
fi

PROJECT_DIR="$(cd "$PROJECT_DIR" && pwd)"
echo "Bootstrapping harness links in: $PROJECT_DIR"

# 1. VS Code GitHub Copilot Chat & Copilot CLI (.github/copilot-instructions.md + .github/prompts/)
mkdir -p "$PROJECT_DIR/.github/prompts"
ln -sf "$SKILLS_ROOT/rules/global_rules.md" "$PROJECT_DIR/.github/copilot-instructions.md"
for wf in "$SKILLS_ROOT"/workflows/*.md; do
  [ -f "$wf" ] || continue
  base="$(basename "$wf" .md)"
  ln -sf "$wf" "$PROJECT_DIR/.github/prompts/${base}.prompt.md"
done
echo "OK   Copilot instructions + prompts -> $PROJECT_DIR/.github/"

# 2. Antigravity project-local (.agents/rules + .agents/workflows)
mkdir -p "$PROJECT_DIR/.agents/rules" "$PROJECT_DIR/.agents/workflows"
ln -sf "$SKILLS_ROOT/rules/global_rules.md" "$PROJECT_DIR/.agents/rules/00-unified-rules.md"
for wf in "$SKILLS_ROOT"/workflows/*.md; do
  [ -f "$wf" ] || continue
  ln -sf "$wf" "$PROJECT_DIR/.agents/workflows/$(basename "$wf")"
done
echo "OK   Antigravity .agents rules + workflows -> $PROJECT_DIR/.agents/"

# 3. Universal AGENTS.md (if not already present)
if [ ! -e "$PROJECT_DIR/AGENTS.md" ]; then
  ln -sf "$SKILLS_ROOT/rules/global_rules.md" "$PROJECT_DIR/AGENTS.md"
  echo "OK   AGENTS.md -> $SKILLS_ROOT/rules/global_rules.md"
else
  echo "SKIP AGENTS.md already exists in $PROJECT_DIR (preserved)"
fi

echo "Done. All repo-local harnesses now share ~/skills rules & workflows."
