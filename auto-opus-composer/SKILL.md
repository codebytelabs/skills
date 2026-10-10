---
name: auto-opus-composer
description: >-
  Automode-style model routing for Cursor — Opus 4.8 High for planning and
  architecture, Composer 2.5 for implementation, Composer 2.5 Fast for parallel
  mechanical tasks. Use when the user invokes Auto-Opus-Composer, /auto-opus-composer,
  or asks for automode / model switching between Opus and Composer.
od.mode: utility
---

# Auto-Opus-Composer

Cursor-native orchestrator that mimics Windsurf-style automode by **delegating phases to subagents on the right model**, not by switching the main chat model manually.

## How to start

In any Agent chat, type:

```
/auto-opus-composer <your task>
```

Or invoke the subagent:

```
/auto-opus-composer
```

Files live in `~/.cursor/commands/` and `~/.cursor/agents/` (user-global).

## Gears

| Gear | Subagent | Model |
|------|----------|-------|
| Plan | `aoc-planner` | `claude-opus-4-8-thinking-high` |
| Build | `aoc-builder` | `composer-2.5` |
| Burst | `aoc-worker` | `composer-2.5-fast` |

## Limitations (honest)

- Cursor removed **Custom Modes** (2.1+). This workflow uses **slash commands + subagents** instead.
- The main chat model does not auto-switch mid-thread; **subagents** carry the model routing via frontmatter `model:`.
- Subagent `model` may fall back if Max Mode or plan blocks a model — check Cursor Settings → Models.
- Slash commands do not persist for the whole chat unless you re-invoke or use the `auto-opus-composer` subagent.

## Examples

```
/auto-opus-composer Add OAuth login with Google — plan then build
```

```
/auto-opus-composer plan only: evaluate Postgres vs SQLite for this service
```

```
/auto-opus-composer build from handoff: [paste AOC Handoff]
```
