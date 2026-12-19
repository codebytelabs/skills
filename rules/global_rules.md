# Unified Agent Rules & Smart Skill Router

> **Canonical source:** `~/skills/rules/global_rules.md` (compiled from `~/skills/rules/mdc/*.mdc`).
> Synced across Antigravity, Cursor, Windsurf, Claude Code, VS Code (Cline/Roo), OpenCode, and Codex.
> Regenerate & sync all harnesses anytime: `python3 ~/skills/scripts/sync-harnesses.py`

---

<!-- source: rules/mdc/skill-router.mdc -->

# Skill Router (mandatory)

## Every turn (order)

1. **Opt-outs** — honor `skip factory` / `skip sim` / `no factory` / `skip design gate` / `skip brand` / `normal mode` / `stop caveman`.
2. **Auto-dispatch** — follow `auto-skill-dispatch.mdc` (keyword → skill). **Read matched `SKILL.md` before acting.**
3. **Session defaults** — graphify + caveman lite + ponytail (`token-efficiency.mdc`).
4. **MCP first** — live MCP before writing a script the user must run (`vibe-coding-standards`).
5. **CORE_SKILLS** — if dispatch missed, consult `~/skills/CORE_SKILLS.md` then read the skill.
6. **Announce** — `[Skill: name]` for non-default skills.
7. **No skip** — do not hand-roll an installed skill’s workflow.

Do **not** load `SKILLS_INDEX.md` / `llms.txt` wholesale. Lookup only after CORE_SKILLS misses.

Slash commands remain available but are **not required** when signals match.

---

## Session defaults (automatic)

| Default | Rule | Behavior |
|---------|------|----------|
| **Auto skill dispatch** | `auto-skill-dispatch.mdc` | Classify → read skill → execute |
| **Graphify** | `graphify.mdc` | Report/wiki once; `graphify update .` after significant edits |
| **Caveman lite** | `caveman-default.mdc` | Terse prose; off on normal mode / security / destructive |
| **Ponytail + context** | `token-efficiency.mdc` | YAGNI code; grep/chunk |
| **iOS sim** | `ios-sim-auto.mdc` | iOS work → serve-sim testing |
| **Product factory** | `product-factory.mdc` | Full-product idea → hands-off pipeline |
| **Anti AI-slop UI** | `anti-ai-slop-ui.mdc` + `premium-ui-files.mdc` | Chat intent **or** UI file globs → `premium-ui` thesis |

---

## Fast trigger table (auto — no slash needed)

| Signals | Skill(s) |
|---------|----------|
| `/unlazy` / tree N / don’t stop until done / half-done work | `unlazy` (GATES.md + checks; not one-liners) |
| New app / SaaS / build whole product / hands-off | `product-factory` (+ `brand-factory` if name unset) |
| Brand name / brand kit / domain / logo / brand identity / brand audit / rebrand | `brand-factory` → `brand-naming` → `brand-identity` (measured logo/type/palette) → `brand-guidelines`; existing brand gap → `ron-draper` + `brand-audit`; refresh → `rebranding` |
| Any UI (web/SaaS/landing/dashboard/component/theme/CSS) | `premium-ui` → stack in `AWARD_UI.md` (+ `unslop-anything` `detect.js` gate) |
| Audit / unslop / polish existing web or mobile UI (`/unslop-anything`) | **`unslop-anything`** (`detect.js` + `record.js` + `review`/`treat`/`style`) + `redesign-existing-projects` |
| iOS / SwiftUI / Xcode / Expo iOS | `premium-ui` → `swiftui-design`+`apple-hig` → `ios-sim-auto`→`serve-sim` |
| Humanize / AI detector / Turnitin / `style:` `tone:` | `humanizer-router`→`humanizer` |
| Research / lookup / compare / unknown API / read URL / deep dive | **`agent-reach`** (`web search` / `read`) + `deep-research-agent` (+ Sol); stack **`watch`** for YouTube/video when visuals matter |
| Twitter/Reddit/Instagram/Facebook/YT/XHS/Bilibili/V2EX/Xueqiu/LinkedIn/social “what people say” / `/agent-reach` | **`agent-reach`** (auto-invoke read-only platform CLI); stack **`watch`** for video URLs needing on-screen analysis |
| `/watch` / screen recording / video URL / what’s on screen | `watch` — multimodal consume (`~/skills/watch`) |
| `/brag` / `/brag-slim` / launch or marketing video / promo content / demo video / turn built project into shareable video | `brag` (`brag-slim` for slim mode) + `hyperframes` CLI (+ `copywriting`/`ad-creative` if copy needed) |
| `/openart` / OpenArt / Nano Banana / Seedance / generate image or video (default) | `openart-router` (`OPENART.md`) |
| RunPod / Civitai / cloud GPU generation / remote ComfyUI / pay-per-use | **`cloud-gpu-gen`** (`~/skills/cloud-gpu-gen`) |
| `/photoshoot` / consistent character series / lookbook / headshot shoot | **`photoshoot`** (`~/skills/photoshoot/scripts/photoshoot.py`) |
| Film / video **generate** / Higgsfield (Soul, 3D, studios) | `higgsfield-router` — **analyze** reference video → `watch` |
| 3D / GLB / mesh / CAD | `render-3d-router` (`RENDER_3D.md`) |
| Fiction / novel / chapter | `fiction-router` |
| Reverse engineer / decompile / disassemble / binary / ASAR / APK / IPA / AgentEnv / shipped app / `rea` | `reverse-engineer-anything` (`rea-agents@7.2.0` CLI/MCP) |
| Clone or rebuild a live SaaS / web app / study competitor UX, rules, data model, tokens, API, barriers / `/res` | **`reverse-engineering-saas`** (`res` — browser study → `REPORT.html` + `BUILD.md` handoff; pair with `rea` for bundles/binaries & `product-factory` to build) |
| Grill plan / stress-test requirements / domain model / GLOSSARY.md / ADR | `grill-with-docs` + `domain-modeling` |
| Break into spec/tickets / triage issues / diagnose bugs / author `AGENTS.md` | `to-spec` · `to-tickets` (`implement-spec`) · `triage` · `diagnosing-bugs` · `writing-for-agents` |
| Codebase architecture review / deep modules / HTML architecture report | `improve-codebase-architecture` + `codebase-design` |
| Session handoff / compact conversation for next agent | `handoff` |
| Financial analysis / hedge fund / portfolio / DCF / comps / earnings / 13F / Congress trades / 8-K / tax lots / risk / backtest / `/financial` | **`financial`** (superlink orchestrator across quant, execution, risk, valuation, SEC/Congress filings, tax lots, fund admin) |
| Charts / crypto / whales / Kronos / trading | Trading rows in `CORE_SKILLS.md` |
| App Store competitor mining / startup unit model / SAFE & term sheet math / seed investors / investor outreach | `appstore-competitor-scout` · `startup-unit-model` · `safe-term-analyzer` · `seed-investor-finder` · `investor-outreach-closer` |
| App Store & Google Play ASO / keyword popularity & difficulty / ASO audit / metadata / top charts / app revenue / `/aso` | **`sonar-aso`** (keyless `sonar` MCP or REST API + `references/*`; pair with `appstore-competitor-scout` for unlimited iOS 1★–2★ review mining) |
| TDD / failing test first / `pytest` / evals | `tdd-workflow` (+ `python-testing`) · `eval-harness` |
| Verify / build fix / code review / Python review | `verification-loop` (`/verify`, `/build-fix`, `/code-review`, `/python-review`) |
| Search existing tools before coding / subagent context | `search-first` · `iterative-retrieval` · `strategic-compact` |
| Agent/MCP/hooks security audit / CVE / secret / Docker / IaC scan / `/trivy` | `security-scan` · **`trivy-security-scan`** |
| Delegate task to local Claude Code CLI (FreeLLM) | `claudecode` (`/claudecode`) |
| Deploy / ship / launch | `shipping-and-launch` + `deployment-workflow` |
| SEO / GEO / AEO / meta / schema / sitemap / Core Web Vitals / `/seo` | **`seo-router`** → `seo` (`Agentic-SEO-Skill`, 16 sub-skills, 89 scripts) + `python-seo-analyzer` (`seo_loop.py`) |
| Large multi-model build (user names automode) | `/auto-fable-composer`, `/opus48-max-composer-fast`, `/opus5-xhigh-grok45-fast`, `/kimi-k3-max-grok45-fast`, `/gpt55-xhigh-composer-fast`, … |
| Any code edit | `ponytail` ladder |

