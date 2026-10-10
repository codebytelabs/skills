---
name: frontier-habits-router
description: >-
  Routes to Sol Extra High or Fable 5 behavioral habit skills that upgrade
  cheaper Cursor models without pasting vendor megaprompts. Use for frontier
  habits, Sol habits, Fable habits, make Composer smarter, /frontier-habits.
od.mode: utility
triggers: frontier habits, sol habits, fable habits, upgrade cheap model, composer quality, system prompt habits
---

# Frontier Habits Router

Research-backed: distill **patterns** from public frontier prompts → short skills.  
Do **not** load full leak files into context.

## Route

| Signal | Skill |
|--------|-------|
| Search / cite / verify / verbosity / “be thorough like Sol” | `sol-extra-high-habits` |
| MCP-first silent / prose not bullets / admit error / artifact vs chat | `fable-5-habits` |
| Both / “frontier agent mode” / cheap model hard task | Load **both** SKILL.md (short) |
| Need Fable/Sol **weights** for architecture | Automode planner (`/fable5-composer-fast`, `/gpt55-xhigh-composer-fast`, …) — habits alone aren’t enough |

## Announce

`[Frontier habits: sol | fable | both]`

## Hard rules

1. Never paste `system_prompts_leaks` files into replies or rules.
2. Prefer `~/skills/FRONTIER_HABITS.md` over raw GitHub dumps.
3. Caveman / ponytail still win on tone + code size unless user asks otherwise.
