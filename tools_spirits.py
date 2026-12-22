#!/usr/bin/env python3
"""The spirit guide page's data, taken from the game itself (the same list the in-game 圖鑑 shows).

    python3 tools_spirits.py /path/to/starbud      → spirits_data.json, assets/spirits/*.webp

Reads data/pets.json, encounters.json, maps.json, items.json and i18n_en.json from the game.
The 152 spirits of the guide; hidden ones are only counted (they stay ？？？ until met), house pets listed apart,
Lv.60 second forms and the later isles' guardians are not in the guide (as in the game).
"""
import json
import os
import sys

GAME = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "starbud")
ROOT = os.path.dirname(os.path.abspath(__file__))
PIC = os.path.join(ROOT, "assets", "spirits")


def load(name):
    with open(os.path.join(GAME, "data", name), encoding="utf-8") as f:
        return json.load(f)


EN = load("i18n_en.json")["exact"]
PETS = {p["species_id"]: p for p in load("pets.json")}
MAPS = {m["id"]: m for m in load("maps.json")}
ITEMS = load("items.json")
ITEMS = ITEMS if isinstance(ITEMS, dict) else {i["id"]: i for i in ITEMS}
REGION = {"central": ("中央島", "Central Isle"), "spring": ("春島", "Spring Isle"), "summer": ("夏島", "Summer Isle"),
          "autumn": ("秋島", "Autumn Isle"), "winter": ("冬島", "Winter Isle"), "lost": ("遺忘島", "Forgotten Isle"),
          "sun": ("旭日島", "Sunrise Isle"), "moon": ("皓月島", "Bright Moon Isle")}
ELEM = {"wood": ("木", "Wood"), "water": ("水", "Water"), "fire": ("火", "Fire"), "earth": ("土", "Earth"), "metal": ("金", "Metal"),
        "light": ("光", "Light"), "dark": ("暗", "Dark")}
ROLE = {"攻": "atk", "法攻": "matk", "速攻": "spd", "坦": "tank", "療": "heal", "輔": "support", "控制": "control"}


def en(zh):
    return EN.get(zh, zh)


def pair(zh, en_=None):
    return [zh, en_ if en_ else en(zh)]


def where_of():
    """species -> [(region, map, level range)], the first map of each isle it turns up on (lowest level first),
    the same rule as the game's guide (menu_overlay._dex_where)."""
    out = {}
    encs = [e for e in load("encounters.json") if str(e.get("id", "")).startswith("enc_")]
    encs.sort(key=lambda e: e.get("level_range", [0])[0])
    for en_ in encs:
        mid = en_.get("map_id", "")
        rg = MAPS.get(mid, {}).get("region", "")
        for sp, _w in en_.get("enemies", []):
            got = out.setdefault(sp, {})
            if rg not in got:
                got[rg] = (mid, en_.get("level_range", [0, 0]))
    return out


def ambush():
    """Hidden encounters (src/core/world/ambush.gd): species -> [(kind, region)], kind "ambush" or "guardian"."""
    import re
    src = open(os.path.join(GAME, "src", "core", "world", "ambush.gd"), encoding="utf-8").read()
    out = {}
    for name, kind in (("REGION", "ambush"), ("GUARDIAN", "guardian")):
        block = re.search(r"const %s := \{(.*?)\}\n" % name, src, re.S).group(1)
        for rg, body in re.findall(r'"(\w+)": (\[[^\]]*\]|"\w+")', block):
            for sp in re.findall(r'"(\w+)"', body):
                out.setdefault(sp, []).append((kind, rg))
    return out


STARTERS = ["fam01_a", "fam02_a", "fam03_a"]


def picture(sp):
    from PIL import Image
    src = os.path.join(GAME, "assets", "art", "pets", "%s.png" % sp)
    if not os.path.exists(src):
        return False
    os.makedirs(PIC, exist_ok=True)
    im = Image.open(src).convert("RGBA")
    bb = im.getbbox()
    if bb:
        im = im.crop(bb)
    side = max(im.size)
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
    sq.resize((160, 160), Image.LANCZOS).save(os.path.join(PIC, "%s.webp" % sp), "WEBP", quality=82, method=6)
    return True


SKILLS = {s["id"]: s for s in load("skills.json")}
# the game's own one-line descriptions: run tools_godot/dump_pet_skill_lines.gd in the game, copy /tmp/pet_skill_lines.json here
LINES = json.load(open(os.path.join(ROOT, "pet_skill_lines.json"), encoding="utf-8"))


def skills_of(p):
    return [{"name": pair(SKILLS[s]["name"], SKILLS[s].get("name_en")), "mp": SKILLS[s]["mp_cost"], "line": LINES[s]} for s in p["skill_pool"]]


