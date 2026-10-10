#!/usr/bin/env python3
"""Turn an image 'code' (like /droneview) or a look name into a ready-to-paste
prompt for a specific image generator.

Examples:
  python build_prompt.py --list
  python build_prompt.py --list --category influencer
  python build_prompt.py --search mirror
  python build_prompt.py --effect /droneview --provider midjourney --photo --ar 4:5
  python build_prompt.py --effect cctv --provider chatgpt --subject "an empty office hallway"
  python build_prompt.py --effect editorial --provider gemini --photo --keep "face, hairstyle"
"""
import argparse, difflib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "assets", "effects.json")

# style: prose = full sentences, mj = comma keywords + flags, sd = keywords + separate negative
PROVIDERS = {
    "chatgpt": {"style": "prose", "label": "ChatGPT image (GPT Image)",
                "aliases": ["gpt", "openai", "gpt-image", "dalle", "dall-e", "sora"]},
    "gemini": {"style": "prose", "label": "Gemini / Nano Banana",
               "aliases": ["nano-banana", "nanobanana", "banana", "google", "imagen"]},
    "grok": {"style": "prose", "label": "Grok image", "aliases": ["xai", "aurora"]},
    "firefly": {"style": "prose", "label": "Adobe Firefly", "aliases": ["adobe"]},
    "ideogram": {"style": "prose", "label": "Ideogram", "aliases": []},
    "flux-kontext": {"style": "prose", "label": "FLUX Kontext / instruction-edit models",
                     "aliases": ["kontext", "seedream", "qwen-edit"]},
    "midjourney": {"style": "mj", "label": "Midjourney", "aliases": ["mj"]},
    "sd": {"style": "sd", "label": "Stable Diffusion / FLUX dev / ComfyUI",
           "aliases": ["stable-diffusion", "sdxl", "comfyui", "flux", "flux-dev", "leonardo"]},
    "generic": {"style": "prose", "label": "Any generator", "aliases": ["any", "auto", "unknown"]},
}

SD_NEGATIVE = ("deformed face, extra fingers, distorted hands, blurry, low quality, watermark, "
               "unwanted text, plastic skin, duplicate person")
DEFAULT_KEEP = "the person's face, features, hairstyle and clothing"


def load():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)["effects"]


def norm(s):
    return s.strip().lstrip("/").lower().replace(" ", "").replace("-", "").replace("_", "")


def find_effect(effects, key):
    k = norm(key)
    for e in effects:
        if norm(e["id"]) == k or k in [norm(a) for a in e["aliases"]]:
            return e
    return None


def find_provider(name):
    n = name.strip().lower()
    for pid, p in PROVIDERS.items():
        if n == pid or n in p["aliases"]:
            return pid
    return None


