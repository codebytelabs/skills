# Core Skills Manifest

> Compact routing table for automatic skill selection.  
> Full catalogue (208 skills): `SKILLS_INDEX.md` or `llms.txt` — **lookup only; never load entire file into context.**

Path pattern: `~/skills/<folder>/SKILL.md`

---

## Product Factory (idea → shipped MVP)

> Manifest: `PRODUCT_FACTORY.md` — `/ship-product` or `/product-factory`  
> Auto: `~/.cursor/rules/product-factory.mdc`. Packs: Addy Osmani + Garry Tan gstack + local automode.

| When | Skill / Command |
|------|-----------------|
| Build whole app / SaaS from an idea (hands-off) | `product-factory` / `/ship-product` |
| Route only | `product-factory-router` / `/product-factory` |
| Phase: spec / plan / build / test / review / ship | `/pf-spec` … `/pf-ship` |
| Iterate until green | `ralph-loop` |
| Anti-laziness / gates / “don’t stop until done” | `unlazy` / `/unlazy` — `GATES.md` + runnable checks |
| Virtual eng team (QA/browse/ship) | `gstack` / `gstack-qa` / `office-hours` / `autoplan` |
| Lifecycle specialists | `spec-driven-development`, `shipping-and-launch`, … |

Opt out: `skip factory` / `no factory`.

---

## Award / Premium UI (anti AI-slop)

> Manifest: `AWARD_UI.md` — `/premium-ui` / `/anti-slop` / `/design`  
> Auto: `anti-ai-slop-ui.mdc` on any UI work.

| When | Skill / Command |
|------|-----------------|
| Any production UI (web/SaaS/iOS/landing) | `premium-ui` thesis → platform stack |
| Route only | `design-router` |
| Force critique vs ban list | `/anti-slop` |

---

## Brand Factory (naming + kit)

> Manifest: `BRAND_FACTORY.md` — `/brand-factory` / `/name-brand` / `/brand-kit`  
> Auto: brand/naming/domain signals via `auto-skill-dispatch`.

| When | Skill / Command |
|------|-----------------|
| Full brand (name → domain → kit) | `brand-factory` |
| Names only | `brand-naming` / `/name-brand` |
| Domain clearance | `domain-name-brainstormer` (RDAP + Vercel MCP) |
| Guidelines / tokens | `brand-guidelines` → `BRAND.md` |
| Visual identity boards | `brandkit` / `/brand-kit` + `logo-creator` |
| Product exists, brand doesn’t land | `ron-draper` |

---

## Session defaults (automatic — user does not invoke)

Handled by Cursor alwaysApply rules — **no slash required** when signals match:

`auto-skill-dispatch.mdc` · `skill-router.mdc` · `anti-ai-slop-ui.mdc` · `premium-ui-files.mdc` · `graphify.mdc` · `caveman-default.mdc` · `token-efficiency.mdc` · `ios-sim-auto.mdc` · `product-factory.mdc` · `vibe-coding-standards.mdc`

