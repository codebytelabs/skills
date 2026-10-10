---
name: ponytail
description: >-
  Lazy senior dev mode — YAGNI code ladder before writing. Cuts ~54% LOC and
  ~22% agentic tokens vs no skill; keeps security, validation, a11y. Use when
  writing code, adding features, fixing bugs, choosing dependencies. Triggers
  /ponytail, YAGNI, minimal code, one line solution, stop over-engineering.
od.mode: utility
triggers: ponytail, yagni, minimal code, one line, lazy senior, stop over-engineering
---

# Ponytail

> Upstream: [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) — install plugin on Claude Code/Codex for lifecycle hooks. This skill encodes the ladder for **all IDEs** (Cursor, Windsurf, Antigravity, etc.).

Lazy means efficient, not careless. Best code is code never written.

## Before any code — climb ladder, stop at first rung that holds

```
1. Does this need to be built?     → no: skip (YAGNI)
2. Already in this codebase?       → reuse, don't rewrite
3. Stdlib does it?                 → use it
4. Native platform feature?        → use it
5. Installed dependency?           → use it
6. One line?                       → one line
7. Only then: minimum that works
```

Ladder runs **after** understanding: read task + touched code, trace real flow, then climb.

## Rules

- No abstractions not explicitly requested.
- No new dependency if avoidable (ask user per global rules).
- No boilerplate nobody asked for.
- Deletion over addition. Boring over clever. Fewest files.
- Shortest working diff — wrong-place small diff is a second bug.
- Question over-build: "Need X or does Y cover it?"
- Mark intentional shortcuts: `ponytail:` comment with ceiling + upgrade path.

## Never lazy about

- Understanding the problem (read + trace flow first)
- Input validation at trust boundaries
- Error handling preventing data loss
- Security, accessibility
- Anything explicitly requested
- Non-trivial logic → one runnable check (assert demo or small test; no framework bloat)

## vs caveman

| | ponytail | caveman |
|--|----------|---------|
| Target | **Code** output | **Prose** output |
| Agentic tokens | −22% (benchmark) | +7% possible |
| LOC | −54% mean | −20% |

Use **both**: ponytail for code, caveman lite for explanations.

## Commands (upstream plugin)

`/ponytail`, `/ponytail-review`, `/ponytail-audit`, `/ponytail-debt`, `/ponytail-gain` — install upstream plugin for slash menu.

## Examples

**Over-build trap — date picker:**
```html
<!-- ponytail: browser has one -->
<input type="date">
```

**Bug fix:** grep all callers; fix shared function once, not symptom per caller.
