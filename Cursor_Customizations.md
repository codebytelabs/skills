# Cursor Customizations

Personal Cursor setup on this Mac: unified skills, MCP sync from Windsurf, global rules, and three automode-style orchestrators (Opus, Fable, and Composer-only stacks).

Last updated: 2026-06-12

---

## Quick reference

| What | How |
|------|-----|
| **Opus automode** | `/auto-opus-composer <task>` |
| **Fable automode** | `/auto-fable-composer <task>` |
| **Composer-only automode** | `/auto-composer <task>` |
| **Economical (GLM + Fast)** | `/economical-intelligence <task>` |
| **GLM Max + Fast build** | `/glm52-max-composer-fast <task>` |
| **Fable + Fast build** | `/fable5-composer-fast <task>` |
| **Opus + Fast build** | `/opus48-composer-fast <task>` |
| **Opus Max + Fast build** | `/opus48-max-composer-fast <task>` |
| **Opus 5 XHigh + Grok 4.5 High Fast** | `/opus5-xhigh-grok45-fast <task>` |
| **Kimi K3 Max + Grok 4.5 High Fast** | `/kimi-k3-max-grok45-fast <task>` |
| **GPT-5.5 + Fast build** | `/gpt55-composer-fast <task>` |
| **GPT-5.5 XHigh + Fast build** | `/gpt55-xhigh-composer-fast <task>` |
| **Grok 4.5 XHigh + Fast build** | `/grok45-xhigh-composer-fast <task>` |
| **Sonnet 5 Max + Fast build** | `/sonnet5-max-composer-fast <task>` |
| **Sonnet 5 XHigh + Fast build** | `/sonnet5-xhigh-composer-fast <task>` |
| **Sync MCP from Windsurf** | `~/skills/scripts/sync-mcp.sh` |
| **Verify skills + MCP + rules** | `~/skills/scripts/verify-ide-sync.sh` |
| **Global vibe-coding rules** | Always on via `~/.cursor/rules/vibe-coding-standards.mdc` |
| **Auto skill routing** | Always on via `~/.cursor/rules/skill-router.mdc` → `~/skills/CORE_SKILLS.md` |
| **Graphify (auto)** | `~/.cursor/rules/graphify.mdc` — read once/chat; `graphify update .` on significant edits |
| **Caveman lite (auto)** | `~/.cursor/rules/caveman-default.mdc` — terse per chat; say "normal mode" to off |
| **Token stack (auto)** | `~/.cursor/rules/token-efficiency.mdc` + `~/skills/TOKEN_SKILLS.md` — ponytail on code |
| **Film / Higgsfield** | `~/skills/FILM_SKILLS.md` — `/higgsfield`, `/director`, … |
| **Humanizer** | `~/skills/HUMANIZER_SKILLS.md` — `/humanizer`, `/humanize` |
| **Frontier habits** | `~/skills/FRONTIER_HABITS.md` — `/frontier-habits`, `/sol-habits`, `/fable-habits` |
| **iOS Simulator** | `~/skills/IOS_SIM_SKILLS.md` — auto rule `ios-sim-auto.mdc`; `/serve-sim`, `/ios-sim` |
| **Product Factory** | `~/skills/PRODUCT_FACTORY.md` — auto rule `product-factory.mdc`; `/ship-product`, `/pf-*` |
| **Auto skill dispatch** | `~/.cursor/rules/auto-skill-dispatch.mdc` — classify every turn → load matching skill (no slash) |
| **Premium / anti-slop UI** | `~/skills/AWARD_UI.md` — `anti-ai-slop-ui.mdc`; `/premium-ui`, `/anti-slop`, `/design` |

---

## Skills (unified library)

Canonical skills live at `~/skills/` and are symlinked into Cursor:

```
~/.cursor/skills → ~/skills
```

Also symlinked: Windsurf, Antigravity, Codex, OpenCode, LMStudio, ClaudeCode (see `README.md`).

Cursor-only built-ins (not in `~/skills`):

```
~/.cursor/skills-cursor/   # create-rule, automate, canvas, sdk, etc.
```

---

## MCP servers

**Source of truth:** `~/.codeium/windsurf/mcp_config.json` (Windsurf)

**Synced to (not Antigravity):**

