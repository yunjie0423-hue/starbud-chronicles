#!/usr/bin/env python3
"""The items page's data, taken from the game itself, so the site says what the game does.

    python3 tools_items.py /path/to/starbud      → items_data.json

Reads data/items.json, skills.json, pets.json, recipes.json and i18n_en.json (English names) from the game.
Run it again whenever items change in the game, then python3 build.py.
"""
import json
import os
import sys
from collections import Counter

GAME = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "starbud")
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from tools_classes import effect, STATUS  # noqa: E402  (the same skill wording as the classes page)


def load(name):
    with open(os.path.join(GAME, "data", name), encoding="utf-8") as f:
        return json.load(f)


EN = load("i18n_en.json")["exact"]
ITEMS = load("items.json")
SKILLS = {s["id"]: s for s in load("skills.json")}
PETS = {p["species_id"]: p for p in load("pets.json")}
REGION = {"central": ("中央島", "Central Isle"), "spring": ("春島", "Spring Isle"), "summer": ("夏島", "Summer Isle"),
          "autumn": ("秋島", "Autumn Isle"), "winter": ("冬島", "Winter Isle"), "lost": ("遺忘島", "Forgotten Isle"),
          "sun": ("旭日島", "Sunrise Isle"), "moon": ("皓月島", "Bright Moon Isle")}
SOURCE = {"shop": ("商店", "Shops"), "craft": ("製作", "Crafting"), "loot": ("戰鬥掉落", "Battle drops"), "quest": ("任務", "Quests"),
          "chest": ("寶箱", "Chests"), "gather": ("採集", "Gathering"), "tower": ("試煉塔", "Trial Tower"), "mentor": ("導師", "Mentors"),
          "collection": ("收集冊", "Collection book"), "trial": ("轉職試煉", "Class trials"), "book": ("物語之書", "Book of Tales"),
          "guide_points": ("引導者點數", "Guide points"), "hidden": ("隱藏任務", "Hidden quests"), "festival": ("祭典", "Festival"),
          "photo": ("拍照", "Photos")}
BUFF = {"atk": ("攻擊", "Attack"), "def": ("防禦", "Defence"), "matk": ("魔攻", "Magic"), "mdef": ("魔防", "Magic Defence"),
        "spd": ("速度", "Speed"), "hp": ("最大 HP", "Max HP"), "xp": ("得到的經驗", "Experience"), "gold": ("得到的金幣", "Gold"),
        "catch": ("捕捉率", "Catch rate"), "bond": ("親密度", "Bond")}
ELEM = {"wood": ("木", "Wood"), "water": ("水", "Water"), "fire": ("火", "Fire"), "earth": ("土", "Earth"), "metal": ("金", "Metal"),
        "light": ("光", "Light"), "dark": ("暗", "Dark")}


NAME_EN = {"星靈球": "Spirit Ball"}        # the i18n table has the plural (the shop's heading)


def en(zh):
    return NAME_EN.get(zh) or EN.get(zh, zh)


# v118 (a friend: 「官網心得書標記商店，但商店好像沒賣，技能書完全沒備註」「官網那邊備註那圖，商人好了」): where only a
# few merchants sell a thing, name them and where they stand instead of just 「商店」
_MAPS = {m["id"]: m for m in load("maps.json")}
SELLERS = {}                                      # shop id -> [(name, place)]
for _n in load("npcs.json"):
    if _n.get("shop_id") and _n.get("map"):
        SELLERS.setdefault(_n["shop_id"], []).append((_n["name"], _MAPS.get(_n["map"], {}).get("name", "")))
NAMED_UP_TO = 3                                   # more merchants than this: "Shops" says enough


def _shop_words(it):
    who = []
    for s in it.get("sources", []):
        if s.startswith("shop:"):
            for w in SELLERS.get(s.split(":", 1)[1], []):
                if w not in who:
                    who.append(w)
    if not who or len(who) > NAMED_UP_TO:
        return SOURCE["shop"]
    return ("、".join("%s（%s）" % (n, p) for n, p in who), ", ".join("%s (%s)" % (en(n), en(p)) for n, p in who))


def sources(it):
    kinds = []
    for s in it.get("sources", []):
        k = s.split(":")[0]
        if k in SOURCE and k not in kinds:
            kinds.append(k)
    order = list(SOURCE)
    kinds.sort(key=order.index)
    words = [_shop_words(it) if k == "shop" else SOURCE[k] for k in kinds]
    return ["、".join(w[0] for w in words), ", ".join(w[1] for w in words)]