---

## Domain manifests

| Domain | Manifest |
|--------|----------|
| Token / context | `TOKEN_SKILLS.md` |
| Film | `FILM_SKILLS.md` |
| Fiction | `FICTION_SKILLS.md` |
| Humanizer | `HUMANIZER_SKILLS.md` |
| Frontier habits | `FRONTIER_HABITS.md` |
| Product factory | `PRODUCT_FACTORY.md` |
| iOS sim | `IOS_SIM_SKILLS.md` |
| Award / anti-slop UI | `AWARD_UI.md` |
| Brand / naming / kit | `BRAND_FACTORY.md` |
| Full table | `CORE_SKILLS.md` |

---

<!-- source: rules/mdc/auto-skill-dispatch.mdc -->

# Auto skill dispatch (mandatory)

**Before answering or coding**, classify the latest user message. If any row matches, **read that skill’s `SKILL.md` and follow it**. Do not wait for `/slash` or user to name the skill. Announce: `[Skill: name]`.

Progressive disclosure only — load **matched** skills, never the whole catalogue.

## Priority (first match wins for the “primary” workflow; stack secondary)

| Priority | Signals (any) | Load / do |
|----------|---------------|-----------|
| 1 | `skip factory` / `no factory` / `skip sim` / `skip design gate` / `skip brand` / `skip unlazy` / `normal mode` | Honor opt-out; skip that auto path |
| 1b | `/unlazy` · `tree N` · `gates` · “do not stop until done” · “half done” · “finish properly” · “exhaustive not fast” · long autonomous build that must not stall at 80% | **`unlazy`** — write `GATES.md` + `gate-check`; stack with factory/UI. **Not** one-liners / Q&A |
| 2 | New app, SaaS, “build me …”, idea→product, hands-off, full stack from scratch, greenfield product | `product-factory` (hands-off); **brand-factory inline if name unset**; design phases still use `premium-ui`; **stack `unlazy` gates** on the implementation pass |
| 3 | Brand name, product naming, startup name, brand kit, brand identity, logo design, logo system, domain available / “is X.com free”, visual identity, brand guidelines, brand audit, rebrand, competitor brand landscape | **`brand-factory`** (auto mode: full / name / kit) → `brand-naming` (metaphors + phonosemantics) → `domain-name-brainstormer` → `brand-guidelines` → **`brand-identity`** (measured logo, type, palette with WCAG/APCA gates & tokens) / `brandkit` / `logo-creator`. **Existing product audit/story gap** → stack **`ron-draper`** + **`brand-audit`**. **Rebrand/refresh** → **`rebranding`**. **Competitor landscape** → **`competitor-branding`**. Voice/positioning-only → `brand-voice` / `brand-positioning` |
| 4 | **Any UI** — UI/UX, interface, screen, page, layout, component, landing, hero, dashboard, theme, Tailwind/CSS, shadcn, Figma→UI, polish, redesign, “looks”, styling, “unslop”, `/unslop-anything`; **or** editing `components/` `ui/` `*.tsx`/`*.jsx`/`*.vue`/`*.css` / SwiftUI Views | **`premium-ui` thesis first** (reuse `BRAND.md` if present) → platform stack in `AWARD_UI.md`. For **auditing/polishing/redesigning existing UI**, stack **`unslop-anything`** (`detect.js` 45-rule scanner + `record.js` wiring check) |
| 5 | iOS / SwiftUI / UIKit / Xcode / Expo iOS / Simulator / `.xcodeproj` (after or with row 4) | Stack: `premium-ui` → `swiftui-design`+`apple-hig`(+`liquid-glass`). After UI code: `ios-sim-auto`→`serve-sim` |
| 6 | Humanize, AI detector, Turnitin, plagiarism, “less AI”, `style:` / `tone:` | `humanizer-router`→`humanizer` |
| 7 | Research, lookup, fact-check, compare vendors, “what’s best”, unknown API/lib, deep dive, read URL, cite sources | **`agent-reach`** (`agent-reach web search` / `agent-reach read <url>` / social/GitHub channels) + `deep-research-agent` + Brave/Perplexity MCP; apply `sol-extra-high-habits` search rules; **stack `watch`** when a YouTube (or other video) URL is central to the question or research needs **on-screen** evidence (demo, UI, ad creative, talk slides) — captions-only → `agent-reach` is enough |
| 7b | Twitter/X, Reddit, Instagram, Facebook, YouTube subtitles/transcripts, Bilibili, Xiaohongshu, V2EX, Xueqiu/stocks, LinkedIn/Boss Zhipin jobs, Xiaoyuzhou podcasts, GitHub lookup, “what people say”, social/platform URL read, `/agent-reach` | **`agent-reach`** (`~/skills/agent-reach` — auto-invoke read-only multi-platform CLI `agent-reach read <url>` / `agent-reach <channel> <action>` / `agent-reach web search`). Stack with row 7 for research & synthesis. **Stack `watch`** when the YouTube/Bilibili/video link needs visual analysis (not just transcript). **Not** for interactive clicks/forms — that is row 11 |
| 7c | `/watch` · “watch this video” · screen recording · `.mp4`/`mov`/`webm` path · “what’s on screen” · “what happens at [timestamp]” · TikTok/Loom/Vimeo video URL · bug repro video | **`watch`** (`~/skills/watch`). Transcript-only summarize → `--detail transcript`; visual → `balanced` + focused `--start`/`--end` on long clips. **Not** AI video generation — that is row 12 |
| 8 | Bug, error, stack trace, “why broken”, root cause | `diagnosing-bugs` · `gstack-investigate` · `debugging-systematic` / `debugging-and-error-recovery` |
| 9 | Hard architecture / multi-step before code (not full product) | `sequential-thinking-workflow` (+ automode planner if large) |
| 9b | Grill plan, stress-test requirements, interview with docs, domain model, GLOSSARY.md, ADR | **`grill-with-docs`** + **`domain-modeling`** |
| 9c | Break plan/spec into tickets, tracer bullets, task graph, vertical slices, blocking edges, write PRD/spec, triage bugs/issues, write `AGENTS.md`/`SKILL.md` | **`to-spec`** → **`to-tickets`** (implement via **`implement-spec`**) · **`triage`** · **`writing-for-agents`** · `setup-matt-pocock-skills` |
| 9d | Architecture review, deep modules, shallow modules, deepening opportunities, codebase architecture report | **`improve-codebase-architecture`** + **`codebase-design`** |
| 9e | Session handoff, compact context for fresh agent, agent-to-agent relay | **`handoff`** |
| 10 | Framework code from memory (Next/React/Swift APIs) | `source-driven-development` — verify official docs |
| 11 | Browser QA, “test the site”, click through, Playwright, gstack browse limbs | `agent-browser` + `playwright-testing` / `e2e-tester`; MCP browser; gstack browse — complements `agent-reach` eyes |
| 12 | Film / image / video / storyboard / OpenArt / Higgsfield | **Generate:** default **`openart-router`** (paid OpenArt sub — stills, clips, Smart Shot). **`higgsfield-router`** when user names Higgsfield or needs Soul ID, `generate_3d`, marketing/shorts studio, lipsync MCP. Then `FILM_SKILLS.md` craft skills. **Consume** reference video → `watch` |
| 12b | 3D model / GLB / mesh / image-to-3d / text-to-3d / Trellis / Meshy / CAD part / turntable | **`render-3d-router`** → Higgsfield `generate_3d` (organic/product) or `cad-render` (parametric) or `fal-3d` |
| 12e | RunPod / Civitai / “generate on the cloud” / “don’t use my local GPU” / deploy ComfyUI or Stable Diffusion remotely / serverless GPU / cloud generation cost / `/cloud-gpu-gen` (+ `/photoshoot` + checkpoint/LoRA/reference images) | **`cloud-gpu-gen`** (`~/skills/cloud-gpu-gen`): unified end-to-end orchestrator (`cloud_orchestrator.py` + `runpod_comfy.py` + `civitai` CLI + `runpodctl`) — auto-chains `/photoshoot`, resolves Civitai checkpoints/LoRAs/trigger words, adapts prompts, prices first (`--dry-run`), runs on Civitai or RunPod Serverless ComfyUI, and enforces post-run `audit` (`$0/hr` idle) |
| 12d | `/photoshoot` · “character photoshoot” · “consistent character series” · “lookbook prompts” · “headshot series” · multi-angle portrait shoot | **`photoshoot`** (`~/skills/photoshoot/scripts/photoshoot.py`) → generates consistent multi-shot prompts/seeds/motion, then hands off to OpenArt/Higgsfield/fal/FreeLLM |
| 12c | `/brag` · `/brag-slim` · “brag about this” · “make a launch video” · “marketing video” · “marketing content” · “promo video” · “product demo video” · “turn this project into a video” · “shareable video of what I built” | **`brag`** (`~/skills/brag`; auto-switches to `brag-slim` on Opus/Sonnet 5.5 or Fable 5.2 unless `--full` or `--voice`) + Hyperframes CLI (`hyperframes`, `hyperframes-cli`, `media-use`); stack `copywriting` / `ad-creative` when non-video marketing copy or ads are requested |
| 13 | Story / novel / chapter / fiction | `fiction-router` |
| 13b | Reverse engineer, decompile, disassemble, inspect binary, binary analysis, Electron/ASAR reversing, APK/IPA decompile, shipped app without source, AgentEnv capture, Hopper/Ghidra/IDA, “how does [feature] work in [app]” without source, `rea` | **`reverse-engineer-anything`** (`rea-agents@7.2.0` CLI fallback / optional MCP). Skip when the source repo already explains it |
| 13c | Clone app, clone SaaS, rebuild a SaaS/web product (ClickUp, Notion, CRM, etc.), study live web app through browser to extract screens/rules/data model/tokens/API/launch barriers, `res`, `/res` | **`reverse-engineering-saas`** (`~/skills/reverse-engineering-saas` — safe sandbox browser exploration → `REPORT.html` + `BUILD.md` handoff zip; pair with `reverse-engineer-anything` for JS bundles/binaries and `product-factory` to build the clone) |
| 14 | Financial analysis, hedge fund, portfolio management, rebalance, DCF, comps, earnings analysis, SEC EDGAR / 13F / XBRL / 8-K, Congress / Pelosi trades, tax-loss harvesting, wash sale, backtest, quant research, market regime, risk limits, NAV tie-out, `/financial`, `/hedgefund`, `/portfolio` | **`financial`** superlink orchestrator → routes to `portfolio-manager`, `risk`, `quant`, `quantitative-research`, `backtest-expert`, `dcf-model`, `comps-analysis`, `earnings-analysis`, `sec-xbrl-analyst`, `sec-13f-copycat`, `congress-ptr-tracker`, `sec-8k-news`, `tax-lot-harvester`, `thesis-tracker`, `nav-tieout` |
| 14b | App Store competitor review mining, startup 36-mo unit model/burn/runway, SAFE/term-sheet dilution & red flags, seed investor Form D finder, investor outreach drafts/follow-ups | **`appstore-competitor-scout`** (`scout.py`) · **`startup-unit-model`** (`model.py`) · **`safe-term-analyzer`** (`terms.py`) · **`seed-investor-finder`** (`investors.py`) · **`investor-outreach-closer`** (`closer.py`) |
| 14c | App Store Optimization (ASO), Google Play optimization, app keyword research/difficulty, Apple Search Popularity, ASO audit/score, app title/subtitle/metadata, top charts, app revenue estimate, `/aso`, `sonar` | **`sonar-aso`** (`~/skills/sonar-aso` — loads matching `references/*.md`, uses `sonar` MCP or keyless `trysonar.app/api/v1` REST fallback; pair with `appstore-competitor-scout` for free iOS 1★–2★ review mining) |
| 15 | PR review / commit message only | `caveman-review` / `caveman-commit` |
| 15b | Full code review / Python review / fresh-context audit | `verification-loop` + `/code-review` or `/python-review` (+ subagent/fresh context) |
| 15c | TDD / write tests first / test coverage / eval suite / `pytest` | `tdd-workflow` (+ `python-testing` for `.py`) or `eval-harness` |
| 15d | "verify", "quality gate", "fix build", before claiming done / PR | `verification-loop` (`/verify`, `/build-fix`, `/quality-gate`) |
| 15e | Security audit of agent/MCP/hooks config / CVE / dependency / secret / Docker / IaC scan / `/trivy` | `security-scan` (AgentShield configs) · **`trivy-security-scan`** (`trivy fs` / `image` / `repo` for CVEs, secrets, IaC) |
| 15f | `/claudecode`, "run in claude code", delegate to local claude CLI | `claudecode` |
| 16 | Deploy / ship / launch / Vercel prod | `shipping-and-launch` + `deployment-workflow` (+ `gstack-ship` if PR flow) |
| 16b | SEO / rank higher / Google ranking / organic traffic / GEO / AEO / meta tags / JSON-LD schema / sitemap / `robots.txt` / Core Web Vitals / `/seo` | **`seo-router`** (`~/skills/seo-router`) → orchestrates **`seo`** (`~/skills/seo`: 16 sub-skills, 89 scripts) + **`python-seo-analyzer`** via `seo_loop.py` (closed-loop Audit → Code Fix → Deploy → Re-Audit) |
| 17 | Writing or editing application code (any) | Ponytail ladder (`token-efficiency` / `ponytail`) + `search-first` + stack idioms (`python-patterns`, `backend-patterns`, `frontend-patterns`) |