| IDE | Mechanism |
|-----|-----------|
| Cursor | Symlink `~/.cursor/mcp.json` → Windsurf config |
| LMStudio | Symlink `~/.lmstudio/mcp.json` → Windsurf config |
| Codex | `~/.codex/config.toml` — MCP block regenerated |
| Claude Code | `~/.claude.json` — `mcpServers` updated |
| OpenCode | `~/.config/opencode/opencode.jsonc` — `mcpServers` updated |

After editing MCPs in Windsurf:

```bash
~/skills/scripts/sync-mcp.sh
```

Restart Cursor (or reload MCP in Settings) to pick up changes.

**Current servers (14):** `@21st-dev/magic`, `Docker`, `Framelink Figma MCP`, `GitHub`, `Puppeteer`, `Sequential Thinking`, `brave-search`, `filesystem`, `io.windsurf/memory`, `memory`, `perplexity-ask`, `playwright`, `puppeteer`, `sequential-thinking`

---

## Rules

| Asset | Path |
|-------|------|
| Canonical | `~/skills/rules/global_rules.md` |
| Cursor (global, all projects) | `~/.cursor/rules/vibe-coding-standards.mdc` (`alwaysApply: true`) |
| Windsurf | `~/.codeium/windsurf/memories/global_rules.md` → symlink to canonical |
| Project (skills repo) | `~/skills/.cursor/rules/graphify.mdc` |
| Skill routing (global) | `~/.cursor/rules/skill-router.mdc` (`alwaysApply: true`) |
| Graphify session policy (global) | `~/.cursor/rules/graphify.mdc` (`alwaysApply: true`) |
| Caveman lite default (global) | `~/.cursor/rules/caveman-default.mdc` (`alwaysApply: true`) |
| Token efficiency stack (global) | `~/.cursor/rules/token-efficiency.mdc` (`alwaysApply: true`) |
| Token skills manifest | `~/skills/TOKEN_SKILLS.md` |
| Core skills manifest | `~/skills/CORE_SKILLS.md` |

---

## Automode orchestrators

Cursor removed **Custom Modes** (2.1+). These workflows replace automode using **slash commands + model-bound subagents**.

The main chat model does **not** auto-switch mid-thread. Routing happens by delegating to subagents with `model:` in frontmatter.

### Pipeline (all workflows)

```
/auto-*-composer <task>
        │
        ▼
┌───────────────────┐
│  Orchestrator     │  Main thread (Composer 2.5) — coordinates only
└─────────┬─────────┘
          │
    ┌─────┴─────┐
    ▼           ▼           ▼
 [Plan]      [Build]     [Burst]
 planner     builder     worker(s)
    │           │           │
    ▼           ▼           ▼
 Handoff    Code +      Parallel
 doc        tests       quick chores
```

| Gear | When | Job |
|------|------|-----|
| **Plan** | New feature, refactor, architecture, unclear scope | Research, tradeoffs, architecture, detailed handoff |
| **Build** | After handoff (or small obvious fix) | Full implementation, tests, verification |
| **Burst** | Independent mechanical tasks from handoff | Renames, bulk edits, simple tests, config/doc sync |

**Skip Plan** for small localized fixes. **Plan only:** add `plan only:` to the command. **Build from handoff:** add `build from handoff:` and paste the handoff doc.

---

## `/auto-opus-composer`

**Planning:** Claude Opus 4.8 High · **Build:** Composer 2.5 · **Burst:** Composer 2.5 Fast

```
/auto-opus-composer Add Stripe checkout — plan then build
/auto-opus-composer plan only: caching strategy for the API
/auto-opus-composer build from handoff: [paste AOC Handoff]
```

| File | Name | Model | Role |
|------|------|-------|------|
| `~/.cursor/commands/auto-opus-composer.md` | *(slash command)* | — | Chat entry point |
| `~/.cursor/agents/auto-opus-composer.md` | `auto-opus-composer` | `composer-2.5` | Orchestrator |
| `~/.cursor/agents/aoc-planner.md` | `aoc-planner` | `claude-opus-4-8-thinking-high` | Plan (readonly) |
| `~/.cursor/agents/aoc-builder.md` | `aoc-builder` | `composer-2.5` | Build |
| `~/.cursor/agents/aoc-worker.md` | `aoc-worker` | `composer-2.5-fast` | Burst |
| `~/skills/auto-opus-composer/SKILL.md` | skill | — | Discovery / docs |

