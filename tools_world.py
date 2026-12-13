#!/usr/bin/env python3
"""The world map page's data and pictures, taken from the game itself.

    python3 tools_world.py /path/to/starbud      → world_data.json, assets/world/world_<lang>.webp

The chart is the game's own painted backdrop (assets/maps/world/world_map.jpg) with every place drawn where the game
puts it (data/world_map.json, the same sums as tools/gen_world_guide.py in the game): its round picture (the corner-map
picture of that place), the roads between places, and its name in each of the site's languages.
"""
import json
import os
import sys

GAME = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "starbud")
os.environ.setdefault("STARBUD_GAME", GAME)
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from l10n_port import Table  # noqa: E402

OUT = os.path.join(ROOT, "assets", "world")


def load(name):
    with open(os.path.join(GAME, "data", name), encoding="utf-8") as f:
        return json.load(f)


EN = load("i18n_en.json")["exact"]
MAPS = {m["id"]: m for m in load("maps.json")}
ENC = {e["id"]: e for e in load("encounters.json")}
W = load("world_map.json")
REGION = {"central": ("中央島", "Central Isle"), "spring": ("春島", "Spring Isle"), "summer": ("夏島", "Summer Isle"),
          "autumn": ("秋島", "Autumn Isle"), "winter": ("冬島", "Winter Isle"), "lost": ("遺忘島", "Forgotten Isle"),
          "sun": ("旭日島", "Sunrise Isle"), "moon": ("皓月島", "Bright Moon Isle")}
ORDER = ["central", "spring", "summer", "autumn", "winter", "lost", "sun", "moon"]
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
FONT_INDEX = {"zh": 3, "zh-cn": 2, "en": 3, "ja": 0, "ko": 1}


def name_pair(m):
    return [m["name"], m.get("name_en") or EN.get(m["name"], m["name"])]


def chart_points(width):
    """place -> (x, y) on a picture `width` wide (the game's WorldAtlas sums, as in tools/gen_world_guide.py)."""
    px, py = W["pitch"]
    pad = (105.0, 78.2)
    raw = {k: (v[0] * px, v[1] * py) for k, v in W["pos"].items()}
    lo = (min(p[0] for p in raw.values()), min(p[1] for p in raw.values()))
    hi = (max(p[0] for p in raw.values()), max(p[1] for p in raw.values()))
    size = hi[0] - lo[0] + pad[0] * 2
    k = width / size
    return {n: ((p[0] - lo[0] + pad[0]) * k, (p[1] - lo[1] + pad[1]) * k) for n, p in raw.items()}, k


def roads():
    out = set()
    pos = W["pos"]
    for m in MAPS.values():
        for e in m.get("exits", []):
            a, b = m["id"], e["to"]
            if a in pos and b in pos and a != b:
                out.add(tuple(sorted([a, b])))
    for a, b in (("dew_village", "dew_meadow"), ("dew_meadow", "dew_forest")):
        out.add(tuple(sorted([a, b])))
    return sorted(out)


