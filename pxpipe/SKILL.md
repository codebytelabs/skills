---
name: pxpipe
description: >-
  Local proxy that renders bulky Claude context (system prompt, tool docs, old
  history) as images to cut input tokens ~38-70% on Fable 5. Setup via npx
  pxpipe-proxy. Use for long Claude Code sessions, context window full, Fable
  cost savings. Triggers /pxpipe, pxpipe proxy, image context, reduce API bill.
od.mode: utility
triggers: pxpipe, pxpipe proxy, image context, anthropic proxy, fable token savings
---

# pxpipe

> Upstream: [teamchong/pxpipe](https://github.com/teamchong/pxpipe)

Renders dense **input** context as PNGs before requests leave your machine. Vision channel reads it; recent turns stay text.

## Quick start (Claude Code)

```bash
npx pxpipe-proxy                                  # 127.0.0.1:47821
ANTHROPIC_BASE_URL=http://127.0.0.1:47821 claude
```

Dashboard: http://127.0.0.1:47821/ — tokens saved, kill switch, model chips.

## When to use

| Use pxpipe | Skip pxpipe |
|------------|---------------|
| Long sessions, huge tool docs | Short chats |
| Fable 5 / default allowlist models | Need byte-exact hex/IDs in imaged blocks |
| Token-dense code/JSON history | Sparse prose-heavy workload |
| Cost-sensitive Claude Code work | Cursor IDE (unless API base overridden) |

## Safety (mandatory)

- **Lossy** on dense verbatim strings: 13/15 hex on Fable, **0/15 on Opus**.
- Keep **IDs, hashes, secrets, exact API keys** in text — never imaged.
- Recent turns stay text automatically.
- Opus/GPT-5.5: opt-in only (`PXPIPE_MODELS`); default Fable + GPT-5.6.
- Byte-exact work → subagent on text-only model (`CLAUDE_CODE_SUBAGENT_MODEL`).

## Config

```bash
PXPIPE_MODELS=claude-fable-5,gpt-5.6   # default
PXPIPE_MODELS=off                     # disable imaging
```

Events log: `~/.pxpipe/events.jsonl`

## vs other token tools

| Tool | Layer |
|------|-------|
| pxpipe | **Transport** — shrinks request payload |
| graphify | **Navigation** — wiki vs reading repo |
| compress | **Memory files** — caveman CLAUDE.md |
| ponytail | **Code output** — less LOC |
| caveman | **Prose output** — terse replies |

Stack: pxpipe (infra) + graphify + ponytail + caveman lite.

## Cursor / Windsurf / Antigravity

These IDEs do not auto-use pxpipe unless you point their Anthropic client at the proxy. Skill documents setup; **Claude Code CLI** is primary target.

Install check:

```bash
curl -sf http://127.0.0.1:47821/ >/dev/null && echo "pxpipe running" || echo "pxpipe not running"
```
