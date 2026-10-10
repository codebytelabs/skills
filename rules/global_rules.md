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
- **Token stack (automatic):** prose → caveman lite; code → ponytail YAGNI ladder; codebase → graphify wiki + grep/chunk (`TOKEN_SKILLS.md`). Never skip security/validation for token savings.
- **iOS Simulator testing (automatic):** On iOS/SwiftUI/Expo-iOS app work, follow `ios-sim-auto` → `serve-sim` after UI/code changes. Boot/drive the Simulator yourself — do not ask the user to tap. Opt out: `skip sim` / `no simulator`. See `IOS_SIM_SKILLS.md`.
- **Product Factory (automatic):** On new app / full-product ideas, follow `product-factory` (research→spec→build FE+BE→browser/sim QA→ship→DoD). Hands-off by default — do not ask the user to click through. Opt out: `skip factory` / `no factory`. See `PRODUCT_FACTORY.md`.
- **Auto skill dispatch (automatic):** Before acting, classify the user turn and load the matching skill (`deep-research-agent`, `premium-ui`/`design-router`, `humanizer`, `gstack-investigate`, `source-driven-development`, film/fiction routers, trading skills, etc.). Do not wait for slash commands. Cursor: `auto-skill-dispatch.mdc` + `skill-router.mdc`. Manifest: `CORE_SKILLS.md`.
- **Premium UI / anti-slop (automatic):** On any UI work (chat intent or editing UI files: components, `*.tsx`/`*.css`, SwiftUI screens), run `premium-ui` Design Thesis gate before UI code. Cursor: `anti-ai-slop-ui.mdc` + `premium-ui-files.mdc`. Ban purple/Inter/cream-terracotta defaults and logo-swappable SaaS looks. See `AWARD_UI.md`. Opt out: `skip design gate`.
- **Brand factory (automatic):** On brand naming, domain checks, brand kit, or visual identity work — run `brand-factory` (naming → RDAP/Vercel clearance → `BRAND.md` → `brandkit`). Also runs inline inside `product-factory` when the product name is unset. See `BRAND_FACTORY.md`. Opt out: `skip brand`.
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

#### Declared Skills for This Project

> ⚙️ **Maintainer:** add/remove rows in `~/skills/CORE_SKILLS.md` (canonical compact manifest).  
> Full catalogue: `SKILLS_INDEX.md` (208 skills) — lookup only, never load whole file.

**Automatic routing:** `~/.cursor/rules/skill-router.mdc` (`alwaysApply: true`) — agent must read matching `SKILL.md` before improvising.

**Session defaults (no slash commands):** `graphify.mdc` + `caveman-default.mdc` + `token-efficiency.mdc` (ponytail ladder for code).

