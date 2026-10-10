---
name: fiction-critic
description: >-
  Adversarial fiction quality gate — EQ-Bench-style rubric as separate critique
  pass. Use after fiction-writer Phase 5 when user wants harsh QC, publication
  readiness, or "judge my draft." Flags voice, subtext, AI slop, purple prose,
  single-sentence paragraph degradation. Triggers /fiction-critic, critique my
  story, adversarial review fiction.
od.mode: utility
od.category: documents
triggers: fiction critic, critique my story, adversarial fiction, eq-bench, AI slop fiction
---

# Fiction Critic

Separate **adversarial** pass — not the same instance cheerleading its own draft. Run in fresh context when possible; be harsh.

## When to run

- After `fiction-writer` Phase 5 before "final" delivery
- User says draft feels flat, AI-written, or generic
- Publication / contest / paid client work

## Rubric (score 1–5 each; fail any ≤2 → revise before delivery)

| Dimension | Fail signals |
|-----------|--------------|
| **Voice distinctiveness** | Could swap into any genre story unchanged |
| **Subtext** | All emotion/dialogue on the surface |
| **Specificity** | Generic body cues, stock settings |
| **Surprise** | Every beat predictable from outline |
| **Earned emotion** | Transformation without setup |
| **Rhythm** | Run of single-sentence paragraphs (AI degradation) |
| **Metaphor** | Forced, incoherent, purple |
| **Theme** | Ending doesn't land Phase 2 theme |
| **AI tells** | Banned vocab/constructions from fiction-writer |

## Output format

```markdown
# Fiction Critique — [title]

**Verdict:** PASS | REVISE | REJECT

| Dimension | Score | Issue |
|-----------|------:|-------|
| Voice | 3 | ... |

## Quoted failures
> "[exact line from draft]" — [why it fails]

## Required fixes (ordered)
1. ...

## Lines to cut entirely
- ...

## What works (keep)
- ...
```

## Rules

- Quote the draft — no vague "needs more tension."
- Same-model leniency: assume you are **too kind**; look for second-order tells.
- Do not rewrite prose in critique pass unless user asks — diagnose first.
- After REVISE → hand back to `fiction-writer` Phase 4–5 with fix list.
