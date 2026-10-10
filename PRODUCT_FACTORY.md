# Product Factory Manifest

> Hands-off **idea → researched → FE+BE built → QA’d → shipped (or local DoD)**.  
> Orchestrator: `product-factory` / `/ship-product` / `/product-factory`  
> Auto rules: `product-factory.mdc` + `auto-skill-dispatch.mdc` + `skill-router.mdc` (`alwaysApply`)  
> Slash commands optional — product-language triggers the factory without `/ship-product`.

---

## Entry points

| When | Skill / Command |
|------|-----------------|
| Full product from an idea (default hands-off) | `product-factory` / `/ship-product` |
| Unsure / route only | `product-factory-router` / `/product-factory` |
| Ask once then autonomous | `/ship-product ask-once: …` |
| Opt out | `skip factory` / `no factory` |

---

## Pipeline (short)

```
research → office-hours/idea-refine → spec → design → plan (automode)
→ scaffold → build FE+BE → tests/security → browser|iOS sim QA → ship → DoD
```

Details: `product-factory/SKILL.md`

---

## Packs installed

### Orchestration (local)

| Skill | Role |
|-------|------|
| `product-factory` | Meta pipeline |
| `product-factory-router` | Entry router |
| `ralph-loop` | Iterate until checks pass |
| `prd-creator` | PRD helper |
| `e2e-tester` | E2E testing patterns |
| Automode (`auto-fable-composer`, …) | Plan/build model routing |
| `ios-sim-auto` + `serve-sim` | iOS Simulator QA (auto) |

### Addy Osmani `agent-skills` (lifecycle)

`spec-driven-development`, `planning-and-task-breakdown`, `incremental-implementation`, `test-driven-development`, `shipping-and-launch`, `frontend-ui-engineering`, `api-and-interface-design`, `security-and-hardening`, `code-review-and-quality`, `browser-testing-with-devtools`, `ci-cd-and-automation`, `idea-refine`, `interview-me`, …  

Conflicts kept as your originals; Addy copies at `addy-context-engineering`, `addy-performance-optimization`.

Upstream: https://github.com/addyosmani/agent-skills

### Garry Tan `gstack` (virtual eng team)

Pack root: `~/skills/gstack/` (also `~/.claude/skills/gstack` symlink for binaries).

Top-level aliases: `office-hours`, `autoplan`, `gstack-qa`, `gstack-browse`, `gstack-ship`, `land-and-deploy`, `gstack-cso`, `plan-ceo-review`, `plan-eng-review`, `gstack-ios-qa`, …

Upstream: https://github.com/garrytan/gstack

---

## Cursor slash commands (Addy-style + factory)

| Command | Phase |
|---------|--------|
| `/ship-product` | Full factory |
| `/product-factory` | Router / factory |
| `/pf-spec` | Spec |
| `/pf-plan` | Plan |
| `/pf-build` | Build |
| `/pf-test` | Test / QA |
| `/pf-review` | Review |
| `/pf-ship` | Ship / launch |

---

## Sync

Lives in `~/skills/` → Cursor, Windsurf, Codex, OpenCode, LM Studio, Claude Code.  
Cursor alwaysApply: `product-factory.mdc` + `ios-sim-auto.mdc` (iOS).

---

## Design quality (mandatory)

UI phases use `premium-ui` + `AWARD_UI.md` (auto via `anti-ai-slop-ui.mdc`). Thesis before FE code; anti-slop critique before DoD.

## Brand (when name unset)

Before Design, run `brand-factory` **inline** (naming → domain clearance → `BRAND.md`). Opt out: `skip brand`. See `BRAND_FACTORY.md`.
