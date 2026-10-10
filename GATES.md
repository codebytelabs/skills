# Gates: habits + design + 3D skill audit

Scope: Research whether fable-5-habits needs an update, pick best brand-design and 3D-render skills, install/update the arsenal, report with re-measured counts.

- [x] G1: Frontier/fable habits compared to current public sources and a keep/update/replace verdict is written
  EVIDENCE: Keep+update. Compared FRONTIER_HABITS.md + fable-5-habits vs obra/superpowers (282171 stars, 2026-09-06 GitHub) and addyosmani agent-skills comparison. Superpowers = SDLC not Fable chat habits. Updated SKILL section 8.

- [x] G2: Existing brand-factory / design / 3D skill folders inventoried (counts from disk)
  CHECK: python3 -c "from pathlib import Path; print('ok', sum(1 for p in (Path.home()/'skills').iterdir() if p.is_dir() and (p/'SKILL.md').exists()))"
  EXPECT: ok
  EVIDENCE: ok 327

- [x] G3: At least two independent sources cited for brand-kit and 3D-render skill recommendations
  EVIDENCE: Brand: DTM-repo/skills (ron-draper README), arnabbagxd/Brand-building-skills README, existing BRAND_FACTORY.md. 3D: Higgsfield generate_3d MCP schema; mfranzon/render README; fal-ai-community/skills fal-regenerate-3d; snyk.io 3D Claude skills article; kevinbadi/blender-skills (optional, not installed).

- [x] G4: Needed skills installed under ~/skills with SKILL.md present; Cline symlink if new
  CHECK: test -f "$HOME/skills/fable-5-habits/SKILL.md" && test -f "$HOME/skills/brand-factory/SKILL.md" && test -f "$HOME/skills/brandkit/SKILL.md" && echo brand_ok
  EXPECT: brand_ok
  EVIDENCE: brand_ok

- [x] G5: Dispatch/manifest updated for any newly installed or re-routed skills
  CHECK: grep -E "watch|brand-factory|fable-5" "$HOME/.cursor/rules/auto-skill-dispatch.mdc" "$HOME/skills/CORE_SKILLS.md" | wc -l | awk '{print ($1>=3)?"dispatch_ok":"dispatch_fail"}'
  EXPECT: dispatch_ok
  EVIDENCE: dispatch_ok

- [x] G6: Final summary re-measures file counts from disk, not memory
  CHECK: python3 -c "from pathlib import Path; print('skills_with_md', sum(1 for p in (Path.home()/'skills').iterdir() if p.is_dir() and (p/'SKILL.md').exists()))"
  EXPECT: skills_with_md
  EVIDENCE: skills_with_md 327
