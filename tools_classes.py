#!/usr/bin/env python3
"""The classes page's data, taken from the game itself, so the site says what the game does.

    python3 tools_classes.py /path/to/starbud      → classes_data.json and assets/classes/*.png

Reads data/classes.json, skills.json, quests.json (the class trials), npcs.json (the mentors), maps.json and
data/i18n_en.json (English names) from the game, and the class pictures assets/art/hero_<class>_<m|f>.png.
Run it again whenever classes or skills change in the game, then python3 build.py.
"""
import json
import os
import re
import sys

from PIL import Image

GAME = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "starbud")
ROOT = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(GAME, "data", name), encoding="utf-8") as f:
        return json.load(f)


EN = load("i18n_en.json")["exact"]
ORDER = ["swordsman", "knight", "archer", "mage", "priest", "tamer", "monk", "artisan"]
ROLE = {"swordsman": ("連擊／反擊", "Combos and counters"), "knight": ("堡壘／護衛", "Wall and guard"),
        "archer": ("狙擊／多重射擊", "Sniping and volleys"), "mage": ("元素爆發／控制", "Elements and control"),
        "priest": ("治療／祝福", "Healing and blessings"), "tamer": ("捕捉培育／戰鬥共鳴", "Catching and fighting with spirits"),
        "monk": ("爆發／破防", "Bursts and guard breaks"), "artisan": ("爆破／支援", "Bombs and support")}
BLURB = {"swordsman": "近戰連擊與反擊，攻守平衡。", "knight": "盾牌與嘲諷，保護隊友。", "archer": "遠距離狙擊，速度快、會心高。",
         "mage": "元素魔法，擅長打弱點和範圍攻擊。", "priest": "治療與祝福，隊伍的支柱。", "tamer": "與星靈並肩作戰，捕捉更容易。",
         "monk": "拳腳連打，越打越強。", "artisan": "機關與道具，削弱敵人、強化隊友。"}
BLURB_EN = {"swordsman": "Melee combos and counters, balanced in attack and defence.", "knight": "Shields and taunts that keep the party safe.",
            "archer": "Long-range shots, fast and with a high critical rate.", "mage": "Elemental magic that hits weak points and whole groups.",
            "priest": "Healing and blessings: the party's backbone.", "tamer": "Fights side by side with spirits, and catches them more easily.",
            "monk": "Rapid punches and kicks that hit harder as the fight goes on.", "artisan": "Gadgets and devices that weaken foes and strengthen friends."}
WEAPON = {"sword": ("劍", "Sword"), "lance": ("長槍", "Lance"), "bow": ("弓", "Bow"), "wand": ("魔杖", "Wand"), "staff": ("法杖", "Staff"),
          "whistle": ("哨笛", "Whistle"), "fist": ("拳套", "Gauntlets"), "wrench": ("扳手", "Wrench")}
STAT = {"str": ("力量", "STR"), "agi": ("敏捷", "AGI"), "dex": ("靈巧", "DEX"), "int": ("智力", "INT"), "spr": ("精神", "SPR"), "vit": ("體力", "VIT")}
STATUS = {"poison": ("中毒", "Poison"), "burn": ("燃燒", "Burn"), "freeze": ("冰凍", "Freeze"), "stun": ("暈眩", "Stun"), "silence": ("沉默", "Silence"),
          "slow": ("緩速", "Slow"), "armor_break": ("破甲", "Armor Break"), "shield": ("護盾", "Shield"), "taunt": ("嘲諷", "Taunt"),
          "regen": ("再生", "Regen"), "sleep": ("睡眠", "Sleep"), "soothe": ("安撫", "Soothe"), "bind": ("束縛", "Bind"), "immune": ("免疫", "Immune"),
          "atk_up": ("攻擊提升", "Attack Up"), "def_up": ("防禦提升", "Defence Up"), "haste": ("加速", "Haste"), "weaken": ("弱化", "Weaken")}
ELEMENT = {"fire": ("火", "fire"), "water": ("水", "water"), "wood": ("木", "wood"), "earth": ("土", "earth"), "metal": ("金", "metal"),
           "light": ("光", "light"), "dark": ("暗", "dark")}
TARGET = {"enemy": ("單體敵人", "One foe"), "enemy_all": ("全體敵人", "All foes"), "ally": ("單體隊友", "One ally"),
          "ally_all": ("全體隊友", "All allies"), "self": ("自己", "Self")}