def x(bp):
    return ("×%.1f" % (bp / 10000)).replace(".0", "")


def potion(it):
    zh, e = [], []
    if it.get("heal_hp"):
        zh.append("HP 回復 %d" % it["heal_hp"])
        e.append("Restores %d HP" % it["heal_hp"])
    if it.get("heal_mp"):
        zh.append("MP 回復 %d" % it["heal_mp"])
        e.append("Restores %d MP" % it["heal_mp"])
    if it.get("revive_pct"):
        zh.append("讓倒下的夥伴站起來（HP %d%%）" % it["revive_pct"])
        e.append("Revives a fallen ally (%d%% HP)" % it["revive_pct"])
    cure = it.get("cure", [])
    if cure:
        if len(cure) >= 8:
            zh.append("治好所有異常狀態")
            e.append("Cures every ailment")
        else:
            zh.append("治好" + "、".join(STATUS[c][0] for c in cure))
            e.append("Cures " + ", ".join(STATUS[c][1] for c in cure))
    return ["，".join(zh), "; ".join(e)]


BALL_NOTE = {
    "element": ("對%s屬性的星靈 %s", "%s against %s spirits"),
    "time": ("在夜晚 %s（皓月島整天都算夜晚）", "%s at night (all day on the Bright Moon Isle)"),
    "round": ("戰鬥的第 1 回合丟出 %s", "%s when thrown in the first round"),
    "bond": ("你在場上的星靈親密度達到 500 以上（最高 1000）時 %s", "%s when one of your spirits in the battle has a bond of 500 or more (out of 1000)"),
}


def ball(it):
    sp = it.get("special", "")
    if not sp:
        return ["—", "—"]
    k, _, v = sp.partition(":")
    mul = x(it["special_bp"])
    zh, e = BALL_NOTE[k]
    if k == "element":
        return [zh % (ELEM[v][0], mul), e % (mul, ELEM[v][1])]
    return [zh % mul, e % mul]


ICON_DIR = os.path.join(ROOT, "assets", "items")


def icon(item_id):
    """The game's own icon, 64 px, for the page."""
    from PIL import Image
    src = os.path.join(GAME, "assets", "art", "items", "%s.png" % item_id)
    if not os.path.exists(src):
        return ""
    os.makedirs(ICON_DIR, exist_ok=True)
    dst = os.path.join(ICON_DIR, "%s.webp" % item_id)
    Image.open(src).convert("RGBA").resize((64, 64), Image.LANCZOS).save(dst, "WEBP", quality=88, method=6)
    return item_id