**Handoff format:** `AOC Handoff` (goal, success criteria, file plan, steps, burst candidates, risks)

---

## `/auto-fable-composer`

**Planning:** Fable 5 High · **Build:** Composer 2.5 · **Burst:** Composer 2.5 Fast

```
/auto-fable-composer Design and build a settings page with dark mode
/auto-fable-composer plan only: API pagination strategy
/auto-fable-composer build from handoff: [paste AFC Handoff]
```

| File | Name | Model | Role |
|------|------|-------|------|
| `~/.cursor/commands/auto-fable-composer.md` | *(slash command)* | — | Chat entry point |
| `~/.cursor/agents/auto-fable-composer.md` | `auto-fable-composer` | `composer-2.5` | Orchestrator |
| `~/.cursor/agents/afc-planner.md` | `afc-planner` | `claude-fable-5-thinking-high` | Plan (readonly) |
| `~/.cursor/agents/afc-builder.md` | `afc-builder` | `composer-2.5` | Build |
| `~/.cursor/agents/afc-worker.md` | `afc-worker` | `composer-2.5-fast` | Burst |
| `~/skills/auto-fable-composer/SKILL.md` | skill | — | Discovery / docs |

**Handoff format:** `AFC Handoff` (same structure as AOC)

---

## `/auto-composer`

**Composer-only stack** — no Opus or Fable.

**Planning:** Composer 2.5 · **Build:** Composer 2.5 · **Burst:** Composer 2.5 Fast

```
/auto-composer Fix the login redirect and add a regression test
/auto-composer plan only: folder structure for the billing module
/auto-composer build from handoff: [paste AC Handoff]
```

| File | Name | Model | Role |
|------|------|-------|------|
| `~/.cursor/commands/auto-composer.md` | *(slash command)* | — | Chat entry point |
| `~/.cursor/agents/auto-composer.md` | `auto-composer` | `composer-2.5` | Orchestrator |
| `~/.cursor/agents/ac-planner.md` | `ac-planner` | `composer-2.5` | Plan (readonly) |
| `~/.cursor/agents/ac-builder.md` | `ac-builder` | `composer-2.5` | Build |
| `~/.cursor/agents/ac-worker.md` | `ac-worker` | `composer-2.5-fast` | Burst |
| `~/skills/auto-composer/SKILL.md` | skill | — | Discovery / docs |

**Handoff format:** `AC Handoff` (same structure as AOC/AFC)

---

## Premium plan + Fast build (4 workflows)

These skip the **Composer 2.5 build tier** — implementation runs entirely on **Composer 2.5 Fast** (Auto + Composer pool). Planning uses API-pool models where noted.

### `/economical-intelligence` — Economical Intelligence Routing

**Plan:** GLM 5.2 Max · **Build/Burst:** Composer 2.5 Fast

```
/economical-intelligence Fix webhook retries — plan then build
/economical-intelligence plan only: state management approach
```

| Subagent | Model |
|----------|-------|
| `eir-planner` | `glm-5.2-max` |
| `eir-builder`, `eir-worker` | `composer-2.5-fast` |

### `/glm52-max-composer-fast`

**Plan:** GLM 5.2 Max · **Build/Burst:** Composer 2.5 Fast (same tier as economical-intelligence, explicit naming)

| Subagent | Model |
|----------|-------|
| `g52mcf-planner` | `glm-5.2-max` |
| `g52mcf-builder`, `g52mcf-worker` | `composer-2.5-fast` |

Handoff: **G52MCF Handoff**

Enable GLM 5.2 in Settings → Models. Handoff: **EIR Handoff**.

### `/fable5-composer-fast`

**Plan:** Fable 5 High · **Build/Burst:** Composer 2.5 Fast

| Subagent | Model |
|----------|-------|
| `f5cf-planner` | `claude-fable-5-thinking-high` |
| `f5cf-builder`, `f5cf-worker` | `composer-2.5-fast` |

### `/opus48-composer-fast`

**Plan:** Opus 4.8 High · **Build/Burst:** Composer 2.5 Fast

