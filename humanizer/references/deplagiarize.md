# Deplagiarize pass

From HumanizerNinja `buildDeplagiarizePrompt`. Run after humanize when user says **deplagiarize**, **Turnitin**, **Copyscape**, or `workflow: full`.

## Goals

- Zero 4+ consecutive word overlap with known web sources (when matches provided)
- Preserve facts, names, dates, voice
- ±10% word count

## Rewrite tactics (apply all)

1. **Structure** — break/reorder clauses; SVO → different order
2. **Openings** — no two sentences share first word
3. **Vocabulary** — fresh natural equivalents ("has transformed" → "has reshaped completely")
4. **Clause order** — reverse idea halves within sentences
5. **Paragraph breaks** — merge/split vs source
6. **Voice** — keep tone/style from prior pass

## When matches unknown

Still apply 1–5 aggressively. Flag: "No SERP check — run HumanizerNinja full workflow for verification."

## Overlap input format (if user provides)

```
1. 87% overlap with: https://example.com/article
2. 62% overlap with: ...
```

Rewrite to neutralize each.