def draw(lang, names):
    from PIL import Image, ImageDraw, ImageFont, ImageOps
    base = Image.open(os.path.join(GAME, "assets", "maps", "world", "world_map.jpg")).convert("RGB")
    S = 1600
    base = base.resize((S, round(base.height * S / base.width)), Image.LANCZOS)
    P, k = chart_points(S)
    dr = ImageDraw.Draw(base, "RGBA")
    for a, b in roads():
        dr.line([P[a], P[b]], fill=(255, 248, 225, 230), width=7)
        dr.line([P[a], P[b]], fill=(196, 160, 96, 255), width=3)
    R = int(44 * k)
    font = ImageFont.truetype(FONT, 15 if lang == "en" else 17, index=FONT_INDEX[lang])
    big = ImageFont.truetype(FONT, 24 if lang == "en" else 28, index=FONT_INDEX[lang])
    for n, (x, y) in P.items():
        mini = os.path.join(GAME, "assets", "maps", "mini", "%s.jpg" % n)
        ring = {"town": (255, 214, 92), "field": (255, 255, 255), "dungeon": (190, 150, 255)}.get(MAPS[n]["kind"], (255, 255, 255))
        dr.ellipse([x - R - 4, y - R - 4, x + R + 4, y + R + 4], fill=ring + (255,), outline=(90, 70, 50, 255), width=2)
        if os.path.exists(mini):
            im = Image.open(mini).convert("RGB")
            im = ImageOps.fit(im, (R * 2, R * 2), Image.LANCZOS)
            mask = Image.new("L", (R * 2, R * 2), 0)
            ImageDraw.Draw(mask).ellipse([0, 0, R * 2 - 1, R * 2 - 1], fill=255)
            base.paste(im, (int(x - R), int(y - R)), mask)
        label = names[n]
        tw = dr.textlength(label, font=font)
        dr.text((x - tw / 2, y + R + 6), label, font=font, fill=(60, 44, 30, 255), stroke_width=3, stroke_fill=(255, 252, 240, 255))
    for rg, (cx, cy) in W["labels"].items():
        x, y = chart_points(S)[0]["dew_village"]
        px, py = W["pitch"]
        # labels are in the same columns and rows as the places
        lx = P["dew_village"][0] + (cx - W["pos"]["dew_village"][0]) * px * k
        ly = P["dew_village"][1] + (cy - W["pos"]["dew_village"][1]) * py * k
        label = names["@" + rg]
        tw = dr.textlength(label, font=big)
        dr.text((lx - tw / 2, ly - 16), label, font=big, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(70, 90, 140, 255))
    os.makedirs(OUT, exist_ok=True)
    base.save(os.path.join(OUT, "world_%s.webp" % lang), "WEBP", quality=84, method=6)


def main():
    pos = W["pos"]
    isles = []
    for rg in ORDER:
        places = []
        ids = [n for n in pos if MAPS[n]["region"] == rg]
        ids.sort(key=lambda n: (MAPS[n].get("level_range", [0])[0], n))
        for n in ids:
            m = MAPS[n]
            enc = ENC.get(m.get("encounter", ""), {})
            lv = enc.get("level_range") if m["kind"] != "town" else None
            boss = m.get("boss") if isinstance(m.get("boss"), dict) else None
            blv = ENC.get(boss.get("encounter", ""), {}).get("level_range") if boss else None
            places.append({"id": n, "name": name_pair(m), "kind": m["kind"],
                           "lv": "%d–%d" % (lv[0], lv[1]) if lv else "",
                           "boss": [boss["name"], boss.get("name_en") or EN.get(boss["name"], boss["name"])] if boss else None,
                           "boss_lv": blv[0] if blv else 0,
                           "rooms": [name_pair(MAPS[e["to"]]) for e in m.get("exits", []) if MAPS.get(e["to"], {}).get("kind") == "interior"]})
        isles.append({"id": rg, "name": list(REGION[rg]), "places": places})
    with open(os.path.join(ROOT, "world_data.json"), "w", encoding="utf-8") as f:
        json.dump({"isles": isles}, f, ensure_ascii=False, indent=1)
    zh = {n: MAPS[n]["name"] for n in pos}
    zh.update({"@" + r: REGION[r][0] for r in REGION})
    en = {n: name_pair(MAPS[n])[1] for n in pos}
    en.update({"@" + r: REGION[r][1] for r in REGION})
    tables = {"ja": Table("ja"), "ko": Table("ko"), "zh-cn": Table("zh-cn")}
    for lang in ["zh", "zh-cn", "en", "ja", "ko"]:
        if lang == "zh":
            names = zh
        elif lang == "en":
            names = en
        elif lang == "zh-cn":
            names = {n: tables["zh-cn"](v) for n, v in zh.items()}
        else:
            names = {n: tables[lang](v) for n, v in en.items()}
        draw(lang, names)
    print("world", sum(len(i["places"]) for i in isles), "places")


if __name__ == "__main__":
    main()
