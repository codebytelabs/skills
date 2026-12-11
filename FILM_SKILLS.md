# Film & Higgsfield Skills Manifest

> Compact routing for AI image/video production.  
> **Default generate MCP:** OpenArt (`openart-router` / `OPENART.md`) — user subscription.  
> Higgsfield: Soul / 3D / marketing+shorts studios (`higgsfield-router`).  
> Full Higgsfield cheat sheet: `~/skills/higgsfield-router/references/mcp-quickref.md`

Path: `~/skills/<folder>/SKILL.md` — invoke with `/command` or skill name.

---

## Entry points

| When | Skill / Command | Action |
|------|-----------------|--------|
| Any Higgsfield image/video/audio task | `higgsfield-router` / `/higgsfield` | Soul, 3D, studios, named Higgsfield |
| OpenArt stills/clips (default generator) | `openart-router` / `/openart` | MCP catalog + Smart Shot — `OPENART.md` |
| New film/ad/short from scratch | `film-producer` / `/producer` | Pre-production package first |
| Full creative from brief | `film-director` / `/director` | Story → screenplay → beats → shots |

---

## Pre-production

| When | Skill / Command |
|------|-----------------|
| Creative brief, story bible, generation plan | `film-producer` / `/producer` |
| Story, screenplay, beat sheet, emotion curve | `film-director` / `/director` |
| Shot list, panel breakdown, transitions | `film-storyboard` / `/storyboard` |
| Character consistency, Soul IDs, @tags | `film-character-bible` / `/character-bible` |
| Multi-shot portrait/lookbook/couple prompt series (offline CLI) | `photoshoot` / `/photoshoot` |
| Project folders, naming, asset registry | `film-asset-manager` / `/asset-manager` |

---

## Generation prep

| When | Skill / Command |
|------|-----------------|
| Idea → multi-model prompts (Higgsfield, Kling, Veo, Flux…) | `film-prompt-engineer` / `/prompt-engineer` |
| Polish weak prompt → cinema-grade spec | `film-prompt-refiner` / `/prompt-refiner` |
| Shot N → lens, lighting, movement → Higgsfield prompt | `film-cinematographer` / `/cinematographer` |
| Draft → turbo → hero model tiering | `film-credit-optimizer` / `/credit-optimizer` |
| Pre-gen continuity pass | `film-continuity` / `/continuity` |

---

## Post & QC

| When | Skill / Command |
|------|-----------------|
| Critique generated clip, suggest regen prompt | `film-video-critic` / `/video-critic` |
| Upload video → prompt + camera + lighting breakdown | `film-reverse-engineer` / `/reverse-engineer` |

---

## Specialized

| When | Skill / Command |
|------|-----------------|
| Lip sync, dubbing, speech pacing | `film-lipsync` / `/lipsync` |
| Color palette / film stock / grade refs | `film-colorist` / `/colorist` |
| SFX, music beds, atmosphere | `film-sound-design` / `/sounddesigner` |
| Product / UGC / platform ad scripts | `film-ad-creator` / `/ad-creator` |
| YouTube retention, hooks, B-roll plan | `film-youtube-director` / `/youtube-director` |

---

## Automation

| When | Skill / Command |
|------|-----------------|
| N prompts / outfits / hooks at once | `film-batch-generator` / `/batch-generator` |
| Same scene, many style variants | `film-variant-generator` / `/variant-generator` |

---

## Existing library (reuse)

| When | Skill |
|------|-------|
| Campaign concept, Cannes-style critique | `creative-director` |
| Ad copy headlines | `ad-creative` |
| Deep research | `deep-research-agent` |
| fal.ai models (non-Higgsfield) | `fal-generate`, `fal-kling-o3`, `fal-video-edit` |
| Programmatic motion (HTML/React) | `video-hyperframes`, `remotion` |

---

## Standard project root

```
~/AIGenerated-Image-FilmMaking-Workflows/
├── Docs/
├── projects/<slug>/
│   ├── brief.md
│   ├── story-bible.md
│   ├── shot-bible.md
│   ├── generation-plan.md
│   ├── characters/
│   ├── storyboards/
│   ├── prompts/
│   ├── assets/
│   └── exports/
```
