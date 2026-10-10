---
name: film-character-bible
description: >-
  Character bible manager for AI film. Maintains age, hair, eyes, wardrobe, voice,
  Soul ID, reference IDs, walking style, poses. Injects locked descriptors when
  user says Use Arjun or @CharacterName. Triggers /character-bible, soul
  character, character consistency, identity lock.
od.mode: utility
od.category: video-generation
triggers: character bible, soul character, character consistency, use arjun, identity lock
---

# Film Character Bible

Consistency layer — half the battle in AI video.

## Storage

Per project: `projects/<slug>/characters/<name>.md`  
Global registry: `projects/_registry/characters.md` (cross-project Souls)

## Character file template

```markdown
# [Name]

## Identity
| Field | Locked value |
|-------|--------------|
| Age | |
| Gender | |
| Ethnicity / look | |
| Hair | |
| Eyes | |
| Skin | |
| Build | |

## Wardrobe defaults
- [outfit A], [outfit B]

## Personality / energy
[3 traits]

## Motion
- Walk: [pace, posture]
- Favorite poses: [list]

## Voice
- Higgsfield voice ID: 
- ElevenLabs ID (if external):
- Pace: [slow / conversational / fast]

## Higgsfield
- Soul ID: 
- @tag: @Name
- Reference image job_ids: [list]
- Element IDs: [from show_reference_elements]

## Locked prompt fragment
```
[Copy-paste block — NEVER change hair/eye tokens between gens]
```

## Workflow

### New character
1. Define bible entry (grey-bg reference sheet prompt in guide).
2. Generate refs via `generate_image` (`soul_2` one-off or train).
3. Train Soul: `show_characters(action:'train')` when user has 5–20 photos.
4. Save `soul_id` + refs to bible file.

### "Use [Name]"
1. Load `characters/<name>.md`.
2. Inject locked fragment + `soul_id` into all prompts.
3. Never re-roll face adjectives.

## MCP

- `show_characters` — list existing Souls
- `generate_image` with `soul_id` for trained character
- `show_reference_elements` for scene props/locations

## Rules

- Grey background for reference sheets (tested best).
- 20+ training images for hero consistency; 5–8 minimum for tests.
- Multiple characters in one scene → separate Souls, one `@tag` each.
