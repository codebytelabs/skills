# Humanizer style presets

> Source of truth: `~/HumanizerNinja/apps/web/src/app/api/utils/tone-prompts.js`

## How to invoke (user phrases)

Parse from user message — no separate UI required.

| User says | Maps to |
|-----------|---------|
| `style: academic` / `scholarly` / `peer-reviewed` | `styleMode: academic` |
| `style: journalistic` / `news` / `AP style` | `journalistic` |
| `style: dissertation` / `thesis` / `PhD chapter` | `academic` + long-form structure |
| `style: research paper` / `IEEE` / `publishing paper` | `academic` + passive hedge |
| `style: novel` / `literary fiction` | `storyteller` → or `fiction-writer` for new fiction |
| `style: sales` / `landing copy` | `sales` |
| `style: technical` / `docs` | `technical` |
| `style: casual` / `blog` | `casual` |
| `style: legal-lite` | `legal-lite` |
| `tone: hemingway` | voice `hemingway` |
| `tone: corporate` / `executive memo` | `corporate` |
| `tone: genz` / `tiktok` | `genz` |
| `like [Author Name]` | nearest preset below OR emulate surface markers only — **original words, no plagiarism** |
| `blend hemingway + academic` | `tone` + `tone2` dual voice |

## Legend tones (voice personas)

| Slug | Use when |
|------|----------|
| `hemingway` | Stark, short, concrete |
| `athena` | Cool strategic logic |
| `marcus` | Stoic meditations |
| `casualexpert` | Explain complex to smart friend |
| `corporate` | Stakeholder memo |
| `academic` | Journal peer voice |
| `journalistic` | *(use styleMode journalistic)* |
| `genz` | Social-native, researched |
| `visionary` | Keynote minimalism |
| `storyteller` | Scene-based narrative |

Full list in HumanizerNinja: `hemingway`, `zeus`, `athena`, `suntzu`, `marcus`, `shakespeare`, `darkknight`, `billionaire`, `merc`, `visionary`, `maverick`, `angrychef`, `valleygirl`, `genz`, `snoop`, `casualexpert`, `corporate`, `academic`.

## Style modes (register layer)

`academic`, `journalistic`, `casual`, `sales`, `storyteller`, `technical`, `legal-lite`

**Stacking:** `tone: hemingway` + `style: journalistic` = voice + register.

## Renowned writer → preset (emulate craft, not copy text)

| User names | Start preset | Notes |
|------------|--------------|-------|
| Hemingway, Carver | `hemingway` | Iceberg, no adverbs |
| Orwell, plain English | `casualexpert` + short sentences | |
| Gladwell, narrative nonfiction | `storyteller` + `journalistic` | |
| Academic / Nature paper | `academic` styleMode | |
| Dissertation | `academic` + hedge + section-aware | |
| Vonnegut, Saunders | `storyteller` + fragments | |
| Corporate keynote | `visionary` or `corporate` | |

**Rule:** Emulate **cadence and craft** — never reproduce copyrighted passages. New sentences only.

## Dual-tone blending

When user gives two tones: alternate sentence-level markers from both voices (see HumanizerNinja `buildHumanizationPrompt` blend rules). Minimum 2 sentences each voice detectable.