| Default | When | Action |
|---------|------|--------|
| **Auto skill dispatch** | Every turn | Classify → read matching `SKILL.md` → execute (`auto-skill-dispatch.mdc`) |
| **Graphify read** | First codebase/arch turn in chat | If `graphify-out/`: read `GRAPH_REPORT.md` or `wiki/index.md` **once** |
| **Graphify build** | Same, but no `graphify-out/` yet | `graphify .` once, then read report |
| **Graphify update** | Significant edit batch (3+ files, new module, refactor, end of coding pass) | `graphify update .` — not every tiny fix |
| **Caveman lite** | Every new chat | Terse professional tone; off: "normal mode" / security / destructive ops |
| **Caveman full/ultra** | User says `/caveman`, "less tokens" | Read `~/skills/caveman/SKILL.md` |
| **Code writes** | Every coding task | Ponytail ladder in `token-efficiency.mdc` + `~/skills/ponytail/SKILL.md` |
| **Product factory** | New app / full-product idea | `product-factory.mdc` → `product-factory` hands-off — see `PRODUCT_FACTORY.md` |
| **iOS sim** | iOS / SwiftUI / Expo iOS work | `ios-sim-auto.mdc` → `serve-sim` |
| **Research** | Unknown facts / lookup / compare / deep dive / URL read | **`agent-reach`** (`web search` / `read`) + `deep-research-agent` (auto via dispatch); stack **`watch`** when research hinges on a video’s **visual** content |
| **Internet eyes** | Twitter/Reddit/Instagram/Facebook/YT captions/XHS/Bilibili/V2EX/Xueqiu/LinkedIn/GitHub/social URLs / “what people say” | **`agent-reach`** → `~/skills/agent-reach/SKILL.md` (auto-invoke via dispatch) — complements gstack/`agent-browser` limbs |
| **Launch & marketing video** | `/brag`, `/brag-slim`, “make a launch/marketing video”, “marketing content”, “turn this project into a video” | `brag` → `~/skills/brag/SKILL.md` (`brag-slim` + `hyperframes` CLI) |
| **Watch video** | YouTube/TikTok/Loom URL, local `.mp4`, screen recording, “what’s on screen”, `/watch` | `watch` → `~/skills/watch/SKILL.md` — frames + transcript; transcript-only → `agent-reach` or `--detail transcript` |
| **Design** | Any UI (chat intent **or** UI file globs) | `premium-ui` thesis → platform stack (`anti-ai-slop-ui.mdc` + `premium-ui-files.mdc`) |
| **Brand** | Naming / domain / brand kit / identity | `brand-factory` (`BRAND_FACTORY.md`) |
| **Humanize** | AI detector / plagiarism / style rewrite | `humanizer-router` (auto via dispatch) |

## Token & context (on demand)

| When | Skill | Action |
|------|-------|--------|
| Token strategy / which tool | `token-router` | Read `TOKEN_SKILLS.md` |
| Long Claude Code / Fable proxy | `pxpipe` | `npx pxpipe-proxy` + `ANTHROPIC_BASE_URL` |
| Large files, context pressure | `context-engineering` | Grep → chunk → summarize |
| User edits `CLAUDE.md`, memory | `compress` | Caveman compress + `.original.md` backup |
| Complex multi-step before code | `sequential-thinking-workflow` | Hypothesis → evidence → plan |
| Unknown facts / vendor compare | `deep-research-agent` | Multi-source research |
| Social platforms / YT captions / clean URL read | `agent-reach` | Read-only JSON CLI (`agent-reach channels` / `agent-reach read <url>`) |
| Video watch (multimodal) / screen recording | `watch` / `/watch` | `~/skills/watch`; stack on research when YT needs visuals |
| PR / commit terse | `caveman-review` / `caveman-commit` | One-line / ≤50 char subject |

---

## Film & Higgsfield (AI image / video)

> Full manifest: `FILM_SKILLS.md`. Default generate: `openart-router`. Higgsfield for Soul/3D/studios.

| When | Skill / Command |
|------|-----------------|
| OpenArt image/video (subscription) | `openart-router` / `/openart` |
| Any Higgsfield gen (Soul, 3D, studios) | `higgsfield-router` / `/higgsfield` |
| Greenfield multi-shot project | `film-producer` / `/producer` |
| Story → screenplay → beats | `film-director` / `/director` |
| Storyboard panels | `film-storyboard` / `/storyboard` |
| Cinema spec → prompt | `film-cinematographer` / `/cinematographer` |
| Multi-model prompts | `film-prompt-engineer` / `/prompt-engineer` |
| Character / Soul bible | `film-character-bible` / `/character-bible` |
| Credit tiers draft→hero | `film-credit-optimizer` / `/credit-optimizer` |
| Product / UGC ad | `film-ad-creator` / `/ad-creator` |
| YouTube retention | `film-youtube-director` / `/youtube-director` |
| Non-Higgsfield fallback | `fal-generate`, `fal-kling-o3`, `sora` |
| Cloud generation (RunPod serverless ComfyUI / Pods / Civitai orchestration), pay-per-use | `cloud-gpu-gen` / `/cloud-gpu-gen` |
| Multi-shot character/lookbook photoshoot prompts | `photoshoot` / `/photoshoot` (`photoshoot.py`) |
| Launch / product demo video from codebase | `brag` / `/brag` (`brag-slim`, `hyperframes`) |
| **3D mesh / CAD** | `render-3d-router` / `/render-3d` — see `RENDER_3D.md` |