def main():
    by = {}
    for it in ITEMS:
        if "@" in it["id"]:
            continue
        by.setdefault(it["kind"], []).append(it)
    out = {"counts": {k: len(v) for k, v in by.items()}}
    out["potions"] = [{"icon": icon(i["id"]), "name": [i["name"], en(i["name"])], "effect": potion(i), "price": i["price"], "special": bool(i.get("specialty")),
                       "region": list(REGION[i["region"]]), "from": sources(i)} for i in by["potion"]]
    out["balls"] = [{"icon": icon(i["id"]), "name": [i["name"], en(i["name"])], "rate": x(i["ball_bp"]), "special": ball(i), "price": i["price"], "from": sources(i)}
                    for i in by["ball"]]
    fams = {}
    for p in PETS.values():
        fams.setdefault(p.get("lineage_id", p["species_id"][:5]), p["name"]) if p.get("stage", 1) == 1 else None
    snacks = []
    for i in sorted(by["food"], key=lambda i: i["bond"]):
        fav = i.get("favourite", "")
        fz = PETS.get(fav + "_a", {}).get("name", "") if fav else ""
        snacks.append({"icon": icon(i["id"]), "name": [i["name"], en(i["name"])], "bond": i["bond"], "fav": [fz + "系列" if fz else "—", (en(fz) + " line") if fz else "—"],
                       "price": i["price"], "from": sources(i)})
    out["snacks"] = snacks
    dishes = {}
    for i in by["dish"]:
        b = BUFF[i["buff"]]
        dishes.setdefault(i["region"], []).append({"icon": icon(i["id"]), "name": [i["name"], en(i["name"])],
                                                  "effect": ["%s +%d%%" % (b[0], i["buff_pct"]), "%s +%d%%" % (b[1], i["buff_pct"])],
                                                  "battles": i["battles"], "price": i["price"], "from": sources(i)})
    out["dishes"] = [{"region": list(REGION[r]), "rows": rows} for r, rows in dishes.items()]
    books = []
    for i in by["skill_book"]:
        s = SKILLS.get(i.get("teaches", ""))
        if not s:
            continue
        el = ELEM.get(s.get("element", ""), ("無", "None"))
        books.append({"icon": icon(i["id"]), "name": [s["name"], s.get("name_en", s["name"])], "element": list(el), "el": s.get("element", "") or "none", "mp": s["mp_cost"],
                      "effect": [effect(s, False), effect(s, True)], "price": i["price"], "from": sources(i)})
    EL_ORDER = ["fire", "water", "wood", "earth", "metal", "light", "dark", "none"]      # by element, then by price
    books.sort(key=lambda b: (EL_ORDER.index(b["el"]) if b["el"] in EL_ORDER else 99, b["price"], b["name"][1]))
    out["books"] = books
    PASSIVE = {"atk": ("攻擊 +%d%%", "Attack +%d%%"), "def": ("防禦 +%d%%", "Defence +%d%%"), "spd": ("速度 +%d%%", "Speed +%d%%"),
               "matk": ("魔攻 +%d%%", "Magic +%d%%"), "mdef": ("魔防 +%d%%", "Magic Defence +%d%%"), "hp": ("最大 HP +%d%%", "Max HP +%d%%"),
               "mp": ("最大 MP +%d%%", "Max MP +%d%%"), "catch": ("捕捉率 +%d 個百分點", "Catch rate +%d points"),
               "hit": ("命中率 +%d 個百分點", "Hit rate +%d points"), "crit": ("暴擊率 +%d 個百分點", "Critical rate +%d points"),
               "gold": ("戰鬥得到的金幣 +%d%%", "Gold from battles +%d%%"), "gather": ("採集時多拿一份的機率 +%d%%", "Chance of an extra find when gathering +%d%%"),
               "craft_xp": ("製作經驗 +%d%%", "Crafting experience +%d%%"), "dish": ("料理效果多持續 %d 場戰鬥", "Dishes last %d more battles"),
               "bond": ("親密度增加 +%d%%", "Bond gained +%d%%")}
    import re as _re
    life = open(os.path.join(GAME, "src", "core", "life", "life.gd"), encoding="utf-8").read()
    table = dict((m.group(1), (m.group(2), int(m.group(3)))) for m in _re.finditer(r'"([^"]+)": \["(\w+)", (\d+)\]', life.split("const PASSIVES", 1)[1].split("\n\n", 1)[0]))
    out["insights"] = []
    for i in by["skill_book"]:
        if "passive" not in i:
            continue
        key, val = table[i["passive"]]
        out["insights"].append({"icon": icon(i["id"]), "name": [i["name"].split("：", 1)[-1], en(i["name"]).split(": ", 1)[-1]],
                                "effect": [PASSIVE[key][0] % val, PASSIVE[key][1] % val], "price": i["price"], "from": sources(i)})
    out["scrolls"] = [{"icon": icon(i["id"]), "name": [i["name"], en(i["name"])], "desc": [i["desc"], i["desc_en"]], "price": i["price"]} for i in by["scroll"]]
    out["mat_types"] = dict(Counter(i["mat_type"] for i in by["material"]))
    out["pet_slots"] = dict(Counter(i["slot"] for i in by["pet_gear"]))
    out["cos_slots"] = dict(Counter(i["cos_slot"] for i in by["cosmetic"]))
    out["collect_sets"] = dict(Counter(i["set"] for i in by["collectible"]))
    # a few pictures for the sections told in words
    def pick(kind, n, key=None):
        rows = [i for i in by[kind] if not i.get("bound")]
        if key:
            seen, outp = set(), []
            for i in rows:
                if i.get(key) not in seen:
                    seen.add(i.get(key))
                    outp.append(i)
            rows = outp
        return [{"icon": icon(i["id"]), "name": [i["name"], en(i["name"])]} for i in rows[:n]]
    tier6 = lambda kind: [i for i in by[kind] if i["id"].endswith("_6")]
    out["gear_pics"] = [{"icon": icon(i["id"]), "name": [i["name"], en(i["name"])]} for i in (tier6("weapon")[:4] + tier6("armor")[:2] + by["accessory"][4:6])]
    out["life_pics"] = pick("material", 6, "mat_type") + pick("pet_gear", 2, "slot") + pick("furniture", 2) + pick("cosmetic", 2, "cos_slot")
    with open(os.path.join(ROOT, "items_data.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print({k: len(v) if isinstance(v, list) else v for k, v in out.items() if k != "counts"}, out["counts"])


if __name__ == "__main__":
    main()
