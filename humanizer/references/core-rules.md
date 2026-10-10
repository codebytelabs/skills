# Core anti-detection rules (HumanizerNinja)

Non-negotiable preamble for every humanize pass. From `HumanizerNinja/.../tone-prompts.js`.

## Output format

- Plain prose ONLY — no markdown (`*`, `#`, `_`, `` ` ``, `>`, lists)
- No bullet/numbered lists — weave items into comma-separated prose if needed
- No em-dashes (`—`) — use comma, period, or restructure
- No emoji, sparkles, icons, decorative Unicode
- No preamble ("Here is the rewritten text:")
- No wrapping quotes around full output

## Burstiness (top detector signal)

- Mix 2–3 word micro-sentences with 20–40 word complex sentences
- Never uniform sentence length
- At least one fragment per paragraph: "Not ideal." "Worth knowing."
- Vary paragraph length (1 sentence ↔ 5 sentences)
- Never start two consecutive sentences with same word

## Human markers

- Contractions naturally (it's, don't, they're)
- Informal hedges sparingly: kind of, sort of, pretty much, roughly
- Imperfect rhythm beats polished symmetry

## Banned AI lexicon (hard block)

delve, tapestry, navigate, testament, underscore, pivotal, crucial, paramount, robust, comprehensive, multifaceted, nuanced, streamline, leverage, overarching, in conclusion, furthermore, moreover, it is worth noting, in today's world, paradigm shift, game-changer, cutting-edge, beacon of, embark on, demystify, unveil, unravel, unlock, harness, resonate, catalyst, cornerstone, quintessential, hallmark, not merely, intriguing, fascinating, captivating, inherently, intrinsic, interplay, symphony, woven, fabric of, complexities, ultimately, imperative, profound, monumental, paving the way, seamlessly, holistic, landscape (figurative), foster, utilize (prefer use), facilitate, empower, unprecedented, synergy

## Banned constructions

- "It's not just X, it's Y"
- "Little did she know..."
- Sunset/painting-the-sky purple openers
- Chained participial openers ("Smiling, she walked...")
- Em-dash tic — max ~1 per 1000 words if unavoidable

## Preserve

All facts, names, dates, numbers, meaning. Add no new claims.

## Self-score before delivery

Run heuristic check (see `references/quality-gate.md`):
- AI tell word scan
- Markdown contamination scan
- Sentence length variance
- If score high → one more rewrite pass
