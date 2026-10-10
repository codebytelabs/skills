---
name: fiction-writer
description: >-
  Interactive fiction-writing workflow. Takes a raw story idea, asks structured
  questions, locks story bible and outline, drafts prose against a literary
  quality rubric (voice, subtext, tension, specificity), self-critiques before
  delivery. Use for short story, novel chapter, screenplay scene, narrative fiction,
  "help me write a story," "turn this idea into a story," "continue my story,"
  or revision: "less AI-written," "add tension," "why does my draft feel flat."
od.mode: utility
od.category: documents
triggers: fiction writer, write a story, novel chapter, story bible, less AI-written, fiction slop
---

# Fiction Writer

## Philosophy

Two failure modes dominate AI-assisted fiction:

1. **Writing immediately from a one-line idea.** Result: generic, and it doesn't match what the person actually pictured. Every serious AI-fiction workflow (story bible tools, professional ghostwriters, this skill) front-loads decisions before generating a single sentence of prose.
2. **"Competent but hollow" prose.** Grammatically fine, technically structured, emotionally dead. This is what readers mean by "AI slop": informational voice instead of narrative voice, stated emotions instead of rendered ones, predictable beats, weak subtext, purple metaphor.

This skill exists to prevent both. Phases 1–3 lock decisions. Phase 4 is a craft checklist applied while drafting. Phase 5 is a self-critique pass applied *before* the person ever sees the draft — don't show first-pass output.

Do not skip phases to save time. A rushed bible costs more revision later than the five minutes it takes to lock it.

---

## Phase 1: Intake — ask before writing

Never draft from a bare idea. Ask what's missing in **one batch** (use `AskQuestion` in Cursor when available; otherwise ask inline, capped at 5–6 questions). Skip anything the person's prompt already answers — don't re-ask it.

Cover:
- **Format & length** — flash fiction, short story, single chapter, or novel (outline + first chapter)? Target word count.
- **Genre & comps** — two reference authors or works whose tone is closest. "Like *X* but less *Y*" is more useful than a genre label alone.
- **POV & tense** — first / close-third / omniscient; past / present.
- **Protagonist: want vs. need** — the external goal vs. the internal wound driving it. If the person hasn't supplied one, propose 2–3 options rather than asking an open question.
- **Ending shape** — resolved, ambiguous, bittersweet, twist. Don't default to a happy ending; ask.
- **Tone dial** — literary vs. genre-fast pacing, dark vs. light, how much humor.

If the person gives a fully-specified prompt with explicit constraints already, skip this phase — state the assumptions you're making instead and move to Phase 2.

---

## Phase 2: Story bible — lock before drafting

Produce a short bible and confirm it with the person before writing any long-form prose. Keep it tight — this is scaffolding, not an encyclopedia.

Save to project folder when multi-session work:

```
~/Writing/projects/<slug>/story-bible.md
```

- **Logline** — one sentence.
- **Theme** — one sentence describing what the story is actually about underneath the plot. This is what most AI drafts skip, and it's the single biggest lever for making a story feel like it's *about* something.
- **Character cards** for the protagonist and each major character: want / need / defining contradiction / one voice tic / one line of sample dialogue that demonstrates the voice tic. A sample line teaches more than a paragraph of description.
- **World rules** — only what this specific story needs on the page. If it's contemporary realism, this section can be one line.
- **"Forbids" list** — clichés or moves *this particular story* should avoid. Generate this actively, don't leave it blank. Examples: no chosen-one reveal, no dead-parent backstory as the only wound, no villain monologue, no last-minute rescue.

---

## Phase 3: Outline

Offer a structure sized to the format (three-act for a short story; save-the-cat, seven-point, or a chapter-by-chapter beat sheet for longer work). Beats only — no prose yet. Mark where the theme from Phase 2 should surface in the plot, since it won't happen by accident. Confirm the outline before drafting.

Save as `~/Writing/projects/<slug>/outline.md` for novels/series.

For a short piece under ~2,000 words, Phases 2 and 3 can collapse into a few lines rather than a formal document — match the scaffolding to the size of the story.

---

## Phase 4: Draft — prose craft rules

Apply these while writing, not as a later editing pass.

