#!/usr/bin/env python3
"""Standalone CLI for Photoshoot (ComfyUI-Photoshoot prompt & series engine).

Runs completely offline without ComfyUI using pure Python stdlib modules in ../nodes
and starter packs in ../packs. Produces structured multi-shot prompts, motion cues,
dimensions, seeds, and captions ready for OpenArt, Higgsfield, fal, Imagen, or FreeLLM.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from nodes import (  # noqa: E402
    eigene,
    expression_builder,
    i18n,
    lighting_builder,
    location_builder,
    person_builder,
    person_presets,
    pose_builder,
    regie,
    shoot_datei,
    shooting,
    style_builder,
)

DEFAULT_TEMPLATE = "{style}, {expression}, {camera}, {scene}, {lighting}, {person}, {pose}"


def _load_starter_packs(pack_names: list[str] | None = None) -> None:
    """Register built-in packs (or all packs in packs/) into custom entries."""
    pack_dir = Path(eigene.KATALOG_ORDNER)
    if not pack_dir.is_dir():
        return
    if not pack_names:
        pack_names = sorted(p.stem for p in pack_dir.glob("*.json") if p.name != "index.json")

    # Load selected pack files cleanly without mutating user directories
    vergeben: dict = {}
    all_entries = []
    neu: dict = {}
    outfits: list = []
    for raw in pack_names:
        slug = raw[:-5] if raw.endswith(".json") else raw
        path = pack_dir / f"{slug}.json"
        if not path.is_file():
            raise SystemExit(f"Unknown pack {raw!r}. Run `photoshoot.py list packs` to see valid names.")
        data = json.loads(path.read_text(encoding="utf-8"))
        gut, _ = eigene.pruefe(data, path.name, vergeben)
        for entry in gut:
            neu.setdefault((entry["builder"], entry["feld"]), []).append(entry)
        all_entries.extend(gut)
        gut_out, _ = eigene.pruefe_outfits(data, all_entries, path.name)
        outfits.extend(gut_out)
    eigene.EINTRAEGE.clear()
    eigene.EINTRAEGE.update(neu)
    eigene.OUTFITS[:] = outfits


def _shoot_to_studio_state(shoot: dict) -> dict:
    """Convert validated shoot_datei dict into Krea2Photoshooting ShootingState."""
    state = copy.deepcopy(shoot.get("series") or {})
    if "person" in shoot:
        state["_person"] = copy.deepcopy(shoot["person"])
    if "wardrobe" in shoot:
        state["_wardrobe"] = copy.deepcopy(shoot["wardrobe"])
    if "person2" in shoot:
        state["person2Aktiv"] = True
        state["_person2"] = copy.deepcopy(shoot["person2"])
    if "wardrobe2" in shoot:
        state["_wardrobe2"] = copy.deepcopy(shoot["wardrobe2"])
    if "lighting" in shoot:
        state["_lighting"] = copy.deepcopy(shoot["lighting"])
    if "style" in shoot:
        state["_style"] = copy.deepcopy(shoot["style"])
    if "location" in shoot:
        state["_location"] = copy.deepcopy(shoot["location"])
    if shoot.get("scene"):
        state["_scene"] = str(shoot["scene"])
    state["_template"] = str(shoot.get("template") or DEFAULT_TEMPLATE)
    return state


def _en_map(builder_name: str, field: str, keys: list[str]) -> list[str]:
    tbl = i18n.tabelle().get(builder_name, {}).get(field, {})
    return [str(tbl.get(k, k)) for k in keys]


def cmd_list(args: argparse.Namespace) -> None:
    kind = args.what
    if kind == "recipes":
        for de_name, desc, cfg in shooting.REZEPTE:
            en_name = _en_map("series", "rezept", [de_name])[0]
            print(f"{en_name:14} (key: {de_name})  photos={cfg['anzahl']}  — {desc}")
        return

    if kind == "packs":
        idx_path = Path(eigene.KATALOG_ORDNER) / "index.json"
        data = json.loads(idx_path.read_text(encoding="utf-8")) if idx_path.is_file() else {}
        for p in data.get("packs") or []:
            slug = str(p.get("file", "")).replace(".json", "")
            print(f"{slug:18} {p.get('name', ''):28} entries={p.get('entries', 0)} outfits={p.get('outfits', 0)}")
        return

    if kind == "styles":
        for cat in ("look", "genre", "optik", "finish"):
            items = _en_map("style", cat, [x[0] for x in style_builder.PRESETS[cat]])
            print(f"[{cat}] ({len(items)}): " + ", ".join(items))
        return

    if kind == "lighting":
        for cat in ("setup", "richtung", "atmosphaere"):
            items = _en_map("lighting", cat, [x[0] for x in lighting_builder.PRESETS[cat]])
            print(f"[{cat}] ({len(items)}): " + ", ".join(items))
        return

    if kind == "locations":
        for cat in ("ort", "tageszeit", "wetter", "jahreszeit"):
            items = _en_map("location", cat, [x[0] for x in location_builder.PRESETS[cat]])
            print(f"[{cat}] ({len(items)}): " + ", ".join(items))
        return

    if kind == "person":
        for field in sorted(person_builder.PRESETS):
            if field.startswith("_"):
                continue
            vals = [x[0] for x in person_builder.PRESETS[field]]
            items = _en_map("person", field, vals)
            print(f"[{field}] ({len(items)}): " + ", ".join(items[:20]) + (" ..." if len(items) > 20 else ""))
        return

    if kind in ("pose", "expression"):
        mod = pose_builder if kind == "pose" else expression_builder
        for cat, entries in mod.PRESETS.items():
            items = _en_map(kind, cat, [x[0] for x in entries])
            print(f"[{cat}] ({len(items)}): " + ", ".join(items[:20]) + (" ..." if len(items) > 20 else ""))
        return


def cmd_pack(args: argparse.Namespace) -> None:
    _load_starter_packs([args.name])
    pack_path = Path(eigene.KATALOG_ORDNER) / f"{args.name.removesuffix('.json')}.json"
    raw = json.loads(pack_path.read_text(encoding="utf-8"))
    if args.json:
        print(json.dumps({"pack": raw, "loaded_outfits": eigene.OUTFITS}, indent=2, ensure_ascii=False))
        return
    print(f"Pack: {raw.get('name')} ({pack_path.name})")
    print(f"Custom entries ({len(raw.get('entries', []))}):")
    for e in raw.get("entries", []):
        print(f"  - [{e['field']}] {e['en']} -> {e['prompt'][:85]}")
    print(f"Complete outfits ({len(eigene.OUTFITS)}):")
    for o in eigene.OUTFITS:
        print(f"  - {o['name']}: {o['felder']}")


def _apply_pack_to_shoot(shoot: dict, pack_names: list[str], outfit_limit: int | None) -> None:
    _load_starter_packs(pack_names)
    outfits = []
    for o in eigene.OUTFITS:
        outfits.append({
            "name": o["name"],
            "felder": dict(o["felder"]),
            "texte": dict(o.get("texte") or {}),
        })
        if outfit_limit and len(outfits) >= outfit_limit:
            break
    if outfits:
        shoot["wardrobe"] = {"outfits": outfits}


def _apply_overrides(shoot: dict, args: argparse.Namespace) -> dict:
    if getattr(args, "pack", None):
        _apply_pack_to_shoot(shoot, args.pack, getattr(args, "max_outfits", None))
    series = shoot.setdefault("series", {})
    if getattr(args, "recipe", None):
        series["recipe"] = args.recipe
    if getattr(args, "photos", None):
        series["anzahl"] = args.photos
    if getattr(args, "seed", None) is not None:
        series["serienSeed"] = args.seed
        series.setdefault("aktiv", {})["rausch"] = False
    if getattr(args, "mood_arc", None):
        series["bogen"] = args.mood_arc
    if getattr(args, "aspect", None):
        series["festesFormat"] = args.aspect
        series.setdefault("aktiv", {})["format"] = False
    if getattr(args, "template", None):
        shoot["template"] = args.template
    if getattr(args, "look", None):
        shoot.setdefault("style", {}).setdefault("felder", {})["look"] = args.look
    if getattr(args, "genre", None):
        shoot.setdefault("style", {}).setdefault("felder", {})["genre"] = args.genre
    if getattr(args, "lens", None):
        shoot.setdefault("style", {}).setdefault("felder", {})["optik"] = args.lens

    # Re-validate after overrides (keep loaded packs registered during pruefe!)
    checked, errors, notes = shoot_datei.pruefe(shoot)
    if errors:
        raise SystemExit("Validation errors after overrides:\n  - " + "\n  - ".join(errors))
    if getattr(args, "pack", None):
        checked["_packs"] = [p.removesuffix(".json") for p in args.pack]
    return checked


def cmd_brief(args: argparse.Namespace) -> None:
    packs = getattr(args, "pack", None) or []
    if packs:
        _load_starter_packs(packs)
    draft = regie.entwurf(args.brief)
    shoot = draft["shoot"]
    shoot["brief"] = args.brief
    if args.name:
        shoot["name"] = args.name
    shoot = _apply_overrides(shoot, args)

    text = json.dumps(shoot, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
        print(f"Wrote shoot file -> {args.out}")
    if not args.render:
        if not args.out or args.json:
            print(text)
        return

    _render_shoot(shoot, photo=args.photo, all_photos=True, as_json=args.json, prompts_only=args.prompts_only)


def _render_shoot(shoot: dict, photo: int | None, all_photos: bool, as_json: bool, prompts_only: bool) -> None:
    packs = shoot.get("_packs") or []
    if packs:
        _load_starter_packs(packs)
    else:
        _load_starter_packs(None)

    checked, errors, _notes = shoot_datei.pruefe(copy.deepcopy(shoot))
    if errors:
        raise SystemExit("Invalid shoot file:\n  - " + "\n  - ".join(errors))
    if shoot.get("template"):
        checked["template"] = shoot["template"]

    state = _shoot_to_studio_state(checked)
    total = max(1, int(state.get("anzahl") or 1))
    indices = range(1, total + 1) if (all_photos or photo is None) else [photo]

    node = shooting.Krea2Photoshooting()
    state_json = json.dumps(state, ensure_ascii=False)
    results = []
    for idx in indices:
        row = node.shoot(foto=idx, ShootingState=state_json)
        results.append({
            "photo": row[12],
            "framing": row[8],
            "width": row[3],
            "height": row[4],
            "seed": row[5],
            "filename": row[10],
            "prompt": row[15],
            "motion": row[16],
            "caption": row[11],
        })

    if as_json:
        print(json.dumps({"name": checked.get("name"), "photos": results}, indent=2, ensure_ascii=False))
        return

    for item in results:
        if prompts_only:
            print(f"[{item['photo']:02d}] ({item['width']}x{item['height']} seed={item['seed']}) {item['prompt']}")
        else:
            print(f"=== Photo {item['photo']:02d}/{total} | {item['framing']} | {item['width']}x{item['height']} | seed={item['seed']} ===")
            print(f"Prompt : {item['prompt']}")
            print(f"Motion : {item['motion']}\n")


def cmd_render(args: argparse.Namespace) -> None:
    raw = json.loads(Path(args.shoot_json).read_text(encoding="utf-8"))
    shoot = _apply_overrides(raw, args)
    _render_shoot(shoot, photo=args.photo, all_photos=args.all or args.photo is None, as_json=args.json, prompts_only=args.prompts_only)


def cmd_validate(args: argparse.Namespace) -> None:
    _load_starter_packs(None)
    raw = Path(args.shoot_json).read_text(encoding="utf-8")
    res = regie.importiere(raw)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    if res["errors"]:
        raise SystemExit(1)


def cmd_director_prompt(args: argparse.Namespace) -> None:
    variant = "photo" if args.photo else "brief"
    print(regie.erzeuge(args.brief or "", modus=variant))


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="photoshoot.py", description="Standalone ComfyUI-Photoshoot CLI (no ComfyUI needed).")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp_list = sub.add_parser("list", help="List built-in recipes, styles, lighting, locations, packs, or builder fields.")
    sp_list.add_argument("what", choices=["recipes", "packs", "styles", "lighting", "locations", "person", "pose", "expression"])
    sp_list.set_defaults(func=cmd_list)

    sp_pack = sub.add_parser("pack", help="Inspect entries & complete outfits in a starter pack.")
    sp_pack.add_argument("name", help="Pack slug (e.g. streetwear_y2k, vintage, maenner)")
    sp_pack.add_argument("--json", action="store_true")
    sp_pack.set_defaults(func=cmd_pack)

    def _add_override_flags(sp: argparse.ArgumentParser) -> None:
        sp.add_argument("--pack", action="append", help="Apply starter pack outfits (repeatable, e.g. --pack streetwear_y2k)")
        sp.add_argument("--max-outfits", type=int, default=4, help="Cap outfits loaded from --pack (default 4)")
        sp.add_argument("--recipe", help="Recipe name (Editorial, Lookbook, Headshots, Shoes, Test Sheet, Selfie, Anchor Set)")
        sp.add_argument("--photos", type=int, help="Number of photos in series")
        sp.add_argument("--seed", type=int, help="Lock series seed")
        sp.add_argument("--aspect", help="Lock aspect ratio (e.g. 2:3, 4:5, 9:16, 16:9, 1:1)")
        sp.add_argument("--mood-arc", help="Mood arc (Joy, Dominance, Drama)")
        sp.add_argument("--look", help="Film/color look (e.g. 'Kodak Portra', 'Cinestill 800T', 'B&W classic')")
        sp.add_argument("--genre", help="Photography genre (e.g. Editorial, Fashion, Street)")
        sp.add_argument("--lens", help="Optic/lens (e.g. '85mm f/1.4', '35mm f/2')")
        sp.add_argument("--template", help="Override template string")

    sp_brief = sub.add_parser("brief", help="Generate validated shoot JSON (and optionally render prompts) from an English brief.")
    sp_brief.add_argument("brief", help="One-sentence scene/shoot brief in English")
    sp_brief.add_argument("--name", help="Short shoot title")
    sp_brief.add_argument("--out", help="Save shoot JSON to file")
    sp_brief.add_argument("--render", action="store_true", help="Immediately render the full shot series prompts")
    sp_brief.add_argument("--photo", type=int, help="Render a specific 1-based photo index")
    sp_brief.add_argument("--json", action="store_true")
    sp_brief.add_argument("--prompts-only", action="store_true")
    _add_override_flags(sp_brief)
    sp_brief.set_defaults(func=cmd_brief)

    sp_render = sub.add_parser("render", help="Render prompts, dimensions, seeds, and I2V motion from a shoot JSON file.")
    sp_render.add_argument("shoot_json", help="Path to photoshoot-shoot/1 JSON file")
    sp_render.add_argument("--photo", type=int, help="Single 1-based photo number")
    sp_render.add_argument("--all", action="store_true", help="Render every photo in the series (default if --photo omitted)")
    sp_render.add_argument("--json", action="store_true")
    sp_render.add_argument("--prompts-only", action="store_true")
    _add_override_flags(sp_render)
    sp_render.set_defaults(func=cmd_render)

    sp_val = sub.add_parser("validate", help="Validate/normalize any shoot JSON file with strict Director checks.")
    sp_val.add_argument("shoot_json")
    sp_val.set_defaults(func=cmd_validate)

    sp_dir = sub.add_parser("director-prompt", help="Print the full Director LLM prompt with every valid built-in preset token.")
    sp_dir.add_argument("brief", nargs="?", default="")
    sp_dir.add_argument("--photo", action="store_true", help="Emit reference-photo reverse-engineering prompt variant")
    sp_dir.set_defaults(func=cmd_director_prompt)

    return p


if __name__ == "__main__":
    parser = build_parser()
    ns = parser.parse_args()
    ns.func(ns)