def effect(sk, en):
    out = []
    kind, pw, hits = sk["kind"], sk.get("power_bp", 10000) / 100, sk.get("hits", 1)
    el = ELEMENT.get(sk.get("element", ""))
    if kind in ("phys", "mag"):
        if en:
            s = "%s damage %g%%%s" % ("Physical" if kind == "phys" else "Magic", pw, " ×%d" % hits if hits > 1 else "")
            s += " (%s)" % el[1] if el else ""
        else:
            s = "%s傷害 %g%%%s" % ("物理" if kind == "phys" else "魔法", pw, "×%d" % hits if hits > 1 else "")
            s += "（%s）" % el[0] if el else ""
        out.append(s)
    elif kind == "heal":
        out.append(("Heals %g%%" if en else "回復 %g%%") % pw)
    elif kind == "revive":
        out.append(("Revives a fallen ally (%g%% HP)" if en else "復活倒下的隊友（回復 %g%%）") % pw)
    for e in sk.get("effects", []):
        if e.get("type") == "cleanse":
            out.append("Cures ailments" if en else "解除異常")
            continue
        name = STATUS[e["status"]][1 if en else 0]
        turns, chance = e.get("turns", 1), e.get("chance_bp", 10000)
        if e["status"] == "shield" and e.get("power_bp"):
            s = ("Shield %d turns (strength = %g%% of Magic)" if en else "護盾 %d 回合（強度＝魔攻 %g%%）") % (turns, e["power_bp"] / 100)
        else:
            s = ("%s %d turn%s" % (name, turns, "s" if turns > 1 else "")) if en else "%s %d 回合" % (name, turns)
        if chance < 10000:
            s += " (%d%%)" % (chance // 100) if en else "（%d%%）" % (chance // 100)
        out.append(s)
    if sk.get("priority", 0) > 0:
        out.append("goes first" if en else "先手")
    return (", " if en else "、").join(out)


def main():
    classes = {c["id"]: c for c in load("classes.json")}
    skills = load("skills.json")
    quests = {q["quest_id"]: q for q in load("quests.json")}
    maps = {m["id"]: m for m in load("maps.json")}
    mentors = {n["class_id"]: n for n in load("npcs.json") if n.get("role") == "mentor"}
    os.makedirs(os.path.join(ROOT, "assets", "classes"), exist_ok=True)
    out = []
    for i, cid in enumerate(ORDER):
        c = classes[cid]
        growth = sorted(c["growth_x100"].items(), key=lambda kv: -kv[1])
        ranks = []
        for lv in (30, 60, 100):
            q = quests["trial_%s_%d" % (cid, lv)]
            zh = re.search(r"你是(.+?)[。！]", q.get("done", "")).group(1)
            en = re.search(r"you are an? (.+?)[.!]", q.get("done_en", "")).group(1)
            ranks.append({"lv": lv, "title": [zh, en], "trial": [q["name"].split("：", 1)[1], q.get("name_en", "").split(": ", 1)[-1]]})
        m = mentors[cid]
        mp = maps.get(m["map"], {})
        rows = []
        base = [next(s for s in skills if s["id"] == sid) for sid in c["skills"]]
        extra = sorted([s for s in skills if s.get("class_id") == cid and s.get("unlock_level")], key=lambda s: s["unlock_level"])
        for bi, s in enumerate(base + extra):
            lv = s.get("unlock_level")
            first = ["一開始", "From the start"] if bi < 2 else ["Lv.5（轉職試煉）", "Lv.5 (class trial)"]      # game v55: 2, then 2 more
            stage = first if not lv else (["Lv.%d（專精）" % lv, "Lv.%d (specialist)" % lv] if s.get("rank") == 2 else ["Lv.%d（高階）" % lv, "Lv.%d (advanced)" % lv])
            rows.append({"stage": stage, "tier": 1 if not lv else int(s.get("rank", 2)), "name": [s["name"], s.get("name_en", s["name"])],
                         "mp": s["mp_cost"], "target": list(TARGET[s["target"]]), "effect": [effect(s, False), effect(s, True)]})
        g = "m" if i % 2 == 0 else "f"
        Image.open(os.path.join(GAME, "assets", "art", "hero_%s_%s.png" % (cid, g))).convert("RGBA").resize((240, 240), Image.LANCZOS) \
            .save(os.path.join(ROOT, "assets", "classes", "%s.png" % cid), optimize=True)
        out.append({"id": cid, "name": [c["name"], c["name_en"]], "role": list(ROLE[cid]), "blurb": [BLURB[cid], BLURB_EN[cid]],
                    "weapon": list(WEAPON[c["weapon"]]), "growth": [[STAT[k][0] for k, _ in growth[:3]], [STAT[k][1] for k, _ in growth[:3]]],
                    "catch_bonus": int(c.get("catch_bonus_bp", 0)) // 100,
                    "mentor": {"name": [m["name"], EN.get(m["name"], m["name"])], "title": [m["title"], EN.get(m["title"], m["title"])],
                               "line": [m["lines"][0], EN.get(m["lines"][0], "")], "place": [mp.get("name", ""), EN.get(mp.get("name", ""), "")]},
                    "ranks": ranks, "skills": rows})
    with open(os.path.join(ROOT, "classes_data.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(len(out), "classes,", sum(len(c["skills"]) for c in out), "skills")


if __name__ == "__main__":
    main()