| Skill Name        | What It Does                                              | Trigger Phrases                                      |
|-------------------|-----------------------------------------------------------|------------------------------------------------------|
| `token-router`    | Routes all token/context tools                            | save tokens, context limit, token efficiency         |
| `ponytail`        | YAGNI code ladder — minimal LOC, keeps safety             | **Auto** on code via `token-efficiency.mdc`          |
| `pxpipe`          | Proxy: image-render bulky Claude input (Fable sessions)   | long Claude Code session, pxpipe, reduce API bill    |
| `graphify`        | Knowledge graph + wiki for codebase navigation            | **Auto** via `graphify.mdc`                          |
| `context-engineering` | Grep-first, chunking, context budget                  | large codebase, exploration                          |
| `compress`        | Shrink memory files (CLAUDE.md, todos)                    | compress memory file                                 |
| `caveman`         | Terse replies, ~75% output token savings                  | **Auto** lite per chat; `/caveman` for full/ultra    |
| `sequential-thinking-workflow` | Plan before expensive implement            | complex bug, architecture decision                   |
| `deep-research-agent` | Multi-source research before building                 | compare vendors, unknown API                         |
| `fiction-router`      | Narrative fiction — bible before draft              | write a story, novel, fiction, story bible           |
| `fiction-writer`      | 5-phase fiction workflow                            | **Auto** via fiction-router on story requests        |
| `fiction-critic`      | Adversarial fiction QC (EQ-Bench style)             | critique draft, AI slop, publication ready           |
| `humanizer-router`    | Humanize AI text — anti-slop, style presets         | humanize, AI detector, Turnitin, style journalistic  |
| `humanizer`           | Rewrite pipeline (burstiness, deplagiarize)         | **Auto** via humanizer-router                        |
| `frontier-habits-router` | Sol/Fable habit packs for cheaper models         | frontier habits, upgrade Composer, /frontier-habits  |
| `sol-extra-high-habits` | Search/cite/verbosity discipline (Sol-class)      | sol habits, verify before claim, /sol-habits         |
| `fable-5-habits`      | MCP-silent / prose / admit-mistakes (Fable-class)   | fable habits, /fable-habits                          |
| `technical-analyst` | Chart-image TA (crypto, stocks, forex)                  | analyze chart, support/resistance, weekly chart        |
| `crypto-market-rank` | Trending, hype, meme ranks, smart-money inflow       | trending tokens, social hype, what's hot             |
| `trading-signal`  | On-chain smart money buy/sell signals                     | smart money, whale signals, on-chain signals         |
| `kronos-financial-analyzer` | ML K-line forecast + signals                    | kronos, predict BTC, price forecast                  |
| `backtesting-trading-strategies` | Backtest crypto/traditional strategies           | backtest, simulate trades, validate strategy         |
| `docx`            | Generates formatted Word documents                        | "create a doc", "Word file", ".docx"                 |
| `pptx`            | Builds slide decks from content                           | "presentation", "slides", "deck"                     |
| `pdf`             | Reads, merges, fills, or creates PDFs                     | "PDF", "extract from PDF", "fill form"               |
| `frontend-design` | Generates production-quality UI components                | "build a UI", "component", "page", "dashboard"       |
| `design-router` | Master UI/UX skill picker for all platforms | ui design, saas, ios app, dashboard |
| `liquid-glass` | Apple Liquid Glass native + web patterns | liquid glass, glass effect, iOS 26 |
| `swiftui-design`  | iOS / SwiftUI design standards                            | SwiftUI, iOS app design                              |
| `ios-sim-auto`    | Auto Simulator testing via serve-sim on iOS work          | iOS build, SwiftUI, Expo iOS, verify UI (no ask)     |
| `serve-sim`       | Drive/stream Apple Simulator (CLI + AX + camera)          | simulator taps, /serve-sim, agent UI test            |
| `product-factory` | Hands-off idea→ship MVP (research, FE+BE, QA, deploy)     | build whole app, /ship-product, end-to-end product   |
| `product-factory-router` | Routes to product-factory                          | product factory, hands-off                           |
| `gstack`          | Garry Tan virtual eng-team router                         | gstack, office-hours, QA, ship                       |
| `ralph-loop`      | Iterate implementation until checks pass                  | keep going until done, ralph loop                    |
| `impeccable`      | UI audit, polish, anti-slop redesign                      | redesign, polish UI, fix bland interface             |
| `auto-composer`   | Composer-only automode orchestrator                       | `/auto-composer`                                     |
| `auto-opus-composer` | Opus plan → Composer build automode                    | `/auto-opus-composer`                                |
| `auto-fable-composer` | Fable plan → Composer build automode                  | `/auto-fable-composer`                               |
| `economical-intelligence` | GLM 5.2 Max plan → Composer Fast build            | `/economical-intelligence`                           |
| `glm52-max-composer-fast` | GLM 5.2 Max plan → Composer Fast build          | `/glm52-max-composer-fast`                           |
| `fable5-composer-fast` | Fable plan → Composer Fast build only              | `/fable5-composer-fast`                              |
| `opus48-composer-fast` | Opus 4.8 plan → Composer Fast build                | `/opus48-composer-fast`                              |
| `opus48-max-composer-fast` | Opus 4.8 Max plan → Composer Fast build       | `/opus48-max-composer-fast`                          |
| `opus5-xhigh-grok45-fast` | Opus 5 Extra High plan → Grok 4.5 High Fast build | `/opus5-xhigh-grok45-fast`                    |
| `kimi-k3-max-grok45-fast` | Kimi K3 Max plan → Grok 4.5 High Fast build | `/kimi-k3-max-grok45-fast`                    |
| `gpt55-composer-fast` | GPT-5.5 plan → Composer Fast build                  | `/gpt55-composer-fast`                               |
| `gpt55-xhigh-composer-fast` | GPT-5.5 Extra High plan → Composer Fast build | `/gpt55-xhigh-composer-fast`                         |
| `grok45-xhigh-composer-fast` | Grok 4.5 Extra High plan → Composer Fast build | `/grok45-xhigh-composer-fast`                      |
| `sonnet5-max-composer-fast` | Sonnet 5 Max plan → Composer Fast build     | `/sonnet5-max-composer-fast`                         |
| `sonnet5-xhigh-composer-fast` | Sonnet 5 XHigh plan → Composer Fast build | `/sonnet5-xhigh-composer-fast`                       |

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

## 13. CLAUDE.md Template (place in project root)

Copy this into a file called `CLAUDE.md` at the root of every project and fill in the blanks.

```markdown
# Project Agent Guide

## What this project is
[1–2 sentences: what it does and who uses it]

## Stack
- Frontend: Next.js 14 (App Router), React, TypeScript, Tailwind CSS
- Backend: [e.g., Supabase / Prisma + PostgreSQL]
- Auth: [e.g., NextAuth / Clerk]
- State: [e.g., Zustand + React Query]
- Testing: Vitest + Testing Library

## Available MCP Servers
| Name         | Purpose                             |
|--------------|-------------------------------------|
| `filesystem` | Direct file read/write              |
| `git`        | Git operations                      |
| `github`     | PRs, issues, repo actions           |
| `postgres`   | Query and inspect the database      |
| `browser`    | Headless browser / scraping         |

## Available Skills
| Skill             | Use When                               |
|-------------------|----------------------------------------|
| `frontend-design` | Building any UI component or page      |
| `api-scaffold`    | Creating new API routes                |
| `test-generator`  | Writing tests for existing code        |
| `data-analysis`   | Analyzing data files or query results  |

## Key Constraints
- Mobile-first responsive design
- No new packages without discussion
- All API routes require auth checks
- Zod validation on all inputs
- MCP and Skills must be checked before writing code manually

## Current Focus
[What feature/area is actively being worked on]

## Do NOT Touch
[List files or systems that are stable and should not be refactored]

## Links
- RULES.md — full coding standards and AI behavior contract
- ARCHITECTURE.md — system design
- /docs — domain-specific docs
```

---

> **Rule priority**: Security > Correctness > Accessibility > Readability > Performance > DRY
>
> **Tool priority**: MCP Server → Installed Skill → Write it manually