---

## Fiction & narrative prose

> Full manifest: `FICTION_SKILLS.md` — start with `fiction-router` or `/fiction`.

| When | Skill / Command |
|------|-----------------|
| Write story, novel chapter, short fiction | `fiction-router` / `/fiction` |
| Story bible → outline → draft → critique | `fiction-writer` / `/fiction-writer` |
| Adversarial QC / "less AI-written" | `fiction-critic` / `/fiction-critic` |
| Screenplay for filming (not literary prose) | `film-director` → `FILM_SKILLS.md` |

---

## Humanizer (AI → human prose)

> Manifest: `HUMANIZER_SKILLS.md` — `/humanizer` or `/humanize`

| When | Skill / Command |
|------|-----------------|
| Humanize, detector, plagiarism, style rewrite | `humanizer-router` / `/humanizer` |
| Parse `style: journalistic` / `tone: hemingway` | `humanizer` |
| Turnitin / deplagiarize | `humanizer` workflow `full` |

Upstream: `~/HumanizerNinja` (humanizer.ninja)

---

## Frontier habits (cheap-model upgrade)

> Manifest: `FRONTIER_HABITS.md` — `/frontier-habits`, `/sol-habits`, `/fable-habits`  
> Distilled patterns from public Sol/Fable prompt research — **not** leak pastes.

| When | Skill / Command |
|------|-----------------|
| Unsure which habit pack | `frontier-habits-router` / `/frontier-habits` |
| Search / cite / verify / verbosity dial | `sol-extra-high-habits` / `/sol-habits` |
| MCP-silent, prose discipline, admit mistakes | `fable-5-habits` / `/fable-habits` — keep; Superpowers ≠ Fable |
| Need frontier **weights** for hard plan | Automode planners (Fable/GPT/Sol) — habits alone insufficient |

---

## Financial, Hedge Fund & Trading Suite

> Master superlink: `financial` / `/financial` — auto-routes across quant, execution, risk, valuation, and fund admin.