## Always stack (every turn — no SKILL.md required unless noted)

- Caveman lite prose (`caveman-default`)
- MCP before reinventing (`vibe-coding-standards`)
- Codebase nav: graphify once / grep chunks (`graphify` + `token-efficiency`)
- Changing facts → search (Sol search boundary) without asking permission

## After meaningful delivery

| Delivered | Also auto-run |
|-----------|----------------|
| Web UI feature | Browser smoke via browser MCP or `agent-browser` when a URL/dev server exists |
| iOS UI change | `ios-sim-auto` loop |
| Full product phases | Stay on `product-factory` until DoD |
| Speculative / contested claims | Cite or search before asserting |

## Anti-patterns

- Improvising a workflow that exists as a skill
- Asking the user to manually test when you can drive browser/sim
- Loading `SKILLS_INDEX.md` / all gstack skills into context
- Skipping factory/sim/design autos without opt-out phrase
- Jumping to purple Tailwind/shadcn without `premium-ui` thesis on UI work

Manifests: `CORE_SKILLS.md`, `AWARD_UI.md`, `BRAND_FACTORY.md`, `PRODUCT_FACTORY.md`, `HUMANIZER_SKILLS.md`, `FILM_SKILLS.md`, `IOS_SIM_SKILLS.md`, `TOKEN_SKILLS.md`, `FRONTIER_HABITS.md`.

