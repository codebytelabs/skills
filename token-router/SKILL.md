---
name: token-router
description: >-
  Master router for token and context efficiency. Routes to ponytail (minimal
  code), caveman (terse prose), graphify (codebase wiki), compress (memory
  files), context-engineering (grep/chunk), pxpipe (proxy for long sessions),
  sequential-thinking, deep-research. Use for save tokens, context limit,
  reduce cost, token efficiency, or /token-router.
od.mode: utility
triggers: token router, save tokens, context limit, reduce cost, token efficiency
---

# Token Router

> Read this when user cares about **tokens, cost, or context** — or task is large/long-running.

## Classify first

| Task type | Primary | Secondary |
|-----------|---------|-----------|
| Write/edit **code** | `ponytail` | `context-engineering`, `graphify` |
| **Chat prose** only | `caveman` (lite default) | — |
| **CLAUDE.md** / memory / todos | `compress` | `caveman` |
| **Codebase** explore / arch | `graphify` | `context-engineering` |
| **Long Claude Code** session, Fable | `pxpipe` | `ponytail` |
| **Ambiguous / high-stakes** before code | `sequential-thinking-workflow` | `ponytail` |
| **Unknown facts** / compare options | `deep-research-agent` | then implement |
| PR / commit terse | `caveman-review` / `caveman-commit` | — |

## Rules

1. **Never sacrifice** security, destructive-op clarity, validation at trust boundaries, accessibility — ponytail + caveman both exempt these.
2. **Caveman ≠ ponytail**: caveman compresses **words**; ponytail minimizes **code** via YAGNI ladder. Benchmark: caveman can *increase* agentic tokens (+7%); ponytail cuts LOC −54%, tokens −22%.
3. **pxpipe** is infrastructure — install proxy once; not a chat skill. IDs/hashes/secrets stay **text** (lossy on Opus).
4. **graphify** once per chat for arch; **compress** only on memory files user owns.
5. Announce: `[Token: primary + secondary]`

## Manifest

Full table: `~/skills/TOKEN_SKILLS.md`

## Session defaults (already on in Cursor)

- `caveman-default.mdc` — lite prose
- `graphify.mdc` — wiki first
- `token-efficiency.mdc` — ponytail ladder + grep habits

No slash needed unless user wants `/ponytail full` or `/pxpipe` setup help.
