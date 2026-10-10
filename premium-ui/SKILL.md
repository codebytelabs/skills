---
name: premium-ui
description: >-
  Award-tier UI/UX orchestrator that kills AI slop. Forces a unique design thesis
  before code, then routes by platform (iOS, SaaS, landing, dashboard, macOS).
  Use for any UI build, redesign, polish, landing page, SaaS app, SwiftUI screen,
  anti-slop, premium design, Awwwards-quality interface. Never skip the thesis gate.
od.mode: design-system
od.category: design-systems
triggers: premium ui, award winning design, anti slop, saas ui, landing page, ios ui, dashboard design, make it beautiful, redesign ui
---

# Premium UI (award-tier orchestrator)

Announce: `[Skill: premium-ui → <platform stack>]`

> Goal: interfaces that look **designed for this product**, not generated.  
> Manifest: `~/skills/AWARD_UI.md`

## Mandatory gate (before any UI code)

Write a **Design Thesis** (in chat or `DESIGN.md`) with ALL of:

1. **Subject + audience + one job** of this surface  
2. **Register:** `brand` (marketing) or `product` (app/tool)  
3. **Color strategy:** restrained | committed | full palette — name 4–6 OKLCH/hex roles  
4. **Type pairing:** display + body (+ utility) — **never** Inter, Roboto, Arial, system-ui alone as the “design”  
5. **Layout concept:** one sentence + what is *not* a card grid / purple gradient hero  
6. **Signature:** the ONE memorable element (motion, crop, type lockup, material, data viz)  
7. **Anti-references:** 3 looks you will **not** copy (include AI defaults below)

### Hard ban (AI slop cluster)

Do **not** ship these unless the brief explicitly demands them:

- Purple-on-white / purple→indigo gradient themes  
- Warm cream `#F4F1EA` + terracotta + generic serif “editorial” default  
- Near-black + acid-green/vermilion “hacker” default used generically  
- Broadsheet hairline + zero radius dense newspaper columns as a lazy default  
- Inter/Roboto/Arial as the only personality  
- Hero packed with stats, chips, pill clusters, floating badges on imagery  
- Cards everywhere; inset rounded hero media; emoji decoration  

User frontend rules in Cursor also apply (composition, brand-first, motion budget).

**Self-check:** If this thesis would fit any other SaaS with the logo swapped — revise until it would not.

## Platform recipes (read these SKILL.md next)

| Use case | Stack (in order) |
|----------|------------------|
| **Web landing / marketing** | `frontend-design` → `taste-skill` or `high-end-visual-design` → `impeccable` (craft) → browser QA |
| **SaaS product / dashboard** | `frontend-design` → `impeccable` (product register) → `ui-ux-pro-max` → `shadcn-ui` if React → `web-design-guidelines` → a11y |
| **iOS / iPadOS app** | `swiftui-design` → `apple-hig` → (`liquid-glass` if glass) → polish → `ios-sim-auto`/`serve-sim` |
| **macOS app** | `swiftui-design` → `apple-hig` → `liquid-glass` → system chrome first |
| **Bold editorial / Awwwards web** | `taste-skill` + `gpt-taste` / `high-end-visual-design` → GSAP/framer as needed |
| **Minimal quiet product** | `minimalist-ui` → `impeccable` |
| **Brutal / industrial data** | `industrial-brutalist-ui` → `impeccable` |
| **Redesign existing** | `redesign-existing-projects` → `impeccable` critique → rebuild |
| **Cross-check heuristics** | `ui-ux-pro-max` (+ `uxp-design` / `uxp-ui-styling` if needed) |

Max **3** specialist skills per pass. Prefer depth over stacking five mediocre packs.

## Build loop

1. Thesis (gate)  
2. Tokens / `DESIGN.md` (color, type, space, elevation, signature)  
3. Implement real content (no lorem; no fake “01 / 02 / 03” unless sequence is real)  
4. Motion: 2–3 intentional moments max unless brand register demands more  
5. **Critique pass** — Chanel rule: remove one accessory; check slop bans  
6. **QA** — browser MCP or Simulator; screenshot if possible  
7. Only then call it done  

## Impeccable note

If using `impeccable`: run context/PRODUCT.md gates when project supports them. In hands-off `product-factory`, synthesize a tight PRODUCT.md + DESIGN.md into the repo **once**, then craft — do not skip thesis.

## Anti-patterns

- Jumping to Tailwind purple cards from a one-line prompt  
- Loading stub catalogue entries instead of real `taste-skill` / `frontend-design`  
- Asking the user to “pick a color” when you should commit a thesis  
- Declaring “premium” without a signature element  
