#!/usr/bin/env python3
"""Canonical cross-harness sync engine for ~/skills.

Compiles ~/skills/rules/global_rules.md from ~/skills/rules/mdc/*.mdc,
regenerates SKILLS_INDEX.md and llms.txt, and symlinks skills, rules, and
workflows across Antigravity, Cursor, Windsurf, Claude Code, VS Code
(Cline/Roo), OpenCode, Codex, and LM Studio.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HOME = Path.home()
SKILLS_ROOT = Path(os.environ.get("SKILLS_ROOT", HOME / "skills")).resolve()
RULES_MDC_DIR = SKILLS_ROOT / "rules" / "mdc"
GLOBAL_RULES_PATH = SKILLS_ROOT / "rules" / "global_rules.md"
WORKFLOWS_DIR = SKILLS_ROOT / "workflows"

# Ordered compilation sequence so highest-signal routing and discipline rules
# sit at the top of global_rules.md where all harnesses weight them heavily.
MDC_COMPILE_ORDER = [
    "skill-router.mdc",
    "auto-skill-dispatch.mdc",
    "ecc-engineering.mdc",
    "token-efficiency.mdc",
    "caveman-default.mdc",
    "graphify.mdc",
    "frontier-habits.mdc",
    "anti-ai-slop-ui.mdc",
    "premium-ui-files.mdc",
    "product-factory.mdc",
    "ios-sim-auto.mdc",
    "vibe-coding-standards.mdc",
    "agentmemory.mdc",
]

# Whole-directory skill symlinks (-> ~/skills)
SKILL_DIR_LINKS = [
    HOME / ".cursor" / "skills",
    HOME / ".codeium" / "windsurf" / "skills",
    HOME / ".claude" / "skills",
    HOME / "ClaudeCode" / ".claude" / "skills",
    HOME / ".gemini" / "config" / "plugins" / "unified-skills-plugin" / "skills",
    HOME / ".codex" / "skills",
    HOME / ".opencode" / "skills",
    HOME / ".config" / "opencode" / "skills",
    HOME / ".lmstudio" / "skills",
    HOME / ".roo" / "skills",
]

# Directories that store per-skill symlinks (<dir>/<skill> -> ~/skills/<skill>)
PER_SKILL_LINK_DIRS = [
    HOME / ".agents" / "skills",
    HOME / ".cline" / "skills",
]

# Global rule symlinks (-> ~/skills/rules/global_rules.md)
GLOBAL_RULE_LINKS = [
    HOME / ".gemini" / "GEMINI.md",
    HOME / ".codeium" / "windsurf" / "memories" / "global_rules.md",
    HOME / ".claude" / "rules" / "00-unified-rules.md",
    HOME / ".clinerules" / "00-unified-rules.md",
    HOME / ".roo" / "rules" / "00-unified-rules.md",
    HOME / ".config" / "opencode" / "AGENTS.md",
    HOME / ".codex" / "AGENTS.md",
    HOME / ".AGENTS.md",
]

# Workflow / slash-command directories (each *.md in ~/skills/workflows symlinked)
WORKFLOW_TARGETS = [
    HOME / ".gemini" / "config" / "workflows",
    HOME / ".gemini" / "config" / "global_workflows",
    HOME / ".cursor" / "commands",
    HOME / ".claude" / "commands",
    HOME / ".roo" / "commands",
]


def strip_frontmatter(text: str) -> str:
    """Remove leading YAML frontmatter from an .mdc rule file."""
    match = re.match(r"^---\s*\n.*?\n---\s*\n?", text, re.DOTALL)
    return text[match.end():].strip() if match else text.strip()


def trim_redundant_vibe_sections(body: str) -> str:
    """Drop duplicated legacy skill table & CLAUDE.md template when compiling global_rules.md."""
    # Remove Section 1.2 Declared Skills giant table (superseded by skill-router + auto-skill-dispatch)
    body = re.sub(
        r"#### Declared Skills for This Project.*?#### Skills Usage Rules",
        "#### Skills Usage Rules",
        body,
        flags=re.DOTALL,
    )
    # Remove Section 13 CLAUDE.md template boilerplate to keep global prompt lean
    body = re.sub(
        r"## 13\. CLAUDE\.md Template.*?(?=\n---\n\n> \*\*Rule priority\*\*)",
        "",
        body,
        flags=re.DOTALL,
    )
    return body.strip()


def compile_global_rules(dry_run: bool = False) -> None:
    """Compile ~/skills/rules/global_rules.md from ~/skills/rules/mdc/*.mdc."""
    if not RULES_MDC_DIR.is_dir():
        raise FileNotFoundError(f"Missing canonical rules dir: {RULES_MDC_DIR}")

    available = {p.name: p for p in RULES_MDC_DIR.glob("*.mdc")}
    ordered = [name for name in MDC_COMPILE_ORDER if name in available]
    extras = sorted(name for name in available if name not in ordered)

    sections = [
        "# Unified Agent Rules & Smart Skill Router",
        "",
        "> **Canonical source:** `~/skills/rules/global_rules.md` (compiled from `~/skills/rules/mdc/*.mdc`).",
        "> Synced across Antigravity, Cursor, Windsurf, Claude Code, VS Code (Cline/Roo), OpenCode, and Codex.",
        "> Regenerate & sync all harnesses anytime: `python3 ~/skills/scripts/sync-harnesses.py`",
    ]

    for name in ordered + extras:
        body = strip_frontmatter(available[name].read_text(encoding="utf-8", errors="replace"))
        if name == "vibe-coding-standards.mdc":
            body = trim_redundant_vibe_sections(body)
        if not body:
            continue
        sections.extend(["", "---", "", f"<!-- source: rules/mdc/{name} -->", "", body])

    compiled = "\n".join(sections).rstrip() + "\n"
    if dry_run:
        print(f"[dry-run] Would compile {GLOBAL_RULES_PATH} ({len(compiled)} bytes)")
        return

    GLOBAL_RULES_PATH.parent.mkdir(parents=True, exist_ok=True)
    GLOBAL_RULES_PATH.write_text(compiled, encoding="utf-8")
    print(f"OK   Compiled {GLOBAL_RULES_PATH} ({len(compiled)} bytes from {len(ordered) + len(extras)} .mdc modules)")


def ensure_symlink(source: Path, target: Path, dry_run: bool = False, overwrite_regular: bool = True) -> str:
    """Create or verify a symlink target -> source, backing up non-symlink files."""
    if target.is_symlink():
        if target.resolve() == source.resolve():
            return "same"
        if dry_run:
            return "relink"
        target.unlink()
    elif target.exists():
        if not overwrite_regular:
            return "skip-existing"
        if dry_run:
            return "backup-and-link"
        stamp = datetime.now().strftime("%Y%m%d%H%M%S")
        backup = target.with_name(f"{target.name}.bak-{stamp}")
        shutil.move(str(target), str(backup))
        print(f"BAK  {target} -> {backup}")

    if dry_run:
        return "link"

    target.parent.mkdir(parents=True, exist_ok=True)
    target.symlink_to(source)
    return "linked"


def sync_cursor_mdc(dry_run: bool = False) -> None:
    """Symlink all canonical .mdc files into ~/.cursor/rules/."""
    cursor_rules = HOME / ".cursor" / "rules"
    for mdc in sorted(RULES_MDC_DIR.glob("*.mdc")):
        status = ensure_symlink(mdc, cursor_rules / mdc.name, dry_run=dry_run)
        if status != "same":
            print(f"OK   Cursor rule {mdc.name} ({status})")


def sync_per_skill_links(target_dir: Path, dry_run: bool = False) -> None:
    """Ensure a per-skill symlink directory contains links for every skill in ~/skills."""
    if target_dir.is_symlink():
        return
    if not target_dir.exists():
        if not dry_run:
            target_dir.mkdir(parents=True, exist_ok=True)

    added = 0
    for entry in sorted(SKILLS_ROOT.iterdir()):
        if not entry.is_dir() or entry.name.startswith("."):
            continue
        if not (entry / "SKILL.md").is_file():
            continue
        link_path = target_dir / entry.name
        if not link_path.exists() and not link_path.is_symlink():
            if not dry_run:
                link_path.symlink_to(entry)
            added += 1
    print(f"OK   {target_dir} synced ({added} new skill links)")


def sync_workflows(dry_run: bool = False) -> None:
    """Symlink canonical workflows into Antigravity, Cursor, Claude Code, and Roo."""
    if not WORKFLOWS_DIR.is_dir():
        return
    workflows = sorted(WORKFLOWS_DIR.glob("*.md"))
    for target_dir in WORKFLOW_TARGETS:
        linked = 0
        skipped = 0
        for wf in workflows:
            res = ensure_symlink(wf, target_dir / wf.name, dry_run=dry_run, overwrite_regular=False)
            if res in ("linked", "relink", "link"):
                linked += 1
            elif res == "skip-existing":
                skipped += 1
        print(f"OK   Workflows -> {target_dir} ({linked} linked, {skipped} custom preserved)")


def run_index_generator(dry_run: bool = False) -> None:
    """Rebuild SKILLS_INDEX.md and llms.txt via gen_index.py."""
    gen_script = SKILLS_ROOT / "scripts" / "gen_index.py"
    if not gen_script.is_file():
        return
    if dry_run:
        print(f"[dry-run] Would run {gen_script}")
        return
    subprocess.run([sys.executable, str(gen_script)], check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync ~/skills rules, skills, and workflows across harnesses.")
    parser.add_argument("--dry-run", action="store_true", help="Print planned changes without modifying files.")
    args = parser.parse_args()

    compile_global_rules(dry_run=args.dry_run)
    run_index_generator(dry_run=args.dry_run)

    print("\n=== Syncing skills directories ===")
    for target in SKILL_DIR_LINKS:
        res = ensure_symlink(SKILLS_ROOT, target, dry_run=args.dry_run)
        print(f"OK   {target} -> {SKILLS_ROOT} ({res})")
    for target_dir in PER_SKILL_LINK_DIRS:
        sync_per_skill_links(target_dir, dry_run=args.dry_run)

    print("\n=== Syncing Cursor .mdc modules & universal global rules ===")
    sync_cursor_mdc(dry_run=args.dry_run)
    for target in GLOBAL_RULE_LINKS:
        res = ensure_symlink(GLOBAL_RULES_PATH, target, dry_run=args.dry_run)
        print(f"OK   {target} -> {GLOBAL_RULES_PATH} ({res})")

    print("\n=== Syncing workflows / slash commands ===")
    sync_workflows(dry_run=args.dry_run)

    print("\nSync complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
