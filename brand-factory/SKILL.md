---
name: brand-factory
description: >-
  Award-tier branding orchestrator: research naming, score shortlists, check
  domain/social availability, write BRAND.md tokens, generate brand-kit boards,
  hand off to premium-ui. Use for brand name, product naming, startup name,
  domain check, brand kit, visual identity, brand guidelines, logo system.
od.mode: design-system
od.category: marketing-creative
triggers: brand factory, brand name, product naming, startup name, brand kit, brand identity, domain availability, visual identity, logo system, brand guidelines
---

# Brand Factory

Announce: `[Skill: brand-factory → phase N]`

> One brief in → scored names + clearance + brand kit + `BRAND.md` → ready for `premium-ui`.  
> Manifest: `~/skills/BRAND_FACTORY.md`

**Default: hands-off.** Infer from the product idea; ask at most **one** clarifying question if category/audience is missing. Opt out: `skip brand` / `name only` / `kit only`.

## Modes (auto-pick)

| User signal | Mode | Phases |
|-------------|------|--------|
| Full brand / name the product + kit | **full** | 0→6 |
| Name / domain only | **name** | 0→3 |
| Kit / guidelines / logo board only (name known) | **kit** | 0, 4→6 |
| Inside `product-factory` with no locked name | **inline** | 0→5 then return to factory Design |

## Phase pipeline

| # | Phase | Read / do | Done when |
|---|--------|-----------|-----------|
| 0 | **Brief** | Capture category, audience, promise, tone, constraints, markets, name mode (`brandable` default \| `descriptive` SEO) | One-paragraph Brand Brief |
| 1 | **Research** | `competitor-branding` + Brave/Perplexity: map competitor visual whitespace, color territories, naming patterns | 5–10 competitor names + gaps |
| 2 | **Generate + score** | `brand-naming` (metaphor territories, phonosemantics, industry playbooks) | Ranked shortlist of 8–12 with scorecards |
| 3 | **Clearance** | `domain-name-brainstormer` (RDAP + Vercel MCP) + handle/TM quick pass | Top 3 with availability matrix |
| 4 | **System tokens** | `brand-guidelines` → write `BRAND.md` (+ optional `DESIGN.md` seed) | Colors, type, voice, logo rules, anti-slop |
| 5 | **Visual kit & system** | `brand-identity` (measured logo, type, palette with WCAG/APCA gates, identity cards, tokens & guidelines PDF) + `brandkit` / `logo-creator` | Measured system + tokens (CSS/Tailwind) + PDF/SVG assets |
| 6 | **Handoff** | Feed thesis into `premium-ui` / product-factory Design | Summary + recommended next skill |

Progressive disclosure: load only the skill for the **current** phase.

## Brand Brief template (Phase 0)

```markdown
## Brand Brief
- Working title / blank:
- Category + one-job:
- Audience:
- Emotional promise:
- Tone (3 adjectives):
- Must-avoid (competitors, clichés, legal):
- Markets / languages:
- Name mode: brandable | descriptive | hybrid
- Domain preference: .com first | alt-TLD OK (.io/.ai/.dev/.app)
```

## Auto-routing rules

1. No name locked + building product → run **inline** before UI thesis.  
2. User says “brand kit” with known name → **kit** only.  
3. User says “is X.com free” → jump Phase 3 (`domain-name-brainstormer`).  
4. After `BRAND.md` exists → UI work must reuse its tokens (do not invent a second palette).  
5. Visual boards must pass `premium-ui` / `anti-ai-slop-ui` hard bans (no purple-Inter default).  
6. **Product already exists** and the story still doesn’t land → stack **`ron-draper`** (kernel extraction), then resume Phase 4–6. Greenfield blank idea stays this orchestrator.  
7. Voice-only / positioning-only → `brand-voice` / `brand-positioning` (do not rerun full naming). `brand-context` if no `.agents/brand-context.md` / `BRAND.md` yet.

## Deliverables (full mode)

1. Brand Brief  
2. Naming shortlist + scorecard  
3. Clearance table (domain TLDs, handles, TM risk flags)  
4. `BRAND.md` in project root or `docs/BRAND.md`  
5. Brand-kit board image(s)  
6. Handoff blurb for `premium-ui` Design Thesis  

## Honest limits

- Domain/TM checks are **screening**, not legal advice. USPTO/global counsel for registration.  
- Social handle checks can lag; verify on-platform before buying.  
- Award-level identity still needs taste + iteration; skills raise the floor.

## Anti-patterns

- Picking a name because a domain is free alone  
- Inventing logo boards before a scored shortlist (full mode)  
- Anthropic/generic stub guidelines as the product brand  
- Purple SaaS kit with Inter as “brand”
