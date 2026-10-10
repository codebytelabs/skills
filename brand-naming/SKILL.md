---
name: brand-naming
description: >-
  Generate and score award-tier product/company names using semantic fields,
  metaphors, invented/brandable patterns, and a Minimum Viable Name scorecard.
  Use for brand naming, startup name, product name ideas, rename, brandable names.
od.mode: design-system
od.category: marketing-creative
triggers: brand naming, product name, startup name, company name, rename product, brandable name, name ideas
---

# Brand Naming

Announce: `[Skill: brand-naming]`

> Goal: shortlist names that feel **ownable**, speakable, and clearable — not AI word salad.  
> Called by `brand-factory` Phase 2, or alone.

## Name modes

| Mode | When | Patterns |
|------|------|----------|
| **brandable** (default for consumer/SaaS identity) | Building a brand asset | Invented, metaphor, compound, clipped, unexpected real words |
| **descriptive** | SEO-first, low brand spend | Head-term + modifier; prefer `domain-research` style pathways |
| **hybrid** | Need both | Brandable primary + descriptive tagline / product line |

Do **not** default to suffix spam (`-ify`, `-ly`, `-ai`, `GetX`, `XHQ`) unless the brief asks.

## Generation methods (use ≥3)

1. **Semantic fields** — map value verbs/nouns (protect, forge, harbor, signal…) then explore adjacent lexicon.  
2. **Metaphor** — feeling of the outcome, not feature list (Vessel, Harbor, Nest, Loom).  
3. **Fusion** — two ideas compressed (owl+vision → short coined form).  
4. **Phonetic brandable** — CVCV / short: easy to say once, hard to misspell.  
5. **Real-word twist** — ordinary word with stretch meaning (Stripe, Notion, Linear).  
6. **Construction** — systematic stems + endings; cull ruthlessly.

Generate **25–40 raw** → cull to **8–12 scored**. Never dump 50 equals.

## Minimum Viable Name scorecard (0–5 each)

| Criterion | Ask |
|-----------|-----|
| **Distinct** | Separable from category leaders? |
| **Speak / spell** | Said once; spelled correctly? |
| **Short** | Prefer ≤2–3 syllables; ≤10 letters when possible |
| **Fit** | Matches promise without being literal feature SEO |
| **Empty** | Room to grow beyond v1 feature? |
| **GEO / AI** | Unique enough to be cited as an entity, not a generic phrase? |
| **Tone** | Matches the 3 adjectives in the brief? |
| **Risk** | Obvious TM/celebrity/competitor collision? (−score) |

**Rank** by total; present **top pick + runner-up + dark horse** with one-line “why this works”.

## Hard reject list

- Near-clone of a famous brand  
- Hard to pronounce / ambiguous spelling (`Xyqly`)  
- Negative slang in major markets you care about  
- Forced misspellings that look like typos  
- Overlong stacks (`smartaiassistantapp`)  
- Default AI mush (`Nexora`, `SynergyAI`, `Aetherly`) unless brief is parody  

## Research assists

- Brave/Reddit for category naming patterns and what feels tired  
- Competitor list from brand-factory Phase 1 — avoid phonetic cousins  
- Flag “llm”/year-dated tokens as aging risk  

## Output format

```markdown
## Naming shortlist
| Rank | Name | Mode | Score | Why | Risks |
|------|------|------|-------|-----|-------|
| 1 | … | brandable | 32/40 | … | … |

### Top pick
**Name** — one sentence justification.

### Next
Pass top 5–8 into `domain-name-brainstormer` clearance.
```

## Deep Methodology & Reference Guides

When naming requires extra rigor, consult the bundled reference guides in `./references/`:

- **Metaphor Mapping** (`references/metaphor-mapping.md`): 6 metaphor-finding questions, technique guidance, and starter territory maps.
- **Anti-Patterns & Pitfalls** (`references/anti-patterns.md`): Common traps (dictionary collisions, generic word salad, trademark hazards).
- **Phonosemantics & Sounds** (`references/phonosemantics.md`): Consonant/vowel sound symbolism, rhythm, and speakability rules.
- **Industry Playbooks** (`references/industries/`): Specialized rules for dev tools, B2B SaaS, consumer, healthcare, fintech, Web3, and agency brands.
- **Open Source Projects** (`references/open-source.md`): CLI friendliness, package registry collisions (npm, PyPI, Crates.io), GitHub org availability.
- **Full Guide** (`references/COFOUNDY_NAMING_GUIDE.md`): 7-step agency-grade naming sprint from territory exploration to phonetic analysis.

## References (method, not copy)

- Minimum Viable Name framing (Erik Heiberg / community naming practice)  
- Semantic-field naming & Metaphor Mapping (Cofoundy naming system)
- 2026 GEO/entity uniqueness — prefer names that can own an AI answer slot