| Subagent | Model |
|----------|-------|
| `o48cf-planner` | `claude-opus-4-8-thinking-high` |
| `o48cf-builder`, `o48cf-worker` | `composer-2.5-fast` |

### `/opus48-max-composer-fast`

**Plan:** Opus 4.8 thinking Max · **Build/Burst:** Composer 2.5 Fast

| Subagent | Model |
|----------|-------|
| `o48mcf-planner` | `claude-opus-4-8-thinking-max` |
| `o48mcf-builder`, `o48mcf-worker` | `composer-2.5-fast` |

Handoff: **O48MCF Handoff**

### `/opus5-xhigh-grok45-fast`

**Plan:** Opus 5 Extra High · **Build/Burst:** Cursor Grok 4.5 High Fast

| Subagent | Model |
|----------|-------|
| `o5xg45f-planner` | `claude-opus-5-thinking-xhigh` |
| `o5xg45f-builder`, `o5xg45f-worker` | `cursor-grok-4.5-high-fast` |

Handoff: **O5XG45F Handoff**

### `/kimi-k3-max-grok45-fast`

**Plan:** Kimi K3 Max · **Build/Burst:** Cursor Grok 4.5 High Fast

| Subagent | Model |
|----------|-------|
| `k3mg45f-planner` | `kimi-k3-max` |
| `k3mg45f-builder`, `k3mg45f-worker` | `cursor-grok-4.5-high-fast` |

Handoff: **K3MG45F Handoff**

### `/gpt55-composer-fast`

**Plan:** GPT-5.5 High · **Build/Burst:** Composer 2.5 Fast

| Subagent | Model |
|----------|-------|
| `g55cf-planner` | `gpt-5.5-high` |
| `g55cf-builder`, `g55cf-worker` | `composer-2.5-fast` |

### `/gpt55-xhigh-composer-fast`

**Plan:** GPT-5.5 Extra High · **Build/Burst:** Composer 2.5 Fast

| Subagent | Model |
|----------|-------|
| `g55xcf-planner` | `gpt-5.5-extra-high` |
| `g55xcf-builder`, `g55xcf-worker` | `composer-2.5-fast` |

Handoff: **G55XCF Handoff**

### `/grok45-xhigh-composer-fast`

**Plan:** Grok 4.5 Extra High · **Build/Burst:** Composer 2.5 Fast

| Subagent | Model |
|----------|-------|
| `gr45xcf-planner` | `grok-4.5-xhigh` |
| `gr45xcf-builder`, `gr45xcf-worker` | `composer-2.5-fast` |

Handoff: **GR45XCF Handoff**

### `/sonnet5-max-composer-fast`

**Plan:** Sonnet 5 thinking Max · **Build/Burst:** Composer 2.5 Fast

| Subagent | Model |
|----------|-------|
| `s5mcf-planner` | `claude-sonnet-5-thinking-max` |
| `s5mcf-builder`, `s5mcf-worker` | `composer-2.5-fast` |

Handoff: **S5MCF Handoff**

### `/sonnet5-xhigh-composer-fast`

**Plan:** Sonnet 5 thinking Extra High · **Build/Burst:** Composer 2.5 Fast

| Subagent | Model |
|----------|-------|
| `s5xcf-planner` | `claude-sonnet-5-thinking-xhigh` |
| `s5xcf-builder`, `s5xcf-worker` | `composer-2.5-fast` |

Handoff: **S5XCF Handoff**

Skills: `~/skills/economical-intelligence/`, `glm52-max-composer-fast/`, `fable5-composer-fast/`, `opus48-composer-fast/`, `opus48-max-composer-fast/`, `opus5-xhigh-grok45-fast/`, `kimi-k3-max-grok45-fast/`, `gpt55-composer-fast/`, `gpt55-xhigh-composer-fast/`, `grok45-xhigh-composer-fast/`, `sonnet5-max-composer-fast/`, `sonnet5-xhigh-composer-fast/`

---

## Which automode to use