| When | Skill |
|------|-------|
| **Master Orchestrator (All Financial/Fund Tasks)** | **`financial`** (`/financial`, `/hedgefund`, `/portfolio`) |
| Live portfolio review, equity, buying power & rebalance | `portfolio-manager` (Alpaca) |
| Market regime detection & adaptive risk governance | `risk` + `regime` (MoonshotX) |
| Institutional DCF models (5-yr projections, WACC, sensitivity) | `dcf-model` (`/dcf`) |
| Peer valuation & comparable companies (multiples, benchmarking) | `comps-analysis` (`/comps`) |
| Post-earnings analysis, 10-Q/10-K extraction, beat/miss & guidance | `earnings-analysis` (`/earnings`), `sec-xbrl-analyst` (SEC XBRL facts) |
| Institutional 13F holdings reverse-engineering & QoQ diff | `sec-13f-copycat` (`edgar13f.py`) |
| Congressional stock trade disclosures (Pelosi / House PTRs) | `congress-ptr-tracker` (`ptr.py`) |
| SEC 8-K material filings & ticker RSS news monitor | `sec-8k-news` (`news.py`) |
| Cost-basis lots, tax-loss harvesting & 30-day wash-sale checks | `tax-lot-harvester` (`lots.py`) |
| Long/short investment thesis & catalyst tracker | `thesis-tracker` (`/thesis`) |
| Fund administration NAV tie-out & capital account reconciliation | `nav-tieout` (`/nav`) |
| App Store competitor 1★/2★ review mining (`scout.py`) | `appstore-competitor-scout` |
| App Store & Google Play ASO, keyword difficulty, ASO audit, metadata & top charts (`/aso`) | **`sonar-aso`** (keyless `sonar` MCP + REST API; pairs with `appstore-competitor-scout`) |
| 36-month startup unit economics, burn & runway model (`model.py`) | `startup-unit-model` |
| SAFE / priced-round dilution math & term sheet trap scan (`terms.py`) | `safe-term-analyzer` |
| Seed investor ranking + SEC Form D search (`investors.py`) | `seed-investor-finder` |
| Personalized investor outreach drafts, follow-ups & `.ics` booking (`closer.py`) | `investor-outreach-closer` |
| Systematic alpha research, factor models, statistical arbitrage | `quantitative-research`, `quant` |
| Backtesting strategy, slippage & robustness checks | `backtesting-trading-strategies` + `backtest-expert` |
| Chart screenshot / weekly technical analysis | `technical-analyst` |
| Trending tokens, hype, meme ranks, smart-money inflow | `crypto-market-rank`, `trading-signal` |
| Live Crypto.com trade / balances | `crypto-com-app`, `crypto-com-exchange` |
| MoonshotX stack (`localhost:8000`) | `trade`, `regime`, `risk`, `market-brief`, `review-trades` |

---

## Development (daily)

| When | Skill |
|------|-------|
| Multi-step build (Opus plan → build → burst) | `/auto-opus-composer` |
| Multi-step build (Fable plan → build → burst) | `/auto-fable-composer` |
| Fast Composer-only automode | `/auto-composer` |
| Budget GLM plan + Fast build | `/economical-intelligence` or `/glm52-max-composer-fast` |
| Fable plan + Fast build only | `/fable5-composer-fast` |
| Opus plan + Fast build only | `/opus48-composer-fast` |
| Opus Max plan + Fast build | `/opus48-max-composer-fast` |
| Opus 5 XHigh plan + Grok 4.5 High Fast build | `/opus5-xhigh-grok45-fast` |
| Kimi K3 Max plan + Grok 4.5 High Fast build | `/kimi-k3-max-grok45-fast` |
| GPT-5.5 plan + Fast build only | `/gpt55-composer-fast` |
| GPT-5.5 XHigh plan + Fast build | `/gpt55-xhigh-composer-fast` |
| Grok 4.5 XHigh plan + Fast build | `/grok45-xhigh-composer-fast` |
| Sonnet 5 Max plan + Fast build | `/sonnet5-max-composer-fast` |
| Sonnet 5 XHigh plan + Fast build | `/sonnet5-xhigh-composer-fast` |
| UI / landing / polish shipped interfaces | `premium-ui` → platform stack (`AWARD_UI.md`) |
| iOS / Apple platforms | `premium-ui` → `swiftui-design` + `apple-hig` + `liquid-glass` |
| iOS runtime / Simulator testing (auto) | `ios-sim-auto` → `serve-sim` — see `IOS_SIM_SKILLS.md` / `/serve-sim` |
| Systematic debug | `debugging-systematic` |
| PR babysit / CI loop | `babysit` (Cursor built-in: `~/.cursor/skills-cursor/babysit`) |
| Browser QA / preview | `agent-browser` |
| SEO / GEO / AEO / Schema / Core Web Vitals / Rank Loop | **`seo-router`** (`/seo`) → `seo` (`Agentic-SEO-Skill`) + `python-seo-analyzer` (`seo_loop.py`) |
| Reverse engineer / decompile / inspect binaries / ASAR / APK / AgentEnv | `reverse-engineer-anything` (`rea`, v64 / `rea-agents@7.2.0`) |
| Clone / rebuild a live SaaS product via browser (screens, rules, data model, tokens, PRD, `BUILD.md`) | `reverse-engineering-saas` (`res`, Node 22+ scripts; pairs with `rea` + `product-factory`) |
| Grill requirements / interview with docs / GLOSSARY & ADR | `grill-with-docs` + `domain-modeling` |
| Break spec/plan into vertical slices / tracer-bullet ticket graph / triage / diagnose bugs / author agent docs | `to-spec` · `to-tickets` (`implement-spec`) · `triage` · `diagnosing-bugs` · `writing-for-agents` · `setup-matt-pocock-skills` |
| Codebase architecture review / deep modules / HTML report | `improve-codebase-architecture` + `codebase-design` |
| Session handoff / compact conversation for agent relay | `handoff` |
| Create or update Cursor rules | `create-rule` (built-in) |

