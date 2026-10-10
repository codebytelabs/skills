---
name: image-prompt-studio
description: Turn short "image codes" (like /droneview, /polaroid, /cctv, /fisheye, /photobooth) and trending looks (Instagram influencer shots, Nano Banana figurines, retro saree, film-strip, photo-booth) into full, ready-to-paste prompts for ANY image generator - ChatGPT, Gemini / Nano Banana, Midjourney, Grok, Firefly, Ideogram, FLUX, Stable Diffusion, or an unknown tool. Use this skill whenever the user mentions image codes, slash codes, "secret codes" for ChatGPT or Gemini images, trending AI photo prompts, Instagram or influencer-style AI photos, Nano Banana prompts, photo-edit prompts for their selfie, or asks to convert a prompt from one image tool to another, even if they never say "skill" or name a provider.
---

# Image Prompt Studio

Short image codes are not real commands. They are style hints that some image models happen to understand. This skill takes a code or a look, writes out what it actually means, and formats the prompt for whichever generator the user has. That way it keeps working when the code does nothing.

## Workflow

1. **Find the goal.** What effect or look does the user want? A code (`/droneview`), a trend ("Nano Banana figurine"), an Instagram style, or a free description.
2. **Find the provider.** Use the one the user names. If they don't name one, write the sentence-style prompt, which works almost everywhere, and offer to convert. Ask only if the answer would change the result a lot.
3. **Check for a photo.** If the user is editing their own photo, the prompt needs a "keep" line so the face and clothes don't change. If they have no photo, the prompt describes a scene instead.
4. **Build the prompt.** Run the script (below), or compose by hand with the universal formula if the effect is not in the catalog.
5. **Deliver.** Give one ready-to-paste prompt in a code block, one line on how to use it, and any provider note that matters. Offer 2 variations only if asked.

## Use the script

`scripts/build_prompt.py` reads `assets/effects.json` (144 effects) and formats for the provider.

```bash
python scripts/build_prompt.py --list                      # everything, grouped
python scripts/build_prompt.py --list --category influencer
python scripts/build_prompt.py --search mirror             # find a code
python scripts/build_prompt.py --effect /droneview --provider midjourney --photo --ar 4:5
python scripts/build_prompt.py --effect cctv --provider chatgpt --subject "an empty office hallway at night"
python scripts/build_prompt.py --effect editorial --provider gemini --photo --keep "face, hairstyle"
```

Categories: `camera`, `layout`, `photo`, `design`, `influencer`, `trend`, plus style groups (`art`, `modern`, `fantasy`, `material`, `effect`, `scifi`, `branding`, `ui`, `abstract`, `misc`).

If the script can't run, read `assets/effects.json` directly and apply the formula below. The `text` field is the sentence-style description, `kw` is the keyword version.

For provider details, read `references/providers.md`.
For character turnaround sheets, wet/sheer fabric dynamics, and smartphone realism recipes, read `references/high-glamour-recipes.md`.

## Universal formula (for anything not in the catalog)

Subject, then effect, then composition, then what to keep, then what to avoid.

- **Subject:** who or what, and what they are doing.
- **Effect:** describe it in checkable details (light, lens, colour, layout), not vague words. "Warm backlight, deep shadows, slightly desaturated" beats "cinematic".
- **Composition:** close-up or wide, angle, where the subject sits.
- **Keep:** for photo edits, name what must not change (face, hair, clothes, framing).
- **Avoid:** other people, extra text, anything that would break the effect.

Change one thing at a time when refining, so the user learns what made the difference.

## Be honest about the codes

- Say plainly that slash codes are not official. They are community shorthand and results vary by tool and version.
- The `verified` field in the data says where each one comes from: `published-list`, `community-list`, `name-unconfirmed` (the effect is real, the exact name is a guess) or `original` (written for this skill).
- Never claim a code "unlocks" something. The expanded prompt is what does the work.
- If the user pastes a list with blanks or names you don't know, say which ones you matched by guess.

## Safety and consent

- Use photos of the user themselves, or of people who agreed. Decline to put a real person who didn't consent into misleading, sexualised or humiliating images.
- Don't help make images that pass as real evidence of something that never happened (fake CCTV of a real person doing a crime, fake news photos, forged documents or currency). The `cctv` and `currency` looks are fine as obvious stylised art, not as deception.
- Influencer-style images of an AI or fictional person are fine. If the user will post them, suggest labelling them as AI-made where the platform asks for it.
- No sexualised content involving anyone who could be a minor.

## Output format

Keep it short and plain. Example:

> Here's the Gemini version:
> ```
> Edit the attached photo. Show the scene from a high aerial drone perspective... Keep the person's face, features, hairstyle and clothing exactly the same.
> ```
> Upload your photo first. If the face drifts, reply with "keep my face exactly as in the original."

When the user asks for "all the codes" or a full table, run `--list` and present the catalog grouped by category, with the one-line meaning. Flag the unconfirmed names.

## Examples

**Input:** "give me the /fisheye one for midjourney"
**Do:** run with `--provider midjourney`, return the keyword prompt with `--style raw`, note that Midjourney won't hold a real face exactly.

**Input:** "I'm in Gemini, make me a retro saree portrait from my selfie"
**Do:** `--effect retrosaree --provider gemini --photo`, keep line included, mention follow-up corrections.

**Input:** "what other codes are there like /polaroid?"
**Do:** `--search` or `--list --category photo`, show the matches with meanings.

**Input:** "convert this ChatGPT prompt to Stable Diffusion"
**Do:** no catalog needed. Split into positive keywords and a negative prompt, add img2img and identity-adapter advice from `references/providers.md`.
