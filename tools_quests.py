#!/usr/bin/env python3
"""The quests page's data, taken from the game itself: every side request and class trial, who gives it, where
they stand, what it asks and what it gives, with the game's own pictures.

    python3 tools_quests.py /path/to/starbud      → quests_data.json, assets/quests/*.webp

Run it again whenever quests change in the game, then python3 build.py.
Names and texts are [zh, en] pairs (build.py adds ja, ko, zh-cn); the objective lines are written here in all four
languages ({"zh", "en", "ja", "ko"}), because the game's own lines carry a progress count the page does not want.
"""
import json
import os
import sys

GAME = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "starbud")
os.environ.setdefault("STARBUD_GAME", GAME)
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from site_terms import Site  # noqa: E402
from tools_items import icon  # noqa: E402


def load(name):
    with open(os.path.join(GAME, "data", name), encoding="utf-8") as f:
        return json.load(f)


EN = load("i18n_en.json")["exact"]
QUESTS = load("quests.json")
NPCS = {n["npc_id"]: n for n in load("npcs.json")}
MAPS = {m["id"]: m for m in load("maps.json")}
ENC = load("encounters.json")
ENC = ENC if isinstance(ENC, dict) else {x["id"]: x for x in ENC}
ITEMS = load("items.json")
ITEMS = {i["id"]: i for i in (ITEMS if isinstance(ITEMS, list) else ITEMS.values())}
CLASSES = {c["id"]: c for c in load("classes.json")}
BYID = {q["quest_id"]: q for q in QUESTS}
JA, KO = Site("ja"), Site("ko")

REGIONS = [("central", "中央島", "Central Isle"), ("spring", "春島", "Spring Isle"), ("summer", "夏島", "Summer Isle"),
           ("autumn", "秋島", "Autumn Isle"), ("winter", "冬島", "Winter Isle"), ("lost", "遺忘島", "Forgotten Isle"),
           ("sun", "旭日島", "Sun Isle"), ("moon", "皓月島", "Moon Isle")]
RNAME = {r[0]: (r[1], r[2]) for r in REGIONS}
PIC = os.path.join(ROOT, "assets", "quests")


def en(zh, given=""):
    return given or EN.get(zh, zh)


def four(zh, en_):
    """A name in the four languages the page writes itself."""
    return {"zh": zh, "en": en_, "ja": JA(zh, en_), "ko": KO(zh, en_)}


def map_name(mid):
    m = MAPS.get(mid, {})
    if not m:
        return None
    return four(m["name"], en(m["name"], m.get("name_en", "")))


def npc_name(nid):
    n = NPCS.get(nid, {})
    return four(n.get("name", nid), en(n.get("name", nid), n.get("name_en", "")))


def item_name(iid):
    it = ITEMS.get(iid, {})
    return four(it.get("name", iid), en(it.get("name", iid), it.get("name_en", "")))


