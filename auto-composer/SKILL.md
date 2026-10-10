---
name: auto-composer
description: >-
  Composer-only automode for Cursor — Composer 2.5 for planning and build,
  Composer 2.5 Fast for parallel mechanical tasks. No Opus or Fable. Use with
  /auto-composer or when the user wants a Composer-only agent stack.
od.mode: utility
---

# Auto-Composer

Composer-only orchestrator: **Composer 2.5 plans and builds, Composer 2.5 Fast parallelizes.**

## How to start

```
/auto-composer <your task>
```

## Gears

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `ac-planner` | `composer-2.5` |
| Build | `ac-builder` | `composer-2.5` |
| Burst | `ac-worker` | `composer-2.5-fast` |

## Examples

```
/auto-composer Fix the login redirect bug and add a regression test
/auto-composer plan only: folder structure for the new billing module
/auto-composer build from handoff: [paste AC Handoff]
```

## When to use

- Default daily driver when you want speed and lower cost
- No Max Mode / frontier model needed
- Use `/auto-opus-composer` or `/auto-fable-composer` when planning needs deeper reasoning