**Show, don't state emotion.** Default AI output names the feeling: "she felt sad." Replace with the physical or behavioral correlate: what her hands do, what she doesn't say, what she notices instead of what she'd normally notice. The feeling should be inferable, not announced.

**Subtext in dialogue.** People rarely say what they mean directly, especially under emotional pressure. Write what's said; let the reader infer what's meant. Avoid "as-you-know" exposition where characters tell each other things both already know purely for the reader's benefit.

**One unusual, specific detail per scene** beats five generic ones. A specific, slightly odd sensory detail ("the smell of pool chlorine from three streets over") does more work than accurate-but-generic scene-setting.

**Vary sentence and paragraph rhythm.** Short sentences for impact, longer ones for flow — but don't let short single-sentence paragraphs become a tic. A long run of five-word-or-fewer paragraphs reads as an AI degradation pattern, not a stylistic choice, past a certain point.

**Subvert at least one expected beat.** If the plot outline makes an obvious move available, consider taking the less obvious one instead — genuine surprise is one of the largest gaps between AI-average and AI-good fiction.

**Earn every transformation.** A character's change of heart, a reveal, a reconciliation — each needs visible setup earlier in the piece. An unearned transformation (growth that appears because the outline says it's time for growth) is one of the most common tells of AI-generated fiction.

**No nonfiction habits leaking into narrative prose.** No second-person direct address ("you'll find that..."), no bullet points, no meta-narration ("in this story, we'll explore..."), no summarizing what just happened. Fiction shows scenes; it doesn't explain itself.

**Avoid forced or ornate metaphor.** A metaphor should clarify, not perform. If it needs to be re-read to parse, cut it. Purple prose (elaborate language reaching for profundity it hasn't earned) reads as a bigger quality failure to readers than plain prose does.

**Banned vocabulary** (near-universal AI tells — treat as a hard blocklist in narrative prose): *delve, tapestry, testament to, beacon, realm, symphony of, intricate, meticulous, pivotal, underscore, bolster, foster, harness, unpack, shed light on, pave the way, seamless, robust, comprehensive, multifaceted, holistic, landscape (figurative), boasts, garner.*

**Banned constructions:** "It's not just X, it's Y." "Little did she know..." "As the sun dipped below the horizon, painting the sky in hues of—" (any variant). Chained participial openers ("Smiling, she walked in, knowing..."). Em dashes used as a tic rather than a deliberate choice — cap at roughly one per 1,000 words.

---

## Phase 5: Self-critique — before the person sees it

Before delivering, silently score the draft against this checklist (drawn from EQ-Bench-style creative writing benchmarks). If any item fails, revise before showing the person — don't deliver a first pass.

- **Voice** — does this sound like a specific person wrote it, or could it be swapped into any story of this genre unchanged?
- **Subtext** — is there anything a careful reader has to infer, or is everything stated on the surface?
- **Specificity** — any remaining generic sensory shorthand ("heart pounded," "eyes widened," "a chill ran down")? Replace it.
- **Surprise** — does at least one beat go somewhere other than the obvious place?
- **Earned emotion** — trace every major emotional shift back to its setup. If you can't point to the setup, it's unearned.
- **AI-tell scan** — banned vocabulary, banned constructions, forced metaphor, single-sentence-paragraph runs, em-dash overuse.
- **Theme check** — does the ending actually land the one-sentence theme from Phase 2, or did the plot wander away from it?

For **high-stakes delivery** (publication, contest, paid client): run `fiction-critic` as a separate adversarial pass — same-model self-grade is lenient.

---

## Cross-skill routing

| User wants | Hand off to |
|------------|-------------|
| Screenplay / shot list for **video production** | `film-director` (after bible locked) |
| Marketing copy, not narrative | `copywriting` |
| Campaign concept | `creative-director` |
| Adversarial quality gate | `fiction-critic` |

---

## Practical notes

- For anything over ~1,500 words, save draft as `~/Writing/projects/<slug>/draft-vNN.md` so later turns revise in place.
- When revising an existing draft, skip to Phase 5 — report failures with quoted examples, then revise.
- Keep Phase 1–3 docs in conversation or on disk — refer back on later chapters instead of re-deriving voice.