def objective(o, trial):
    k = o["kind"]
    n = int(o.get("count", 1))
    mp = map_name(o.get("map", "")) if o.get("map") else None
    if k in ("win", "win_battles"):
        if mp:
            return {"zh": "在%s打贏 %d 場戰鬥" % (mp["zh"], n), "en": "Win %d battle%s in %s" % (n, "" if n == 1 else "s", mp["en"]),
                    "ja": "%sでバトルに%d回勝つ" % (mp["ja"], n), "ko": "%s에서 전투 %d번 승리" % (mp["ko"], n)}
        return {"zh": "打贏 %d 場戰鬥" % n, "en": "Win %d battle%s" % (n, "" if n == 1 else "s"), "ja": "バトルに%d回勝つ" % n, "ko": "전투 %d번 승리" % n}
    if k == "defeat":
        e = ENC.get(o["encounter"], {})
        if e.get("trial") or trial:
            return {"zh": "通過導師的驗收戰", "en": "Pass the mentor's test", "ja": "師匠の試験に合格する", "ko": "스승의 시험 통과"}
        b = four(e.get("boss_name", "首領"), e.get("boss_name_en", en(e.get("boss_name", "首領"))))
        m = map_name(e.get("map_id", "")) or four("", "")
        return {"zh": "擊敗%s（%s）" % (b["zh"], m["zh"]), "en": "Defeat %s (%s)" % (b["en"], m["en"]),
                "ja": "%sを倒す（%s）" % (b["ja"], m["ja"]), "ko": "%s 쓰러뜨리기 (%s)" % (b["ko"], m["ko"])}
    if k == "capture":
        return {"zh": "捕捉 %d 隻星靈" % n, "en": "Catch %d spirit%s" % (n, "" if n == 1 else "s"), "ja": "星霊を%d匹捕まえる" % n, "ko": "성령 %d마리 포획" % n}
    if k == "feed":
        return {"zh": "餵食星靈 %d 次" % n, "en": "Feed spirits %d time%s" % (n, "" if n == 1 else "s"), "ja": "星霊にエサを%d回あげる" % n, "ko": "성령에게 먹이 %d번 주기" % n}
    if k == "gather":
        rg = o.get("region", "")
        if rg in RNAME:
            r = four(*RNAME[rg])
            return {"zh": "在%s採集 %d 次" % (r["zh"], n), "en": "Gather %d time%s on the %s" % (n, "" if n == 1 else "s", r["en"]),
                    "ja": "%sで%d回採集する" % (r["ja"], n), "ko": "%s에서 채집 %d번" % (r["ko"], n)}
        return {"zh": "採集 %d 次" % n, "en": "Gather %d time%s" % (n, "" if n == 1 else "s"), "ja": "%d回採集する" % n, "ko": "채집 %d번" % n}
    if k == "cook":
        return {"zh": "製作料理 %d 道" % n, "en": "Cook %d dish%s" % (n, "" if n == 1 else "es"), "ja": "料理を%d品作る" % n, "ko": "요리 %d개 만들기" % n}
    if k == "craft":
        return {"zh": "製作物品 %d 件" % n, "en": "Craft %d item%s" % (n, "" if n == 1 else "s"), "ja": "アイテムを%d個作る" % n, "ko": "아이템 %d개 제작" % n}
    if k == "fish":
        return {"zh": "釣到 %d 條魚" % n, "en": "Catch %d fish" % n, "ja": "魚を%d匹釣る" % n, "ko": "물고기 %d마리 낚기" % n}
    if k == "evolve":
        return {"zh": "讓星靈進化 %d 次" % n, "en": "Evolve spirits %d time%s" % (n, "" if n == 1 else "s"), "ja": "星霊を%d回進化させる" % n, "ko": "성령 %d번 진화시키기" % n}
    if k == "reach_level":
        L = int(o["level"])
        return {"zh": "達到 Lv.%d" % L, "en": "Reach Lv.%d" % L, "ja": "Lv.%dに到達" % L, "ko": "Lv.%d 달성" % L}
    if k == "visit":
        m = mp or four("", "")
        return {"zh": "前往%s" % m["zh"], "en": "Go to %s" % m["en"], "ja": "%sへ行く" % m["ja"], "ko": "%s 방문" % m["ko"]}
    if k == "have":
        it = item_name(o["item"])
        return {"zh": "帶來%s ×%d" % (it["zh"], n), "en": "Bring %s ×%d" % (it["en"], n), "ja": "%sを%d個届ける" % (it["ja"], n), "ko": "%s %d개 가져오기" % (it["ko"], n)}
    if k == "dex":
        return {"zh": "見過 %d 種星靈" % n, "en": "See %d kinds of spirits" % n, "ja": "星霊を%d種類見つける" % n, "ko": "성령 %d종 발견" % n}
    if k == "talk":
        p = npc_name(o["npc"])
        return {"zh": "找%s談談" % p["zh"], "en": "Talk to %s" % p["en"], "ja": "%sと話す" % p["ja"], "ko": "%s와(과) 대화" % p["ko"]}
    raise SystemExit("objective kind not written for the page: %s" % k)


def picture(src, dst, width):
    from PIL import Image
    if not os.path.exists(src):
        return ""
    os.makedirs(PIC, exist_ok=True)
    im = Image.open(src).convert("RGBA")
    bb = im.getbbox()
    if bb:
        im = im.crop(bb)
    h = round(im.height * width / im.width)
    im.resize((width, h), Image.LANCZOS).save(os.path.join(PIC, dst), "WEBP", quality=84, method=6)
    return dst


def npc_pic(nid):
    return picture(os.path.join(GAME, "assets", "art", "npc_%s.png" % nid), "npc_%s.webp" % nid, 160)


def map_pic(mid):
    from PIL import Image
    src = os.path.join(GAME, "assets", "maps", "back", "%s.png" % mid)
    if not os.path.exists(src):
        return ""
    os.makedirs(PIC, exist_ok=True)
    im = Image.open(src).convert("RGB")
    w = 720
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(os.path.join(PIC, "map_%s.webp" % mid), "WEBP", quality=80, method=6)
    return "map_%s.webp" % mid