---

## ECC Engineering Loop (cross-harness)

| When | Skill / Workflow |
|---|---|
| Research existing tools/packages/code before building | `search-first` |
| TDD (RED failing test → GREEN minimal code → REFACTOR) | `tdd-workflow` (`/tdd`), `python-testing` |
| Python / Backend / API / Postgres / Frontend idioms | `python-patterns`, `backend-patterns`, `api-design`, `postgres-patterns`, `frontend-patterns` |
| 6-phase verification before claiming done (build, types, lint, tests, security, diff) | `verification-loop` (`/verify`, `/quality-gate`, `/build-fix`) |
| Fresh-context code or Python review | `/code-review`, `/python-review` |
| Eval-driven development & regression grading | `eval-harness` |
| Logical context compaction & subagent retrieval | `strategic-compact`, `iterative-retrieval` |
| Cost-aware LLM pipelines & autonomous DAG loops | `cost-aware-llm-pipeline`, `autonomous-loops` |
| Visual plan annotation & approval in browser | `plan-canvas` |
| Agent/hook/MCP/settings security audit (AgentShield) & CVE/secret/IaC scan | `security-scan`, `trivy-security-scan` (`/trivy`) |
| Delegate to local Claude Code CLI (FreeLLMAPI) | `claudecode` (`/claudecode`) |

---

## Design & UI/UX (read `premium-ui` first — auto everywhere)

| When | Skill |
|------|-------|
| **Any UI/UX task** (start here) | `premium-ui` → then platform recipe |
| Route / pick specialist only | `design-router` |
| iOS / iPadOS / macOS native UI | `premium-ui` → `swiftui-design` + `apple-hig` |
| Apple Liquid Glass | `liquid-glass` |
| iOS Simulator agent testing (auto on iOS work) | `ios-sim-auto` → `serve-sim` / `/serve-sim` |
| Web landing / marketing | `frontend-design` → `taste-skill` / `high-end-visual-design` → `impeccable` |
| Web / SaaS / dashboard | `frontend-design` → `impeccable` → `ui-ux-pro-max` → `shadcn-ui` |
| Web/mobile mockup images | `imagegen-frontend-web` / `imagegen-frontend-mobile` |
| Paywall / pricing UI | `paywall-upgrade-cro` |
| Login / auth flows | `login-flow` |
| Redesign / anti-slop audit & polish (web & mobile) | `unslop-anything` (`/unslop-anything` + `detect.js` / `record.js`) + `redesign-existing-projects` / `impeccable` |
| A11y pass | `accessibility-a11y` |
| Figma → code | `figma-implement-design` |

---

## Documents & creative

| When | Skill |
|------|-------|
| Word / PDF / slides / spreadsheets | `docx`, `pdf`, `pptx`, `slides` |
| Decks / presentations HTML | `frontend-slides`, `ppt-keynote` |
| Find or install a new skill | `find-skills` |

---

## MCP-first (before any skill)

Check live MCP tools before writing scripts: `github`, `playwright`, `filesystem`, `perplexity-ask`, `brave-search`, `memory`, `sequential-thinking`.  
Sync source: Windsurf `mcp_config.json` → `~/skills/scripts/sync-mcp.sh`