def build(e, provider, subject, photo, keep, ar, extra):
    p = PROVIDERS[provider]
    style = p["style"]
    notes = []
    if e["verified"] in ("name-unconfirmed",):
        notes.append("The effect is real, but this exact code name is a guess. If the user's source "
                     "used a different name, the expansion above still applies.")
    if e["verified"] != "original":
        notes.append("Slash codes aren't official. This prompt spells out the effect, so it works "
                     "even where the code itself does nothing.")

    if style == "prose":
        parts = []
        if photo:
            parts.append("Edit the attached photo.")
            parts.append(e["text"])
            parts.append(f"Keep {keep} exactly the same.")
        else:
            if subject:
                parts.append(subject[:1].upper() + subject[1:].rstrip(".") + ".")
            parts.append(e["text"])
        if extra:
            parts.append(extra.rstrip(".") + ".")
        if ar:
            parts.append(f"Output a {ar} frame.")
        prompt = " ".join(parts)
        if provider == "chatgpt" and photo:
            notes.append("Upload the photo first, then paste this. If it changes the face, add: "
                         "'Change only the style, nothing else about the person.'")
        if provider == "gemini":
            notes.append("Gemini edits well in follow-ups. If something drifts, reply with one small "
                         "correction instead of rewriting the prompt.")
        if provider == "ideogram":
            notes.append("Put any text you want rendered inside double quotes.")
        if provider == "grok":
            notes.append("Check face likeness; ask for another pass if it drifts.")

    elif style == "mj":
        bits = [subject] if (subject and not photo) else []
        bits.append(e["kw"])
        if extra:
            bits.append(extra)
        flags = []
        if ar:
            flags.append(f"--ar {ar}")
        flags.append("--style raw")
        prompt = ", ".join(bits) + " " + " ".join(flags)
        if photo:
            notes.append("Midjourney does not edit a photo strictly. Add the photo as an omni reference "
                         "(--oref in V7, --cref in V6) and tune --ow. The face may still shift. "
                         "Check Midjourney's docs, flag names change between versions.")
        notes.append("Use --no for things to avoid, e.g. --no text, watermark.")

    else:  # sd
        bits = [subject] if (subject and not photo) else []
        bits.append(e["kw"])
        if extra:
            bits.append(extra)
        prompt = ("Positive: " + ", ".join(bits) + ", highly detailed, realistic\n"
                  "Negative: " + SD_NEGATIVE)
        if photo:
            notes.append("Use img2img with denoise about 0.4-0.6 to keep the composition, and an "
                         "identity tool (IP-Adapter / PuLID / InstantID) to hold the face.")
        if ar:
            notes.append(f"Set the canvas size to match {ar} (for SDXL, e.g. 832x1216 for 2:3, 896x1152 for 4:5).")

    return prompt, notes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="list effects (use --category to filter)")
    ap.add_argument("--category", help="filter --list by category")
    ap.add_argument("--search", help="search effect ids, aliases and summaries")
    ap.add_argument("--effect", help="code or look name, with or without the slash")
    ap.add_argument("--provider", default="generic", help="chatgpt, gemini, midjourney, sd, grok, ...")
    ap.add_argument("--photo", action="store_true", help="the user is uploading their own photo")
    ap.add_argument("--subject", default="", help="scene description when there is no photo")
    ap.add_argument("--keep", default=DEFAULT_KEEP, help="what must stay unchanged (photo mode)")
    ap.add_argument("--ar", default="", help="aspect ratio like 4:5, 9:16, 1:1")
    ap.add_argument("--extra", default="", help="extra detail to append")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    a = ap.parse_args()

    effects = load()

    if a.list:
        cats = {}
        for e in effects:
            cats.setdefault(e["category"], []).append(e)
        for c, items in cats.items():
            if a.category and norm(a.category) != norm(c):
                continue
            print(f"\n[{c}]")
            for e in items:
                print(f"  /{e['id']:<18} {e['summary']}")
        return 0

    if a.search:
        q = a.search.lower()
        hits = [e for e in effects if q in e["id"] or q in e["summary"].lower()
                or any(q in al for al in e["aliases"])]
        if not hits:
            print("No match. Describe the look in words instead.")
            return 2
        for e in hits:
            print(f"/{e['id']:<18} [{e['category']}] {e['summary']}")
        return 0

    if not a.effect:
        ap.print_help()
        return 1

    e = find_effect(effects, a.effect)
    if not e:
        ids = [x["id"] for x in effects]
        close = difflib.get_close_matches(norm(a.effect), ids, n=4, cutoff=0.5)
        print(f"Unknown code: {a.effect}", file=sys.stderr)
        if close:
            print("Did you mean: " + ", ".join("/" + c for c in close), file=sys.stderr)
        print("Not in the catalog. Write the effect out in plain words and use the universal formula.",
              file=sys.stderr)
        return 2

    prov = find_provider(a.provider)
    if not prov:
        print(f"Unknown provider '{a.provider}', using generic.", file=sys.stderr)
        prov = "generic"

    photo = a.photo or (e.get("needs_photo") and not a.subject)
    prompt, notes = build(e, prov, a.subject, photo, a.keep, a.ar, a.extra)

    if a.json:
        print(json.dumps({"effect": e["id"], "provider": prov, "verified": e["verified"],
                          "prompt": prompt, "notes": notes}, indent=2, ensure_ascii=False))
        return 0

    print(f"EFFECT:   /{e['id']}  ({e['summary']})  [source: {e['verified']}]")
    print(f"PROVIDER: {PROVIDERS[prov]['label']}")
    print(f"PHOTO:    {'attached photo' if photo else 'text only'}")
    print("\n--- PROMPT ---")
    print(prompt)
    if notes:
        print("\n--- NOTES ---")
        for n in notes:
            print("- " + n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