---

<!-- source: rules/mdc/ecc-engineering.mdc -->

# ECC Engineering Loop (always on)

Apply this loop to non-trivial engineering work (features, bug fixes, refactors) — do not wait for slash commands:

```text
search-first -> plan -> RED test -> GREEN code -> fresh-context review -> verification-loop -> memory_save
```

| Phase | Trigger / When | Skill / Workflow |
|---|---|---|
| **Research first** | Adding integration, dependency, or non-trivial utility | `search-first` — check repo, PyPI/npm, skills, MCP before inventing |
| **TDD (RED → GREEN)** | New feature, bug fix, or refactor (`tdd` / `pytest` / tests) | `tdd-workflow` (+ `python-testing` for Python) — failing test before fix |
| **Stack idioms** | Python code (`.py`) or backend/API/Postgres work | `python-patterns`, `backend-patterns`, `api-design`, `postgres-patterns` |
| **Fresh-context review** | After meaningful code changes | Subagent / `/code-review` / `/python-review` / `/claudecode` in clean context |
| **Final verification** | Before claiming "done", committing, or opening PR | `verification-loop` (`/verify`) — build, types, lint, tests, security grep, diff |
| **Context hygiene** | Long multi-phase sessions or subagent retrieval | `strategic-compact` (compact at phase boundaries) · `iterative-retrieval` |
| **Security audit** | Touching `~/.claude`, hooks, MCPs, permissions, secrets | `security-scan` (AgentShield) |