def evo_of(p):
    nxt = p.get("evolve_to") or ""
    if nxt not in PETS or PETS[nxt].get("prime"):
        return None
    rq = p.get("requirements", {})
    item = rq.get("item")
    return {"to": pair(PETS[nxt]["name"]), "to_id": nxt, "lv": rq.get("level", 0), "bond": rq.get("bond", 0),
            "item": pair(ITEMS[item]["name"], ITEMS[item].get("name_en")) if item in ITEMS else None}


def main():
    where = where_of()
    # v116 site (2026-12-20): the second journey's own rare spirits are the reward of each isle's fresh-start quests
    quests = json.load(open(os.path.join(GAME, "data", "quests.json")))
    npcs = json.load(open(os.path.join(GAME, "data", "npcs.json")))
    npc_region = {x.get("npc_id"): x.get("region") for x in (npcs if isinstance(npcs, list) else npcs.values()) if isinstance(x, dict)}
    FRESH = {}
    for q in quests:
        if str(q.get("quest_id", "")).startswith("f"):
            pet = q.get("rewards", {}).get("pet")
            if pet:
                sid = str(pet[0] if isinstance(pet, list) else pet)
                if sid in PETS and npc_region.get(q.get("giver_npc")) in REGION:
                    FRESH[sid] = npc_region[q.get("giver_npc")]
    hid = ambush()
    came_from = {p["evolve_to"]: sp for sp, p in PETS.items() if p.get("evolve_to")}
    guide, house, pages, hidden = [], [], [], 0
    for sp in sorted(PETS):
        p = PETS[sp]
        if p.get("guardian") or p.get("prime"):
            continue
        if p.get("hidden") and not p.get("house"):
            hidden += 1
            continue
        if p.get("house"):
            house.append({"id": sp, "name": pair(p["name"]), "element": list(ELEM[p["element"]]), "el": p["element"], "stage": p["stage"],
                          "role": ROLE.get(p.get("role", ""), "atk"), "ride": bool(p.get("rideable")), "evo": evo_of(p), "skills": skills_of(p), "pic": picture(sp)})
            continue
        if p.get("page"):                       # game 118: the four book-page spirits have a page of their own, as in the game
            pages.append({"id": sp, "name": pair(p["name"]), "element": list(ELEM[p["element"]]), "el": p["element"], "role": ROLE.get(p.get("role", ""), "atk"),
                          "isle": list(REGION[p["page_isle"]]), "skills": skills_of(p), "pic": picture(sp)})
            continue
        evo = evo_of(p)
        nxt = p.get("evolve_to") or ""
        prime = None
        if nxt in PETS and PETS[nxt].get("prime"):
            prime = {"name": pair(PETS[nxt]["name"]), "lv": p.get("requirements", {}).get("level", 60)}
        prev = came_from.get(sp)
        places = []
        for rg in ["central", "spring", "summer", "autumn", "winter", "lost", "sun", "moon"]:
            if rg in where.get(sp, {}):
                mid, lr = where[sp][rg]
                m = MAPS[mid]
                places.append({"isle_id": rg, "isle": list(REGION[rg]), "map": pair(m["name"], m.get("name_en")), "lv": "%d–%d" % (lr[0], lr[1])})
        guide.append({"id": sp, "no": len(guide) + 1, "name": pair(p["name"]), "element": list(ELEM[p["element"]]), "el": p["element"],
                      "role": ROLE.get(p.get("role", ""), "atk"), "rare": bool(p.get("rare")), "ride": bool(p.get("rideable")),
                      "stage": p["stage"], "evo": evo, "prime": prime, "skills": skills_of(p),
                      "from": pair(PETS[prev]["name"]) if prev and not PETS[prev].get("prime") else None,
                      "regions": sorted({MAPS[m]["region"] for m, _ in where.get(sp, {}).values()}),
                      "places": places, "pic": picture(sp), "isles": [p_["isle_id"] for p_ in places],
                      "starter": sp in STARTERS,
                      "fresh": list(REGION[FRESH[sp]]) if sp in FRESH else None,
                      "ambush": [[k, rg, list(REGION[rg])] for k, rg in hid.get(sp, [])]})
    data = {"counts": {"guide": len(guide), "hidden": hidden, "rare": sum(1 for g in guide if g["rare"]), "house": len(house) // 3},
            "spirits": guide, "house": house, "pages": pages}
    with open(os.path.join(ROOT, "spirits_data.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("spirits", len(guide), "hidden", hidden, "house", len(house))


if __name__ == "__main__":
    main()
