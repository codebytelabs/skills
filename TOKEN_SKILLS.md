# Token & Context Skills Manifest

> Compact routing for minimum tokens **without** losing quality.  
> Master router: `token-router` / `/token-router`  
> Cursor always-on: `~/.cursor/rules/token-efficiency.mdc` + `caveman-default.mdc` + `graphify.mdc`

Path: `~/skills/<folder>/SKILL.md`

---

## Always-on (rules — no slash)

| Layer | Mechanism | Saves |
|-------|-----------|-------|
| Prose | `caveman-default.mdc` → lite | Output tokens |
| Codebase nav | `graphify.mdc` | Input tokens (wiki vs raw files) |
| Retrieval | `token-efficiency.mdc` habits | Input tokens (grep/chunk) |
| Code writes | `token-efficiency.mdc` → ponytail ladder | Output LOC + agentic tokens |

---

## On-demand skills

| When | Skill / Command |
|------|-----------------|
| **Any** token/context question | `token-router` / `/token-router` |
| Writing or editing **code** | `ponytail` / `/ponytail` |
| Compress CLAUDE.md / memory | `compress` / `/compress` |
| Large codebase exploration | `context-engineering` |
| Long Claude Code / Fable session (proxy) | `pxpipe` / `/pxpipe` |
| Complex multi-step problem before code | `sequential-thinking-workflow` |
| Unknown topic — need sources first | `deep-research-agent` |
| Terse PR review | `caveman-review` |
| Terse commits | `caveman-commit` |
| More terse replies | `/caveman full` |

---

## External tools (install once)

| Tool | Repo | IDE fit |
|------|------|---------|
| **Ponytail plugin** (hooks) | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Claude Code, Codex, Copilot CLI, Gemini/Antigravity, OpenCode |
| **pxpipe proxy** | [teamchong/pxpipe](https://github.com/teamchong/pxpipe) | Claude Code + Fable/GPT via `ANTHROPIC_BASE_URL` |

Cursor uses **skills + rules** (ponytail SKILL + token-efficiency). pxpipe is **proxy-level** — point Claude Code at it; Cursor billing path may not use it unless API base URL overridden.

---

## Stack order (code task)

```
1. graphify report (if arch)     → input
2. context-engineering grep      → input
3. ponytail ladder before code   → output LOC
4. caveman lite for chat prose   → output prose
5. pxpipe proxy (Claude Code only, optional) → input transport
```

Do **not** use caveman ultra on code blocks. Do **not** skip ponytail safety rungs (validation, security, a11y).