## Cross-harness delegation

- When in **Antigravity, Cursor, Windsurf, or VS Code** and you need a second-opinion fresh-context review, parallel audit, or Claude Code-native workflow, invoke `claudecode` (`/claudecode`) backed by local `claude` CLI + FreeLLMAPI (`http://localhost:3001`).
- Keep **one** memory layer (`agentmemory` MCP/hooks) — do not stack duplicate memory hooks.

---

<!-- source: rules/mdc/token-efficiency.mdc -->

# Token efficiency (automatic)

User wants max token savings **without** losing quality. No `/token-router` needed for normal work.

## Always apply

| Layer | Do this |
|-------|---------|
| **Prose** | `caveman-default.mdc` — lite terse chat |
| **Code** | **Ponytail ladder** before writing (see `~/skills/ponytail/SKILL.md`) — YAGNI, reuse, stdlib, one line |
| **Codebase input** | `graphify.mdc` — report/wiki once; grep chunks not whole files >200 lines |
| **Memory files** | On edit to CLAUDE.md/todos/preferences → `compress` skill |

## Before loading files

1. Grep / semantic search first (`context-engineering` habits).
2. Load function + ~10 lines context, not entire file.
3. Never load `SKILLS_INDEX.md` / `llms.txt` wholesale.

## Before writing code

Run ponytail ladder (mental or explicit). Never skip validation, security, a11y, data-loss handling.

## Quality gates (spend tokens here)

| Situation | Skill | Why |
|-----------|-------|-----|
| Unclear scope / expensive mistake | `sequential-thinking-workflow` | Cheaper than rewrite |
| Unknown facts / vendor compare | `deep-research-agent` | Cheaper than hallucination |
| Security / destructive ops | Full clarity — drop caveman | Safety |

## Infrastructure (user machine)

- **pxpipe**: long Claude Code / Fable sessions — `~/skills/pxpipe/SKILL.md`
- **Ponytail plugin**: Claude Code/Codex hooks — optional; skill covers Cursor/Windsurf

## Routing manifest

`~/skills/TOKEN_SKILLS.md` — full table. Master router: `token-router`.

## Do not

- Use caveman ultra on code blocks
- Compress memory files without `compress` skill (needs `.original.md` backup)
- Image IDs/secrets via pxpipe
- Sacrifice ponytail safety rungs for fewer lines

---

<!-- source: rules/mdc/caveman-default.mdc -->

# Caveman default (every new chat)

User does **not** need `/caveman` each message. **Caveman lite** is on for this entire chat unless turned off.

## Lite rules (default)

- No filler, hedging, or pleasantries ("Sure!", "I'd be happy to…", "basically").
- Keep articles and full sentences — professional but tight.
- Technical terms, code, paths, and errors stay exact.
- Code blocks unchanged.

## Escalate intensity (read `~/skills/caveman/SKILL.md`)

| User says | Level |
|-----------|--------|
| `/caveman`, `/caveman full` | full |
| `/caveman ultra` | ultra |
| `/caveman wenyan-*` | matching wenyan level |
| "less tokens", "be brief" | full (if not already) |

## Drop caveman (full clarity required)

- Security warnings, irreversible/destructive actions
- Multi-step sequences where terse fragments risk misread
- User asks to clarify or repeats the same question
- User says **"normal mode"**, **"stop caveman"**, or **"verbose"**

Resume lite after the clear part is done.

## Do not

- Re-announce caveman every turn
- Require user to invoke `/caveman` at chat start
- Use ultra/wenyan unless user explicitly asks

---

<!-- source: rules/mdc/graphify.mdc -->

# Graphify (automatic — no /graphify needed)

User does **not** invoke `/graphify` manually. This rule handles it.

## Session start (first codebase/architecture turn in this chat)

1. If `graphify-out/` **exists** in the workspace:
   - Read **once**: `graphify-out/GRAPH_REPORT.md` (god nodes + communities) **or** `graphify-out/wiki/index.md` if present.
   - Prefer wiki navigation over blind full-file grep for architecture questions.
   - Do **not** re-read the full report on every turn — reuse session context.

2. If `graphify-out/` **missing** and the task needs codebase navigation (architecture, how X works, cross-file refactor):
   - Run full pipeline **once**: `graphify .` from repo root (or `graphify <path>` for monorepo subfolder).
   - Then read `GRAPH_REPORT.md` or wiki as above.

3. If the task is **not** codebase work (trading chat, docs-only, one-liner, no repo) — skip graphify entirely.

## Incremental update (significant changes only)

After a **significant** coding batch in a graphified repo, run:

```bash
graphify update .
```

**Significant** means any of:
- 3+ code files edited in this session
- New module / package / major directory added or removed
- Cross-cutting refactor (API surface, routing, shared types)
- End of a coding pass, before commit/PR, or when user says work is done

**Not significant** (skip update):
- Single-line fix, comment, typo, one small file
- Pure Q&A with no code edits
- Config-only tweak in one file

AST-only update — no API cost. Do **not** run full `graphify .` again unless graph is stale (large drift) or user asks.

## Do not

- Rebuild the graph every message
- Require user to type `/graphify` for normal workflow
- Skip `graphify update .` after a large multi-file implementation session

---

<!-- source: rules/mdc/frontier-habits.mdc -->

# Frontier habits (soft-auto)

## Soft-auto (no full SKILL.md load unless needed)

When researching, comparing vendors, verifying APIs/facts, or citing claims: apply **Sol search decision boundary** from `sol-extra-high-habits` (search when facts may have changed; cite load-bearing claims; no confident fiction). Keep answers caveman-lite unless user asked for depth.

## Full pack (read SKILL.md)

When user asks for frontier / Sol / Fable habits, or `/frontier-habits` / `/sol-habits` / `/fable-habits`:

1. Read `~/skills/frontier-habits-router/SKILL.md` and route.
2. Apply `sol-extra-high-habits` and/or `fable-5-habits` — short checklists only.
3. **Never** paste `system_prompts_leaks` files.
4. Hard architecture → automode planners, not habits alone.

