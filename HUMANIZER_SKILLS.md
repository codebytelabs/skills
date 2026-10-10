# Humanizer Skills Manifest

> Anti-AI-slop rewrite — burstiness, lexicon ban, style presets, deplagiarize.  
> Upstream product: `~/HumanizerNinja` (humanizer.ninja)  
> Router: `humanizer-router` / `/humanizer`

Path: `~/skills/<folder>/SKILL.md`

---

## Entry points

| When | Skill / Command |
|------|-----------------|
| Humanize / less AI / detector / plagiarism | `humanizer-router` / `/humanizer` |
| Full rewrite pipeline | `humanizer` / `/humanize` |

---

## Style phrases (inline in prompt)

| Phrase | Preset |
|--------|--------|
| `style: academic` / dissertation / research paper | academic |
| `style: journalistic` / news | journalistic |
| `style: novel` / literary | storyteller |
| `style: sales` / copy | sales |
| `style: technical` | technical |
| `tone: hemingway` / corporate / genz / … | voice slug |
| `blend A + B` | dual tone |
| `Turnitin` / `deplagiarize` / `full` | + deplagiarize pass |

Full table: `humanizer/references/style-presets.md`

---

## Pipeline

```
parse tone/style → core-rules → humanize → clean → quality gate (≤25)
→ optional deplagiarize → deliver plain prose only
```

---

## Not humanizer

| Task | Skill |
|------|-------|
| New fiction from idea | `fiction-writer` |
| Terse chat | `caveman` (default lite) |
| Shrink CLAUDE.md | `compress` |

---

## Sync

Lives in `~/skills/` → symlinked Cursor, Windsurf, Codex, OpenCode, etc.  
Routing: `skill-router.mdc` + `CORE_SKILLS.md` + `global_rules.md`
