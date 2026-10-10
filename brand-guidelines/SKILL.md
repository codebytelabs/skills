---
name: brand-guidelines
description: >-
  Write product brand guidelines and BRAND.md: voice, color, type, logo rules,
  motion, do/don't. Use for brand guidelines, visual identity system, brand
  tokens, style guide — not Anthropic's corporate colors unless asked.
od.mode: design-system
od.category: design-systems
triggers: brand guidelines, BRAND.md, visual identity, brand tokens, style guide, brand voice
---

# Brand Guidelines (product)

Announce: `[Skill: brand-guidelines]`

> Produce a **project** identity system.  
> Do **not** default to Anthropic’s palette unless the user is branding Anthropic artifacts.

## When

- After a name is locked (or kit-only mode with known name)
- Called by `brand-factory` Phase 4
- Before `premium-ui` / product Design phase

## Write `BRAND.md` (or `docs/BRAND.md`)

```markdown
# Brand — <Name>

## Essence
- One-liner:
- Audience:
- Promise:
- Personality (3 words):
- Metaphor / signature idea:

## Voice
- We sound like:
- We never sound like:
- Example lines (3):

## Logo
- Primary mark concept:
- Wordmark rules:
- Clear space / minimum size:
- Don'ts:

## Color
| Role | OKLCH/Hex | Use |
|------|-----------|-----|
| bg | | |
| ink | | |
| accent | | |
| accent-2 | | |
| muted | | |
| danger | | |

Strategy: restrained | committed | full  
Anti-slop: no purple-indigo default, no cream+terracotta lazy editorial, no Inter-only.

## Typography
- Display:
- Body:
- Mono/utility (if any):
- Sample hierarchy:

## Motion & sound (2026-ready)
- Motion signature (1–2):
- Optional sonic cue:

## Imagery
- Art direction:
- Photography / illustration rules:

## Applications
- Product UI (link to DESIGN.md / premium-ui thesis)
- Marketing / social
- App icon

## Do / Don't
…
```

## Quality bar

- Ownable: swap the logo → would the system still feel like *this* product?  
- Align with `anti-ai-slop-ui` / `premium-ui` bans.  
- Prefer 4–6 color roles, not 12.  
- Type with personality — not Inter/Roboto/Arial alone.

## Optional depth

- `color-expert` for palette refinement  
- `uxp-brand` for voice/messaging frameworks if project has those scripts  
- `brandkit` for visual board after tokens exist  

## Anti-patterns

- Copying Anthropic brand-guidelines skill content as the product brand  
- Guidelines that are only a logo + hex dump with no voice/metaphor  
- Shipping tokens that contradict an existing `BRAND.md` without calling it a rebrand