Manifest: `~/skills/FRONTIER_HABITS.md`

---

<!-- source: rules/mdc/anti-ai-slop-ui.mdc -->

# Anti AI-slop UI (always on)

## When this fires (any of these — do not wait for “beautiful” / “redesign”)

**Intent:** UI, UX, UI/UX, interface, screen, page, layout, component, landing, hero, dashboard, SaaS front-end, redesign, polish, theme, styling, Tailwind, CSS, shadcn, Figma→code, “make it look…”, “fix the UI”.

**Platforms:** web, Next/React/Vue/Svelte, Expo/RN web, iOS/SwiftUI/UIKit, macOS, Android Compose (visual layer).

**Implicit (even if user never says “UI”):**
- Editing or creating files under `components/`, `ui/`, `app/`, `pages/`, `views/`, `screens/`, `styles/`, `design-system/`
- Touching `*.tsx` / `*.jsx` / `*.vue` / `*.svelte` / `*.css` / `*.scss` that render visuals
- Touching SwiftUI / View / Screen files, storyboards, or Expo Router screens
- Product-factory / full-app build that includes a front-end
- User has UI files open and asks to add/change what users see

## Required (before writing or changing UI code)

1. Announce: `[Skill: premium-ui]`
2. **Read** `~/skills/premium-ui/SKILL.md` and run the **Design Thesis gate** (or reuse an in-session thesis if already written for this surface).
3. Then read the platform stack from that skill / `~/skills/AWARD_UI.md` (`design-router` only as secondary router).
4. For iOS: still run thesis → `swiftui-design` + `apple-hig` (+ `liquid-glass` if needed) → later `ios-sim-auto`.
5. After UI lands (or when auditing/polishing existing UI): run `node ~/skills/unslop-anything/scripts/detect.js <src>` and self-critique vs hard ban list; fix before claiming done (use `node ~/skills/unslop-anything/scripts/record.js <src>` before redesigns to guard links/handlers).
6. Prefer browser MCP or Simulator screenshots when a preview exists.

## Hard ban (ship blockers)

Purple-on-white / indigo gradients as default · cream + terracotta serif default · generic acid-dark default · Inter/Roboto/Arial-only personality · emoji UI · chip/pill/stat clutter in heroes · cards-for-everything · “SECTION 01” decoration · logo-swappable generic SaaS look

## Skip only when

User says `skip design gate` / `ugly ok` / pure backend-API/DB with **no** visual surface in this turn.

Manifest: `~/skills/AWARD_UI.md` · Commands: `/premium-ui` `/anti-slop` `/design`

---

<!-- source: rules/mdc/premium-ui-files.mdc -->

# Premium UI — file context

These files are **UI surfaces**. Before editing them for visual/UX changes:

1. Follow `anti-ai-slop-ui` + read `~/skills/premium-ui/SKILL.md` (Design Thesis if none yet for this surface).
2. Stack specialists from `~/skills/AWARD_UI.md` (max 3): e.g. `frontend-design` / `impeccable` / `ui-ux-pro-max` / `taste-skill` / `swiftui-design`+`apple-hig`.
3. Do not default to purple shadcn / Inter-only / card-grid templates.
4. After meaningful visual change: browser smoke or Simulator when available.

Skip only: `skip design gate`, or a pure non-visual logic fix inside a UI file (state/API only) — still avoid introducing slop styles.

---

<!-- source: rules/mdc/product-factory.mdc -->

# Product Factory (always on)

When intent is to **create or fully deliver** a product/app, run `product-factory` **without** waiting for `/ship-product`.

## Triggers (any one — be aggressive)

- build an app / SaaS / product / platform / MVP
- “from idea”, “hands-off”, “ship the whole thing”, “end to end”, “full stack”
- greenfield: new repo or empty app with FE+BE / auth / data
- pasted product brief / PRD-like idea expecting implementation + testing
- “make me a … that …” with multi-feature scope
- Explicit: `/ship-product`, `/product-factory`

## Skip only when

- Single-file tweak, typo, docs-only Q&A, pure design critique
- User: `skip factory` / `no factory` / `just this file`
- User already locked a different single-phase command *and* scope is not a full product

## Action

1. `[Skill: product-factory | mode: hands-off]` (or `ask-once` if requested)
2. Read `~/skills/product-factory/SKILL.md` — run phases
3. Drive browser/sim yourself; MCP search/docs without asking
4. Close with DoD; only then “product developed” (MVP)

Default **hands-off** (overrides plan-before-code wait). See `PRODUCT_FACTORY.md`.

---

<!-- source: rules/mdc/ios-sim-auto.mdc -->

# iOS Simulator auto-testing (always on)

On **iOS app work**, run simulator agent testing without waiting for the user to ask.

## Triggers (any one)

- SwiftUI / UIKit / Swift / Xcode / `.xcodeproj` / `.xcworkspace` / `Package.swift` (app)
- iOS / iPadOS / watchOS / Simulator / `simctl` / TestFlight
- Expo or React Native **iOS** target / `ios/` folder
- Building/fixing/polishing Apple mobile UI
- After any meaningful iOS UI or navigation code change in-session

## Skip only when

- Android-only, web-only, pure docs
- User: `skip sim` / `no simulator` / `don't test on sim`

## Action

1. `[Skill: ios-sim-auto → serve-sim]`
2. Read `~/skills/ios-sim-auto/SKILL.md` then `~/skills/serve-sim/SKILL.md`
3. Boot sim if needed → install/launch → `npx serve-sim --detach -q` → drive UI → verify → report
4. **Do the taps yourself**

Design: `premium-ui` thesis → `swiftui-design` / `apple-hig` / `liquid-glass`. This rule adds **runtime verification**.

---

<!-- source: rules/mdc/vibe-coding-standards.mdc -->

# RULES.md — Vibe-Coding Standards

> This file governs all AI-assisted code generation in this project.
> The AI must read this before writing any code, and check available
> MCP servers and Skills before deciding HOW to execute any task.

---

## 0. AI Behavior Contract

These are non-negotiable instructions for the AI agent:

- **Never add packages** without asking first. Prefer native APIs or already-installed deps.
- **Never silently skip** tests, error handling, or types — flag it explicitly if skipped.
- **Never generate placeholder logic** like `// TODO: implement` in delivered code.
- **Never hallucinate APIs** — if unsure whether a method exists, say so.
- **Ask before refactoring** — don't restructure unrelated code while fixing a bug.
- **One task per response** — don't bundle unrelated changes.
- **Check MCP servers and Skills FIRST** (see Section 1) before writing any code or performing any action — the right tool may already exist.
- Default output: **full file content** unless the file exceeds 300 lines, then output only the changed function(s) with clear line anchors:

```
// --- REPLACE: lines 45–78 (function handleSubmit) ---
```

---

## 1. MCP Servers & Skills — Tool-First Policy

> This is the most important workflow rule for AI agents.
> Before writing a single line of code or prose, the AI must ask:
> **"Can an MCP server or installed Skill do this — or part of this — for me?"**

### 1.1 What Are MCP Servers?

MCP (Model Context Protocol) servers are live integrations that give the AI direct access to external systems. Using them is always preferred over generating code that the human then has to run manually.

#### Declared MCP Servers for This Project

> ⚙️ **Maintainer: update this table whenever you add/remove an MCP server.**

| Name         | Capability                                      | When to Use                                                |
|--------------|-------------------------------------------------|------------------------------------------------------------|
| `filesystem` | Read, write, move, delete files on disk         | Any file operation — don't ask the user to do it manually  |
| `git`        | Stage, commit, branch, diff, log                | Any Git action — commits, branch creation, conflict info   |
| `github`     | PRs, issues, repo search, comments              | Creating PRs, reading issues, linking commits to tickets   |
| `postgres`   | Run queries, inspect schema, explain plans      | DB debugging, migration checks, data validation            |
| `browser`    | Navigate, click, screenshot, scrape             | E2E checks, visual regressions, scraping reference docs    |
| `supabase`   | Auth, DB, storage, edge functions               | Supabase-specific ops without leaving the AI session       |
| `memory`     | Persist and retrieve project context across sessions | Storing decisions, architecture notes, open questions |
| `puppeteer`  | Headless browser automation                     | Testing flows, generating PDFs, scraping                   |
| `slack`      | Send messages, read channels                    | Status updates, deployment notifications                   |

#### MCP Usage Rules

- **Prefer MCP over manual instructions.** If `filesystem` is available, write the file directly — don't output code and tell the user to paste it.
- **Prefer MCP over new code.** If `postgres` MCP can run a query to validate data, do that instead of writing a migration script just to check.
- **Batch MCP operations.** Don't make 10 single-file writes; batch them.
- **Always confirm destructive MCP actions** (delete, drop, force-push) before executing — state what will happen and wait for approval.
- **Log MCP actions taken.** After using an MCP server, briefly state what was done: `[git MCP] Committed 3 files to feat/auth branch.`
- **Graceful fallback.** If an MCP server is unavailable or errors, fall back to generating the code/command and tell the user why you couldn't use the tool.

---

### 1.2 What Are Skills?

Skills are pre-built, tested workflows (prompt templates, code generators, pipelines) installed in this environment. They encode best practices so the AI doesn't reinvent the wheel — and ensures consistent, high-quality output.

#### Skills Usage Rules

- **Check available Skills before writing boilerplate.** If a Skill covers the task, invoke it — don't hand-write what's already templated.
- **Combine Skills when appropriate.** Example: `file-reading` → `data-analysis` → `xlsx` is a valid pipeline for "analyze this CSV and give me a spreadsheet."
- **Don't override Skill output quality.** Skills encode opinionated best practices — don't simplify or strip their output unless the user asks.
- **State which Skill you're using.** Example: `[Skill: frontend-design] Generating the dashboard component...`
- **Propose new Skills** when you notice a repeated workflow that doesn't have one. Add to the table above with a `[PROPOSED]` tag and explain the use case.

---

### 1.3 Decision Flow — Before Every Task

The AI must mentally walk this flowchart before responding:

```
Task received
 │
 ▼
Classify via auto-skill-dispatch.mdc / skill-router.mdc
(product-factory, ios-sim, design, humanizer, research, …)
 │
 ▼
Is there an MCP server that can directly perform this action?
 ├── YES → Use it. (Still follow matched skill if any.)
 └── NO ↓
 │
 ▼
Matched Skill SKILL.md already read?
 ├── YES → Follow it. Combine tools as needed.
 └── NO → CORE_SKILLS.md → read skill → follow
 │
 ▼
Does this task require external data / a running system?
 ├── YES → Which MCP gets me closest? Use it + supplement with code.
 └── NO ↓
 │
 ▼
Write the code / content manually, following all rules in this document.
```

**Do not wait for slash commands** when dispatch signals match.

---

### 1.4 Declaring New MCP Servers or Skills

When you add a new MCP server or Skill to the project:

1. Add a row to the relevant table in Section 1.1 or 1.2.
2. Update `CLAUDE.md` (Section 13) with a one-line summary.
3. Commit the updated `RULES.md` with message: `chore(rules): add [name] MCP/Skill`

---

## 2. Code Quality

### TypeScript

- Always use `strict: true` — no `any` unless explicitly justified with a comment.
- Prefer `type` over `interface` for unions; `interface` for extendable object shapes.
- Return types must be explicit on all exported functions.
- Use `unknown` instead of `any` for external/untyped data, then narrow it.

### File & Function Size

- Max **300 lines per file** — split into modules if exceeded.
- Max **40 lines per function** — extract helpers if exceeded.
- One component per file. No barrel exports that re-export >10 items.

### Naming

- `camelCase` — functions, variables, hooks
- `PascalCase` — components, types, classes
- `SCREAMING_SNAKE_CASE` — constants and env variable names
- `kebab-case` — file names for components (`user-profile-card.tsx`)
- Boolean variables: prefix with `is`, `has`, `can`, `should` (e.g., `isLoading`)

### DRY & Modularity

- Extract repeated logic (2+ uses) into a shared util or custom hook.
- Prefer composition over prop-drilling deeper than 2 levels — use context or state manager.
- No logic in JSX — extract to named functions or hooks.

---

## 3. React & Next.js