def home_map(mid):
    """An indoor room (dew_village_food) is shown under the town it belongs to."""
    if MAPS.get(mid, {}).get("kind") == "interior":
        for cand in sorted(MAPS, key=len, reverse=True):
            if mid.startswith(cand + "_") and MAPS[cand].get("kind") != "interior":
                return cand
    return mid


def quest(q):
    g = NPCS.get(q["giver_npc"], {})
    rq = q.get("requires", {})
    after = None
    if rq.get("quest") and rq["quest"] in BYID:
        pq = BYID[rq["quest"]]
        after = [pq["name"], en(pq["name"], pq.get("name_en", ""))]
    items = []
    for iid, qty in q["rewards"].get("items", []):
        it = ITEMS.get(iid, {})
        items.append({"icon": icon(iid), "name": [it.get("name", iid), en(it.get("name", iid), it.get("name_en", ""))], "qty": int(qty)})
    out = {
        "id": q["quest_id"],
        "name": [q["name"], q.get("name_en", en(q["name"]))],
        "intro": [" ".join(q.get("intro", [])), " ".join(q.get("intro_en", []))],
        "giver": {"id": q["giver_npc"], "pic": npc_pic(q["giver_npc"]), "name": [g.get("name", q["giver_npc"]), en(g.get("name", ""), g.get("name_en", ""))]},
        "level": int(rq.get("level", 1)),
        "after": after,
        "again": int(rq.get("cycle", 1)) > 1,
        "objectives": [objective(o, q["type"] == "trial") for o in q["objectives"]],
        "gold": int(q["rewards"].get("gold", 0)),
        "xp": int(q["rewards"].get("xp", 0)),
        "items": items,
    }
    if q.get("turn_in") and q["turn_in"] != q["giver_npc"]:
        t = NPCS.get(q["turn_in"], {})
        out["turn_in"] = [t.get("name", q["turn_in"]), en(t.get("name", ""), t.get("name_en", ""))]
    return out


def main():
    side = [q for q in QUESTS if q["type"] == "side"]
    regions = []
    for rid, rzh, ren in REGIONS:
        maps = {}
        for q in side:
            g = NPCS.get(q["giver_npc"], {})
            if g.get("region") != rid:
                continue
            maps.setdefault(home_map(g.get("map", "")), []).append(q)
        if not maps:
            continue
        groups = []
        for mid, qs in maps.items():
            qs.sort(key=lambda x: (int(x["requires"].get("cycle", 1)), int(x["requires"].get("level", 1)), x["quest_id"]))
            m = MAPS.get(mid, {})
            groups.append({"map": mid, "pic": map_pic(mid), "name": [m.get("name", mid), en(m.get("name", mid), m.get("name_en", ""))],
                           "quests": [quest(x) for x in qs], "lv": min(int(x["requires"].get("level", 1)) for x in qs)})
        groups.sort(key=lambda g: (g["lv"], g["map"]))
        regions.append({"id": rid, "name": [rzh, ren], "groups": groups})
    trials = []
    order = ["swordsman", "knight", "archer", "mage", "priest", "monk", "tamer", "artisan"]
    for cid in order:
        qs = sorted([q for q in QUESTS if q["type"] == "trial" and q.get("class_id") == cid], key=lambda x: int(x["requires"].get("level", 1)))
        if not qs:
            continue
        c = CLASSES.get(cid, {})
        g = NPCS.get(qs[0]["giver_npc"], {})
        trials.append({"class": cid, "name": [c.get("name", cid), en(c.get("name", cid), c.get("name_en", ""))],
                       "where": [MAPS.get(g.get("map", ""), {}).get("name", ""), en(MAPS.get(g.get("map", ""), {}).get("name", ""))],
                       "quests": [quest(x) for x in qs]})
    counts = {"side": len([q for q in side if int(q["requires"].get("cycle", 1)) == 1]), "again": len([q for q in side if int(q["requires"].get("cycle", 1)) > 1]),
              "trial": len([q for q in QUESTS if q["type"] == "trial"])}
    with open(os.path.join(ROOT, "quests_data.json"), "w", encoding="utf-8") as f:
        json.dump({"counts": counts, "regions": regions, "trials": trials}, f, ensure_ascii=False, indent=1)
    print("quests_data.json:", counts, "regions", len(regions), "trial classes", len(trials))


if __name__ == "__main__":
    main()
