---
name: auto-fable-composer
description: >-
  Automode-style model routing for Cursor — Fable 5 High for planning and
  architecture, Composer 2.5 for implementation, Composer 2.5 Fast for parallel
  mechanical tasks. Use when the user invokes Auto-Fable-Composer,
  /auto-fable-composer, or asks for Fable + Composer automode routing.
od.mode: utility
---

# Auto-Fable-Composer

Cursor-native orchestrator: **Fable plans, Composer builds, Fast workers parallelize.**

## How to start

```
/auto-fable-composer <your task>
```

Files: `~/.cursor/commands/` and `~/.cursor/agents/` (user-global).

## Gears

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `afc-planner` | `claude-fable-5-thinking-high` |
| Build | `afc-builder` | `composer-2.5` |
| Burst | `afc-worker` | `composer-2.5-fast` |

## Examples

```
/auto-fable-composer Design and build a settings page with dark mode
/auto-fable-composer plan only: API pagination strategy for listings
/auto-fable-composer build from handoff: [paste AFC Handoff]
```
