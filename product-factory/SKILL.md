---
name: product-factory
description: >-
  Hands-off idea→shipped product orchestrator. Researches, specs, plans, builds
  frontend+backend, browser/sim QA, security, deploy, and DoD report. Use when
  user submits an app idea, wants full product built, ship-product, hands-off
  build, build the whole app, end-to-end product. Modes: hands-off (default) or
  ask-once. Composes Addy Osmani + gstack + local automode/MCPs.
od.mode: utility
od.category: development
triggers: product factory, ship product, hands-off build, build the whole app, idea to product, end-to-end app, full product development
---

# Product Factory

> One idea in → researched, built (FE+BE), tested, optionally deployed → **DoD report**.  
> Announce: `[Skill: product-factory | mode: hands-off|ask-once]`

**Default mode: `hands-off`.** Do not ask the user to click, boot sims, or pick among five ORMs. Pause only on hard blockers (missing secrets, paid API keys, destructive prod, legal/App Store human gates).

Opt out / lighter: user says `ask-once`, `plan only`, `skip factory`, or `no factory`.

## Phase pipeline (mandatory order)

Execute phases in order. Read the linked skill **before** that phase’s heavy work. Prefer MCP tools (browser, filesystem, github, vercel, brave/perplexity) silently.

| # | Phase | Read / use | Done when |
|---|--------|------------|-----------|
| 0 | **Intake** | This file | Idea + success criteria + platform (web/iOS/both) captured |
| 1 | **Research** | `deep-research-agent` + Brave/Perplexity MCP | Competitors, APIs, constraints noted with sources |
| 2 | **Product framing** | `office-hours` (gstack) or `idea-refine` / `interview-me` | Scope forced; non-goals listed. In hands-off: max 1 clarifying Q only if blocked |
| 3 | **Spec** | `spec-driven-development` + `planning-and-task-breakdown` | Spec/PRD + task list in repo (`docs/PRODUCT_SPEC.md` or project convention) |
| 3.5 | **Brand** (if name/identity unset) | **`brand-factory` inline** → `brand-naming` → domain clearance → `BRAND.md` (+ optional `brandkit`) | Locked name + brand tokens; skip if user said `skip brand` or name already locked |
| 4 | **Design** | **`premium-ui` thesis gate (mandatory)** → reuse `BRAND.md` if present → platform stack; write `DESIGN.md` | Unique thesis + tokens; not logo-swappable SaaS slop |
| 5 | **Architecture plan** | `autoplan` or `plan-eng-review` + `sequential-thinking-workflow`; automode planner (`/auto-fable-composer` / `/opus48-max-composer-fast` / `/gpt55-xhigh-composer-fast`) for hard systems | Handoff plan with files, APIs, data model |
| 6 | **Scaffold** | `vibe-coding-fullstack` or `one-shot-prototyping` (MVP) | Runnable project skeleton |
| 7 | **Build** | Automode builder + FE via `premium-ui` stack (`frontend-design`/`impeccable`/`taste-skill` or SwiftUI stack) + `incremental-implementation` + API skills; parallel FE/BE OK | Features land; UI passes anti-slop critique |
| 8 | **Quality** | `test-driven-development`, `security-and-hardening`, `code-review-and-quality`, optional `gstack-cso` | Tests pass; critical OWASP checks addressed |
| 9 | **Browser / device QA** | Web: `agent-browser` + `playwright-testing` + `browser-testing-with-devtools` + Cursor browser MCP. iOS: `ios-sim-auto` → `serve-sim` (+ `gstack-ios-qa` if useful). Optional `gstack-browse` / `gstack-qa` | Happy path + one failure path verified; screenshots/notes |
| 10 | **Ship** | `shipping-and-launch` + `deployment-workflow` + `gstack-ship` / `land-and-deploy` when pushing; Vercel MCP if applicable | Staging/prod URL or explicit “local-only DoD” |
| 11 | **Close** | DoD checklist below | User gets **Product developed** summary with links, gaps, next risks |

Optional iterate: `ralph-loop` if installed — keep looping failing checks until green or blocked.

## Modes

| Mode | Behavior |
|------|----------|
| **hands-off** (default) | Skip “present plan and wait” gates (`plan-before-code` approval). State the plan in one short block, then execute. |
| **ask-once** | One confirmation after Spec+Plan, then autonomous build→QA→ship. |
| **phase: N** / **stop after spec** | User-limited run |

## Definition of Done (must report)

- [ ] Spec written and tasks checked off (or remaining listed)
- [ ] App runs locally (dev command documented)
- [ ] Auth/data/API paths for MVP work end-to-end
- [ ] Automated tests for critical paths OR explicit gap list
- [ ] Browser or Simulator QA performed by agent (not asked of user)
- [ ] Security obvious issues fixed or filed
- [ ] Deploy attempted **or** justified skip
- [ ] README / env example updated

Only then say **product developed** (MVP-complete). Never claim perfect production with zero residual risk.

## Hard blockers (pause and tell user)

- Secrets / API keys not in env
- Paid vendor signup required
- Irreversible prod destroy / force-push
- App Store / legal / human identity verification

## Anti-patterns

- Scaffold-only then stop without QA
- Asking user to “open the browser and click…”
- Loading every Addy/gstack skill into context — progressive disclosure only
- Pasting vendor system-prompt leaks
- Skipping iOS sim rule when building native iOS

## Companion

- Router: `product-factory-router`
- Manifest: `~/skills/PRODUCT_FACTORY.md`
- Packs: `gstack/`, Addy skills (`spec-driven-development`, `shipping-and-launch`, …)
