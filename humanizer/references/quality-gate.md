# Quality gate (pre-delivery)

Cannot guarantee **zero** on GPTZero/Originality/Turnitin — detectors change and same-model self-grade is lenient. Target: **pass human band** on HumanizerNinja heuristics + user acceptance.

## Phase A — AI-likeness (local heuristic)

Mirror `HumanizerNinja/apps/web/src/app/api/utils/ai-score.js`:

| Signal | Fail if |
|--------|---------|
| AI lexicon | Any banned tell word present |
| Markdown | `*`, `#`, `` ` ``, bullets, `[link](url)` |
| Burstiness | All sentences 12–22 words (uniform) |
| Transitions | moreover/furthermore/additionally chains |
| Em-dash density | >1 per 500 words |

Score 0 = human-like, 100 = obvious AI. **Deliver only if ≤25** after passes (tune down if user wants stricter).

## Phase B — Plagiarism risk

Without web SERP (agent offline):

1. No 8+ word sequence copied verbatim from input unless input was user's own draft
2. Sentence openings all different from source
3. Clause order reversed vs source where possible
4. If user needs Turnitin-safe: run **deplagiarize pass** (`references/deplagiarize.md`)

With **HumanizerNinja SaaS** running:

```bash
# Local dev API (if apps/web running)
curl -s -X POST http://localhost:5173/api/humanize \
  -H 'Content-Type: application/json' \
  -d '{"sessionId":"agent-local-dev","text":"...","tone":"hemingway","workflow":"full"}'
```

`workflow: "full"` = humanize + deplagiarize loop (see `humanize.js`).

Production: `https://humanizer.ninja/api/humanize` (auth/session required).

## Phase C — Adversarial (optional)

Fresh subagent or `/fiction-critic`-style pass: "Assume GPTZero. List 5 tells. Rewrite only those lines."

## Iteration cap

Max 3 humanize passes per request unless user asks more. Diminishing returns + token cost.
