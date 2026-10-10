---
name: humanizer
description: >-
  Humanize AI text to read naturally — anti-detection burstiness, ban AI slop
  lexicon, no em-dashes/markdown/sparkles. Style presets: academic, journalistic,
  dissertation, novel, author tones (hemingway, etc.). Deplagiarize pass optional.
  Use for humanize, make less AI, pass AI detector, Turnitin, rewrite in style of,
  tone hemingway, style journalistic. Upstream HumanizerNinja SaaS.
od.mode: utility
od.category: documents
triggers: humanize, humanizer, AI detector, Turnitin, plagiarism, less AI-written, deplagiarize, style journalistic, tone hemingway
---

# Humanizer

> Pipeline from [HumanizerNinja](~/HumanizerNinja) — burstiness + lexicon ban + optional deplagiarize.  
> **Cannot promise zero** on all detectors; iterate until quality gate passes.

## When to use

| User wants | Action |
|------------|--------|
| Rewrite AI draft → human | Full pipeline |
| Specific voice/style | Parse `tone:` / `style:` → [style-presets.md](references/style-presets.md) |
| Turnitin / Copyscape safe | + deplagiarize pass |
| **New fiction** from scratch | `fiction-writer` instead |
| Marketing hooks only | `copywriting` |

## Workflow (mandatory order)

### 0 — Parse intent

Extract from message:
- `text` (inline or file)
- `tone` / `tone2` (blend)
- `styleMode` (academic, journalistic, …)
- `workflow`: `humanize` | `full` (humanize + deplagiarize)

### 1 — Lock constraints

Read [core-rules.md](references/core-rules.md). State chosen tone/style in one line.

### 2 — Humanize pass

Rewrite from scratch voice-wise while preserving facts. Apply craft rules inline (not post-hoc).

If dual tone: alternate sentence-level markers — both voices detectable.

Temperature mindset: high variance (HumanizerNinja uses 0.95) — unpredictability beats polish.

### 3 — Clean output

Strip: markdown, em-dashes, preambles, emoji, smart quotes wrapper, list markers.

### 4 — Quality gate

[quality-gate.md](references/quality-gate.md) — AI score ≤25 heuristic. Fail → pass 2 (max 3 total).

### 5 — Deplagiarize (if requested)

[deplagiarize.md](references/deplagiarize.md)

### 6 — Deliver

Return **only** rewritten prose. Optional footer (if user asks): tone used, passes run, remaining risk.

## Style invocation examples

```
Humanize this. style: journalistic
Humanize. tone: hemingway
Rewrite academic paper tone. style: dissertation
Make less AI. blend casualexpert + academic
Full pipeline Turnitin-safe. tone: corporate
Write like Gladwell but original. style: storyteller
```

## HumanizerNinja integration

If `~/HumanizerNinja/apps/web` running locally with `OPENROUTER_API_KEY`:

- Prefer SaaS pipeline for production parity (`runHumanizationPipeline`, `runJobPipeline`)
- See `apps/web/src/app/api/utils/humanize.js`, `tone-prompts.js`

Agent-only fallback: apply this skill's rules directly (no API required).

## Anti-patterns

- Do not add sparkle emoji, section icons, "✨", long `---` dividers
- Do not use em-dash as stylistic crutch
- Do not "average" dual tones into bland neutral
- Do not copy famous author passages — emulate cadence only

## References

- [style-presets.md](references/style-presets.md) — tones + styles + author mapping
- [core-rules.md](references/core-rules.md)
- [quality-gate.md](references/quality-gate.md)
- [deplagiarize.md](references/deplagiarize.md)

## Related

- `fiction-writer` — original fiction bible → draft (not rewrite)
- `fiction-critic` — adversarial prose QC
- `compress` / `caveman` — token shrink, not humanize
