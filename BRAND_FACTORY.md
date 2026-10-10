# Brand Factory Manifest

> Award-tier **naming → clearance → brand kit → UI handoff**.  
> Orchestrator: `brand-factory` · Commands: `/brand-factory` `/name-brand` `/brand-kit`  
> Auto: `auto-skill-dispatch` brand signals · Opt out: `skip brand`

---

## Why this exists

| Gap before | Fix |
|------------|-----|
| `domain-name-brainstormer` / `brand-guidelines` were **stubs** | Full workflows + RDAP/Vercel checks |
| `brandkit` was image-only | Orchestrator runs naming + tokens **before** boards |
| Product builds skipped identity | `product-factory` can run brand **inline** when name unset |

---

## Ranked stack

| Tier | Skill | Role |
|------|-------|------|
| S | `brand-factory` | Master orchestrator / auto phases |
| S | `brand-naming` | Generate + score names (metaphor mapping, phonosemantics, industry playbooks) |
| S | `brand-identity` | Measured logo, type, palette system (WCAG2/APCA contrast, color-blindness, tokens, guidelines PDF) |
| S | `domain-name-brainstormer` | Domains via RDAP + Vercel MCP |
| A | `brand-guidelines` | Write `BRAND.md` system |
| A | `competitor-branding` | Competitor visual whitespace & color territory mapping |
| A | `brandkit` / `logo-creator` | Identity boards & typography-composed marks |
| A | `ron-draper` + `brand-audit` | Kernel extraction & audit when product already exists |
| A | `rebranding` | Brand refresh & migration strategy |
| B | `brand-voice` / `brand-positioning` | Verbal & market positioning |
| B | `color-expert` / `uxp-brand` | Palette science / voice depth |
| B | `premium-ui` | UI thesis from brand tokens |

---

## Best practices (research-backed)

1. **Brief before words** — audience, promise, tone, must-avoids.  
2. **Generate wide, score narrow** — 25–40 → 8–12 → clear top 3.  
3. **Clearance in the same pass** — domain + handles + TM *risk flags* (not legal opinion).  
4. **Prefer RDAP** (`rdap.org`) over macOS `whois` for availability screening.  
5. **Don’t let .com alone pick the brand** — availability is a filter, not the strategy.  
6. **2026 identity** — adaptive systems, motion-capable marks, handcrafted restraint; avoid static purple-AI kits.  
7. **Handoff to product UI** — `BRAND.md` feeds `premium-ui` Design Thesis (one palette, one type story).

### Naming modes

| Mode | Best for |
|------|----------|
| Brandable / metaphor | Consumer, SaaS with brand spend |
| Descriptive / SEO | Low-budget, search-led tools |
| Hybrid | Brandable master + descriptive product lines |

### Domain reality (2025–26)

Exact-match `.com` often taken; tech stacks commonly use `.io` / `.ai` / `.dev` / `.app`. Prefer short brandable + available primary TLD over tortured `.com` hacks.

### Visual kit trends (award / Awwwards-adjacent)

Motion-first & flexible systems · soft craft / imperfection vs glossy AI · sound/motion as identity · systems over one logo lockup · clarity over trend-chasing.

---

## OSS / tooling (agent-usable)

| Tool | Use |
|------|-----|
| [rdap.org](https://rdap.org) | Authoritative availability screening |
| Vercel MCP `check_domain_availability_and_price` | Price + availability (when connected) |
| `~/skills/scripts/rdap-check.sh` | Local batch RDAP |
| [saidutt46/domain-check](https://github.com/saidutt46/domain-check) | Optional CLI/MCP (install only if user asks) |
| mertbuilds `domain-research` | SEO-descriptive pathway (optional inspiration; Ahrefs-heavy) |
| Higgsfield / fal / OpenArt / Cursor `GenerateImage` | Brand-kit boards via `brandkit` (`openart-router` default for stills) |

---

## Auto triggers

`brand name`, `product naming`, `startup name`, `brand kit`, `brand identity`, `logo system`, `domain available`, `visual identity`, `brand guidelines`, `name my app/product`

---

## Honest limits

Not a trademark attorney. Not a guarantee of Awwwards. Social APIs may be incomplete — verify handles manually when stakes are high.
