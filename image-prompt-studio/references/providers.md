# Provider guide

Read this when the user names a generator, or when the script's output needs hand-tuning.
The same effect has to be worded differently per tool, because each one reads prompts in its own way.

## Quick table

| Provider | Prompt style | Photo edit | Face stays the same? | Aspect ratio |
|---|---|---|---|---|
| ChatGPT (GPT Image) | Full sentences | Upload photo, then prompt | Good if you say "keep face, hair, clothes" | Say it in words ("4:5 portrait") |
| Gemini / Nano Banana | Full sentences, conversational | Strong at edits and follow-ups | Good; fix drift with one small follow-up | Say it in words |
| Grok image | Full sentences | Supported, quality varies | Check each result | Say it in words |
| Adobe Firefly | Full sentences | Via Generative Fill / reference | Moderate | Pick in the UI |
| Ideogram | Full sentences, put text in "quotes" | Limited | Moderate | Pick in the UI |
| FLUX Kontext, Seedream, Qwen-Edit | Short instruction ("change X, keep Y") | Built for edits | Good | Usually follows input |
| Midjourney | Comma keywords plus flags | Not a true editor; uses image or omni reference | Weakest for exact likeness | `--ar 4:5` |
| Stable Diffusion, FLUX dev, ComfyUI | Keywords plus a separate negative prompt | img2img, denoise about 0.4 to 0.6 | Needs IP-Adapter, PuLID or InstantID | Set canvas size |

Flag names and features change between versions. For Midjourney especially, tell the user to check current docs.

## How to adapt a prompt

**Sentence providers (ChatGPT, Gemini, Grok, Firefly, Ideogram)**
1. Start with the action: "Edit the attached photo." or "Create a photo of ..."
2. State the effect in one or two plain sentences.
3. Add a "keep" line: face, hairstyle, clothing, framing.
4. Add composition and aspect ratio last.

**Instruction-edit models (Kontext, Seedream, Qwen-Edit)**
Keep it short and direct: "Make this a photo booth strip of four frames. Keep the face identical." Long scene descriptions work worse here than in generators.

**Midjourney**
- Drop filler words. Use comma-separated descriptors.
- Put the strongest idea first.
- Add `--ar`, and `--style raw` for a less stylised look.
- Use `--no` for exclusions.
- For a real person's face, use the omni/character reference. Expect drift.

**Stable Diffusion / FLUX dev**
- Positive prompt: subject, effect keywords, quality words.
- Negative prompt: deformed face, extra fingers, blurry, watermark.
- For photo-based work use img2img plus an identity adapter.

## Unknown provider

Use the sentence style. It works on most tools. Ask which tool they are using only if the answer would change the result a lot (for example, Midjourney vs ChatGPT), otherwise just give the sentence version and offer to convert.

## When a code does nothing

Some tools ignore slash codes. In Gemini, for example, a bare code can return a menu of prompt options instead of an image. Never rely on the code itself. Always send the expanded description.