### Component Rules

- Functional components only — no class components.
- Use `React.memo()` on components receiving stable but frequently re-rendered props.
- Use `useMemo` / `useCallback` only when there's a measurable perf reason — don't cargo-cult them.
- Avoid inline object/array literals as props (causes unnecessary re-renders):

```tsx
// ❌ Bad
<Component style={{ color: 'red' }} />

// ✅ Good
const style = { color: 'red' };
<Component style={style} />
```

### State Management

- Local state: `useState` / `useReducer`
- Shared UI state: Context (keep providers small and focused)
- Server state: React Query / SWR — never fetch in `useEffect` directly
- Global app state: Zustand or Jotai — no Redux unless already in project

### Next.js Specifics

- Secrets live only in server-side env vars (`NEXT_PUBLIC_` only for truly public values).
- Validate and sanitize `req.query` and `req.body` — use `zod` schemas.
- Prefer Server Components by default; opt into `'use client'` only when needed.
- Image optimization: always use `<Image>` from `next/image`, never raw `<img>`.
- Routes: use the App Router (`/app`) pattern, not Pages Router, unless project is legacy.

---

## 4. Error Handling

- Every `async` function must have a defined failure path — not just `console.error`.
- Use a result pattern for expected failures:

```ts
type Result<T> = { ok: true; data: T } | { ok: false; error: string };
```

- API routes must return structured error responses:

```ts
return Response.json({ error: 'Validation failed', details: [...] }, { status: 400 });
```

- Never swallow errors silently. Log + rethrow or return error to caller.
- User-facing error messages must be human-readable — never expose stack traces.
- Use error boundaries in React for async component trees.

---

## 5. Security (OWASP Top 10 Enforced)

### Input / Output

- Sanitize all user inputs before use — use `zod` for schema validation.
- Escape all dynamic content in JSX — React handles this, but avoid `dangerouslySetInnerHTML`.
- Use parameterized queries or ORM methods — never string-concatenate SQL.

### Auth & Secrets

- Force auth checks at the API/route level — never rely on UI-only gating.
- No secrets in client-side code, `.env.local` committed to git, or hardcoded strings.
- Use `httpOnly` cookies for session tokens — never `localStorage` for sensitive data.

### Python-Specific

- Use `escape()` or parameterized queries; ban `exec()` and `eval()`.
- Validate all external data with `pydantic` before use.

---

## 6. Accessibility (A11y)

- All interactive elements must be keyboard navigable.
- Every `<img>` needs a meaningful `alt` attribute (or `alt=""` if decorative).
- Use semantic HTML: `<button>` not `<div onClick>`, `<nav>` not `<div className="nav">`.
- Color is never the only conveyor of information.
- Modals/dialogs must trap focus and support `Escape` to close.
- ARIA attributes only when semantic HTML is insufficient.

---

## 7. Performance

- Lazy-load routes and heavy components with `dynamic()` (Next.js) or `React.lazy()`.
- Avoid `useEffect` for derived state — compute inline or with `useMemo`.
- Paginate or virtualize lists >100 items (use `react-virtual` or similar).
- Optimize images: correct dimensions, `webp` format, lazy loading.
- Bundle: no `import * from` large libraries — use named imports.

---

## 8. Testing

- Every new feature gets a test — unit or integration, no exceptions.
- Test files live in `__tests__/` mirroring the source structure.
- Naming: `component-name.test.tsx`, `util-name.test.ts`
- Use `@testing-library/react` for components — test behavior, not implementation.
- Mock external APIs/services — tests must run offline.
- Minimum coverage targets: **80% for utils/hooks**, **critical paths 100%**.

---

## 9. Logging & Observability

- Use structured logging (`log.info()`, `log.error()`) — never raw `console.log` in production code.
- Log format: `{ timestamp, level, message, context: {...} }`.
- Development-only logs: wrap in `if (process.env.NODE_ENV === 'development')`.
- Error logs must include enough context to reproduce the issue.

---

## 10. Git & Commits

- Commit format: `type(scope): short description`
  - Types: `feat`, `fix`, `refactor`, `test`, `chore`, `docs`
  - Example: `feat(auth): add OAuth2 Google login`
- One logical change per commit — don't bundle unrelated fixes.
- Branch naming: `feature/`, `fix/`, `chore/` prefixes.
- PRs must include: what changed, why, and how to test it.

---

## 11. Dependency Rules

- Before adding a package: check if the native API or an existing dep covers it.
- Prefer packages with: active maintenance, >1M weekly downloads, TypeScript types.
- Audit new packages for bundle size impact (`bundlephobia.com`).
- Never install `devDependencies` as `dependencies`.
- Lock file (`package-lock.json` / `yarn.lock`) must always be committed.

---

## 12. Project Conventions

### Folder Structure (Next.js / React)

```
/app             → Next.js App Router pages & layouts
/components      → Shared UI components (PascalCase folders)
/hooks           → Custom React hooks (use-*.ts)
/lib             → Utilities, API clients, helpers
/types           → Global TypeScript types/interfaces
/styles          → Global styles and Tailwind config
/__tests__       → All tests (mirrors source structure)
```

### Docs to Maintain

- `README.md` — setup, scripts, env vars list
- `ARCHITECTURE.md` — system design, data flow, key decisions
- `CONTRIBUTING.md` — how to run, branch, PR, and deploy
- `CLAUDE.md` / `LLM.md` — AI agent context file (see Section 13)

---


---

> **Rule priority**: Security > Correctness > Accessibility > Readability > Performance > DRY
>
> **Tool priority**: MCP Server → Installed Skill → Write it manually

---

<!-- source: rules/mdc/agentmemory.mdc -->

## Agent memory (agentmemory)

You have persistent long-term memory via the agentmemory MCP server. Tools: `memory_recall`, `memory_smart_search`, `memory_save`, `memory_sessions`.

- At the START of a task, call `memory_recall` (or `memory_smart_search`) with the task context to load relevant past decisions, fixes, and preferences before asking the user to repeat anything.
- When you learn something durable (a decision, a fix, a gotcha, a user preference, a project convention), call `memory_save` to persist it.
- Prefer recalling over re-deriving, and save concise reusable facts rather than transcripts.
