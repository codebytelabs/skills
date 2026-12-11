---
description: Generate consistent multi-shot character/lookbook/editorial photoshoot prompt series & I2V motion cues using standalone ComfyUI-Photoshoot engine.
---

# /photoshoot — Consistent Character Series Prompt Planner

Read and follow `~/skills/photoshoot/SKILL.md`.

## Quick Execution
1. Announce `[Skill: photoshoot]`.
2. Build or validate a shoot via `python3 ~/skills/photoshoot/scripts/photoshoot.py`:
   - Quick brief -> full series: `python3 ~/skills/photoshoot/scripts/photoshoot.py brief "<brief>" --render --photos 6`
   - Custom JSON via Director: run `director-prompt`, write `shoot.json`, run `validate`, then `render --json`.
3. Optionally render resulting images via `openart-router`, `higgsfield-router`, `fal-generate`, or `http://localhost:3001/models/image`.