| Use | Command | Plan model | Build model |
|-----|---------|------------|-------------|
| Deepest reasoning, hardest architecture | `/auto-opus-composer` | Opus 4.8 High | Composer 2.5 |
| Strong planning, often faster/cheaper | `/auto-fable-composer` | Fable 5 High | Composer 2.5 |
| Daily driver — fast, no frontier models | `/auto-composer` | Composer 2.5 | Composer 2.5 |
| **Budget: GLM plan + fast build** | `/economical-intelligence` or `/glm52-max-composer-fast` | GLM 5.2 Max | Composer 2.5 Fast |
| **Premium Fable plan + fast build** | `/fable5-composer-fast` | Fable 5 High | Composer 2.5 Fast |
| **Premium Opus plan + fast build** | `/opus48-composer-fast` | Opus 4.8 High | Composer 2.5 Fast |
| **Premium Opus Max plan + fast build** | `/opus48-max-composer-fast` | Opus 4.8 thinking Max | Composer 2.5 Fast |
| **Opus 5 Extra High + Grok build** | `/opus5-xhigh-grok45-fast` | Opus 5 Extra High | Cursor Grok 4.5 High Fast |
| **Kimi K3 Max + Grok build** | `/kimi-k3-max-grok45-fast` | Kimi K3 Max | Cursor Grok 4.5 High Fast |
| **Premium GPT plan + fast build** | `/gpt55-composer-fast` | GPT-5.5 High | Composer 2.5 Fast |
| **Premium GPT XHigh plan + fast build** | `/gpt55-xhigh-composer-fast` | GPT-5.5 Extra High | Composer 2.5 Fast |
| **Premium Grok plan + fast build** | `/grok45-xhigh-composer-fast` | Grok 4.5 Extra High | Composer 2.5 Fast |
| **Premium Sonnet Max plan + fast build** | `/sonnet5-max-composer-fast` | Sonnet 5 thinking Max | Composer 2.5 Fast |
| **Premium Sonnet XHigh plan + fast build** | `/sonnet5-xhigh-composer-fast` | Sonnet 5 thinking Extra High | Composer 2.5 Fast |
| Burst (all workflows) | — | — | Composer 2.5 Fast |

Subagents can also be invoked directly:

```
/aoc-planner research auth options for this repo
/afc-builder implement from this handoff: ...
/ac-worker rename UserProfile to Profile across src/
```

---

## How to use (step by step)

1. Open **Agent** chat (new chat recommended for a full pipeline).
2. Type `/` and select an automode command (`auto-opus-composer`, `economical-intelligence`, `fable5-composer-fast`, etc.).
3. Add your task after the command.
4. Watch for phase labels: `[Plan]`, `[Build]`, `[Burst]`.
5. Enable **Max Mode** only for Opus/Fable workflows if planner subagents fall back to Composer.

---

## Maintenance scripts

| Script | Purpose |
|--------|---------|
| `~/skills/scripts/sync-mcp.sh` | Push Windsurf MCP → Cursor, LMStudio, Codex, Claude Code, OpenCode |
| `~/skills/scripts/sync-mcp-formats.py` | Called by sync-mcp.sh for non-JSON IDEs |
| `~/skills/scripts/verify-ide-sync.sh` | Check skills symlinks, MCP parity, rules |

---

## Limitations

- No native automode dropdown — use slash commands + subagents.
- Slash commands do not persist for the whole chat; re-invoke or say “continue Auto-*-Composer”.
- Subagent `model:` may fall back if plan/Max Mode blocks a model (Cursor platform behavior).
- MCP secrets live in plain JSON — prefer env vars for new entries.
- Antigravity MCP is intentionally **not** synced (separate config).

---

## File tree (Cursor-specific)

```
~/.cursor/
├── mcp.json                    → symlink to Windsurf mcp_config.json
├── skills/                     → symlink to ~/skills
├── skills-cursor/              # Cursor built-in skills
├── commands/
│   ├── auto-opus-composer.md
│   ├── auto-fable-composer.md
│   └── auto-composer.md
├── agents/
│   ├── auto-opus-composer.md
│   ├── aoc-planner.md
│   ├── aoc-builder.md
│   ├── aoc-worker.md
│   ├── auto-fable-composer.md
│   ├── afc-planner.md
│   ├── afc-builder.md
│   ├── afc-worker.md
│   ├── auto-composer.md
│   ├── ac-planner.md
│   ├── ac-builder.md
│   └── ac-worker.md
└── rules/
    └── vibe-coding-standards.mdc
```
