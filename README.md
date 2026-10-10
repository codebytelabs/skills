# 🧠 Unified Skills Library

> **Canonical source of truth for all AI agent skills.**
> This single directory is symlinked into every IDE and agent tool —
> any file created here is instantly available everywhere.

---

## 📍 Central Location

```
~/skills/                          ← This directory (canonical)
```

### Symlinked IDE Paths

| IDE / Tool | Path | Type |
|---|---|---|
| Windsurf | `~/.codeium/windsurf/skills` | symlink → `~/skills` |
| ClaudeCode | `~/ClaudeCode/.claude/skills` | symlink → `~/skills` |
| Antigravity | `~/.gemini/config/plugins/unified-skills-plugin/skills` | symlink → `~/skills` |
| Cursor | `~/.cursor/skills` | symlink → `~/skills` |
| OpenCode | `~/.opencode/skills` | symlink → `~/skills` |
| Codex | `~/.codex/skills` | symlink → `~/skills` |
| LMStudio | `~/.lmstudio/skills` | symlink → `~/skills` |
| Any other tool | Point to `~/skills` | — |

### Rules & MCP

| Asset | Source of truth | Synced to |
|---|---|---|
| Global rules | `~/skills/rules/global_rules.md` | Cursor (`~/.cursor/rules/vibe-coding-standards.mdc`), Windsurf (symlink) |
| iOS Simulator auto-test | `~/skills/ios-sim-auto` + `serve-sim`; Cursor rule `ios-sim-auto.mdc` | All IDEs via skills symlink; Cursor alwaysApply rule |
| Product Factory | `~/skills/product-factory` + `PRODUCT_FACTORY.md`; rule `product-factory.mdc` | Addy + gstack packs; `/ship-product` |
| Auto skill dispatch | `~/.cursor/rules/auto-skill-dispatch.mdc` + `skill-router.mdc` | Max auto routing without slash commands |
| Award / anti-slop UI | `~/skills/premium-ui` + `AWARD_UI.md`; rule `anti-ai-slop-ui.mdc` | Thesis before code; `/premium-ui` |
| MCP servers | `~/.codeium/windsurf/mcp_config.json` | Cursor, LMStudio (symlinks), Codex, Claude Code, OpenCode (via script). **Antigravity excluded.** |

Sync MCP after editing Windsurf config:

```bash
~/skills/scripts/sync-mcp.sh
```

Verify everything with:

```bash
~/skills/scripts/verify-ide-sync.sh
```

> **Adding a new IDE?** Just symlink its skills folder to `~/skills`:
> ```bash
> ln -s ~/skills /path/to/your/ide/skills
> ```

---

## 📖 Lookup Files (for agents & IDEs)

| File | Purpose |
|---|---|
| `Cursor_Customizations.md` | Cursor-only setup: automode commands, subagents, MCP sync, rules |
| `SKILLS_INDEX.md` | Human-readable table of all skills, grouped by category, with trigger phrases — load this at session start for fast lookup |
| `llms.txt` | LLM-native one-line-per-skill format: `folder \| name \| description \| triggers` |
| `AGENTS.md` | Daemon plumbing rules for how skills are discovered and loaded |

**Recommended agent startup sequence:**
1. Load `llms.txt` or `SKILLS_INDEX.md` to build a skill lookup map
2. When a task matches a skill trigger, read that skill's `SKILL.md` for full instructions
3. Execute the skill workflow

---

## 📁 Structure

Each skill is a folder containing:
```
skill-name/
├── SKILL.md         ← Required: frontmatter (name, description, triggers) + instructions
├── assets/          ← Optional: templates, reference files
├── examples/        ← Optional: usage examples
├── scripts/         ← Optional: helper scripts
└── references/      ← Optional: docs, checklists
```

### SKILL.md Frontmatter Format
```yaml
---
name: human-readable-skill-name
description: One sentence describing what this skill does
triggers: "keyword1", "keyword2", "trigger phrase"
od.category: category-name
od.mode: utility
---
```

---

## ➕ Adding a New Skill

1. Create a folder in `~/skills/`:
   ```bash
   mkdir ~/skills/my-new-skill
   ```
2. Create `~/skills/my-new-skill/SKILL.md` with the frontmatter above
3. **That's it.** It's instantly available in Windsurf, ClaudeCode, Antigravity, and any other symlinked tool
4. Re-run the index generator to update `SKILLS_INDEX.md` and `llms.txt`:
   ```bash
   python3 ~/skills/scripts/gen_index.py
   ```

---

## 📊 Stats

- **Total skills:** 205
- **Last synced:** 2026-05-17

---

## 🔗 Symlink Setup Reference

```bash
# Verify symlinks are working
ls -la ~/.codeium/windsurf/skills
ls -la ~/ClaudeCode/.claude/skills

# Add a new IDE (example: Cursor)
ln -s ~/skills ~/.cursor/skills

# Rebuild the index after adding new skills
python3 ~/skills/scripts/gen_index.py

# Check all three paths see the same count
ls -1d ~/skills/*/ | wc -l
ls -1d ~/.codeium/windsurf/skills/*/ | wc -l
ls -1d ~/ClaudeCode/.claude/skills/*/ | wc -l
```

---

## 🗑️ Backup Locations

The original directories were backed up before symlinking:
- `~/.codeium/windsurf/skills.bak` ← original Windsurf skills
- `~/ClaudeCode/.claude/skills.bak` ← original ClaudeCode skills
- `~/.codex/skills.bak` ← original Codex skills
- `~/.lmstudio/skills.bak` ← original LMStudio skills

Safe to delete once you've verified everything works:
```bash
rm -rf ~/.codeium/windsurf/skills.bak
rm -rf ~/ClaudeCode/.claude/skills.bak
rm -rf ~/.codex/skills.bak
rm -rf ~/.lmstudio/skills.bak
```

---

## 📋 Skill Categories

See `SKILLS_INDEX.md` for the full categorized list. Quick reference:

| Category | Skills |
|---|---|
| Agents & Automation | `deep-research-agent`, `auto-refactor-agent`, `proactive-auto-execution`, `subagent-driven-development`, `error-recovery-loop` |
| Frontend & Design | `frontend-design`, `ui-ux-pro-max`, `gpt-taste`, `taste-skill`, `stitch-skill`, `shadcn-ui` |
| Trading & Quant | `quant-analyst`, `quant`, `risk`, `regime`, `trade`, `review-trades`, `trading-signal`, `backtest-expert` |
| Media Generation | `fal-generate`, `imagegen`, `venice-video`, `sora`, `remotion`, `fal-video-edit` |
| Documents & Slides | `docx`, `pptx`, `pdf`, `slides`, `minimax-pdf` |
| Code Quality | `caveman-review`, `code-review-guidelines`, `security-review`, `debugging-systematic`, `testing-and-tdd` |
| Crypto | `crypto-bd-agent`, `crypto-com-app`, `crypto-com-exchange`, `crypto-market-rank`, `ctf-crypto` |
| 3D & Shaders | `threejs`, `shader-dev`, `fal-3d`, `mockup-device-3d` |
| GSAP & Animation | `gsap-core`, `gsap-react`, `gsap-scrolltrigger`, `gsap-timeline`, `framer-motion` |
| Figma | `figma-use`, `figma-generate-design`, `figma-implement-design`, `figma-generate-library` |
