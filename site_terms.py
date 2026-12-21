"""Japanese and Korean for the site's class and item data (classes_data.json, items_data.json).

Order: the site's own glossary below, then the game's tables (l10n_port.Table, through the game's English of the
Chinese text when there is one), then the effect lines put together piece by piece. Whatever is still English is
left as it is and reported by check().
"""
import json
import os
import re

from l10n_port import Table, misses, GAME

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- words the game tables do not have in this form
G = {
    "ja": {
        "STR": "力", "AGI": "素早さ", "VIT": "体力", "INT": "魔力", "DEX": "器用さ", "SPR": "精神",
        "Sword": "剣", "Bow": "弓", "Staff": "杖", "Wand": "ワンド", "Lance": "槍", "Gauntlets": "ガントレット", "Whistle": "笛", "Wrench": "レンチ",
        "Self": "自分", "One foe": "敵1体", "All foes": "敵全体", "One ally": "味方1人", "All allies": "味方全体", "From the start": "最初から",
        "Shops": "お店", "Crafting": "製作", "Battle drops": "戦闘ドロップ", "Quests": "クエスト", "Chests": "宝箱",
        "Spirit Ball": "星霊ボール", "Sunrise Isle": "旭日島", "Bright Moon Isle": "皓月島",
        "Combos and counters": "連撃とカウンター", "Wall and guard": "壁と守り", "Sniping and volleys": "狙撃と連射",
        "Elements and control": "属性と妨害", "Healing and blessings": "回復と祝福", "Catching and fighting with spirits": "星霊の捕獲と共闘",
        "Bursts and guard breaks": "連打とガード崩し", "Bombs and support": "爆弾と支援",
        "Melee combos and counters, balanced in attack and defence.": "近接の連撃とカウンター。攻守のバランスがいい。",
        "Shields and taunts that keep the party safe.": "シールドと挑発でパーティーを守る。",
        "Long-range shots, fast and with a high critical rate.": "遠距離から素早く撃つ。会心率が高い。",
        "Elemental magic that hits weak points and whole groups.": "弱点や敵全体を突く属性魔法。",
        "Healing and blessings: the party's backbone.": "回復と祝福で支える、パーティーの要。",
        "Fights side by side with spirits, and catches them more easily.": "星霊と肩を並べて戦い、捕まえるのも得意。",
        "Rapid punches and kicks that hit harder as the fight goes on.": "戦うほど重くなる、すばやい拳と蹴り。",
        "Gadgets and devices that weaken foes and strengthen friends.": "道具と装置で敵を弱め、味方を強くする。",
        "Royal Sword Saint": "王家の剣聖", "Holy Guardian": "聖なる守護者", "Phantom Marksman": "幻影の射手", "Elemental Sage": "属性の賢者",
        "Starlight Priest": "星光の司祭", "Spirit Summoner": "星霊召喚士", "Azure Dragon Fist": "蒼龍の拳", "Arcane Machinist": "秘術の機工士",
        "Duel at the Dojo": "道場の決闘", "Reforging the Broken Blade": "折れた剣を打ち直す", "A Bout with Glan": "グランとの手合わせ",
        "The Mock Siege": "模擬攻城戦", "Caravan Escort": "隊商の護衛", "All Out Against Rasa": "ラサと全力勝負",
        "Night Hunt in the Maples": "楓林の夜狩り", "Shooting Down a Star": "星を射落とす", "Tracking the Poachers": "密猟者を追え",
        "The Four Element Books": "四元素の書", "Sealing the Astral Rift": "星界の裂け目を封じる", "The Riddle of the Sealed Stacks": "封印書庫の謎",
        "Lighting the Lighthouse": "灯台に灯をともす", "Treating the Crystal Sickness": "黒晶病の治療", "Blessing of the Seasons": "四季の祝福",
        "Trust of the Snow Wolves": "雪狼の信頼", "The Herd Strikes Together": "群れで一斉に", "The Snowmoon Watch": "雪月の見張り",
        "Meditation by the Lava": "溶岩のそばで瞑想", "Ten in the Ring": "リングで十人抜き", "Exposing the Trafficker": "密売人をあばく",
        "Fixing the Pump": "ポンプの修理", "Restoring the Arcane Furnace": "秘術炉の修復", "An Invention of Your Own": "自分だけの発明",
        "Cures ailments": "状態異常を治す", "Cures every ailment": "すべての状態異常を治す", "goes first": "先制",
        "Dishes last 3 more battles": "料理の効果が3戦長く続く",
        "×2 at night (all day on the Bright Moon Isle)": "夜は×2（皓月島では一日中）",
        "×2 when one of your spirits in the battle has a bond of 500 or more (out of 1000)": "戦闘中の星霊のなつき度が500以上（1000中）なら×2",
        "×2 when thrown in the first round": "1ターン目に投げると×2",
    },
    "ko": {
        "STR": "힘", "AGI": "민첩", "VIT": "체력", "INT": "지능", "DEX": "손재주", "SPR": "정신",
        "Sword": "검", "Bow": "활", "Staff": "지팡이", "Wand": "완드", "Lance": "창", "Gauntlets": "건틀릿", "Whistle": "호루라기", "Wrench": "렌치",
        "Self": "자신", "One foe": "적 하나", "All foes": "적 전체", "One ally": "아군 하나", "All allies": "아군 전체", "From the start": "처음부터",
        "Shops": "상점", "Crafting": "제작", "Battle drops": "전투 드롭", "Quests": "퀘스트", "Chests": "보물상자",
        "Spirit Ball": "성령 볼", "Sunrise Isle": "욱일섬", "Bright Moon Isle": "호월섬",
        "Combos and counters": "연타와 반격", "Wall and guard": "벽과 방어", "Sniping and volleys": "저격과 연사",
        "Elements and control": "속성과 방해", "Healing and blessings": "회복과 축복", "Catching and fighting with spirits": "성령 포획과 함께 싸우기",
        "Bursts and guard breaks": "연타와 방어 깨기", "Bombs and support": "폭탄과 지원",
        "Melee combos and counters, balanced in attack and defence.": "근접 연타와 반격. 공격과 방어의 균형이 좋습니다.",
        "Shields and taunts that keep the party safe.": "보호막과 도발로 파티를 지킵니다.",
        "Long-range shots, fast and with a high critical rate.": "멀리서 빠르게 쏘고, 치명타율이 높습니다.",
        "Elemental magic that hits weak points and whole groups.": "약점과 적 전체를 노리는 속성 마법.",
        "Healing and blessings: the party's backbone.": "회복과 축복으로 받치는 파티의 기둥.",
        "Fights side by side with spirits, and catches them more easily.": "성령과 나란히 싸우고, 포획도 더 쉽게 합니다.",
        "Rapid punches and kicks that hit harder as the fight goes on.": "싸울수록 강해지는 빠른 주먹과 발차기.",
        "Gadgets and devices that weaken foes and strengthen friends.": "도구와 장치로 적을 약하게, 아군을 강하게.",
        "Royal Sword Saint": "왕실 검성", "Holy Guardian": "성스러운 수호자", "Phantom Marksman": "환영의 사수", "Elemental Sage": "속성의 현자",
        "Starlight Priest": "별빛 사제", "Spirit Summoner": "성령 소환사", "Azure Dragon Fist": "청룡권", "Arcane Machinist": "비술 기공사",
        "Duel at the Dojo": "도장 결투", "Reforging the Broken Blade": "부러진 검 다시 벼리기", "A Bout with Glan": "그랜과의 겨루기",
        "The Mock Siege": "모의 공성전", "Caravan Escort": "상단 호위", "All Out Against Rasa": "라사와 전력 승부",
        "Night Hunt in the Maples": "단풍숲 밤사냥", "Shooting Down a Star": "별을 쏘아 떨어뜨리기", "Tracking the Poachers": "밀렵꾼 추적",
        "The Four Element Books": "사원소의 책", "Sealing the Astral Rift": "성계의 균열 봉인", "The Riddle of the Sealed Stacks": "봉인 서고의 수수께끼",
        "Lighting the Lighthouse": "등대에 불 밝히기", "Treating the Crystal Sickness": "흑정병 치료", "Blessing of the Seasons": "사계의 축복",
        "Trust of the Snow Wolves": "설랑의 신뢰", "The Herd Strikes Together": "무리가 함께 친다", "The Snowmoon Watch": "설월 파수",
        "Meditation by the Lava": "용암 곁 명상", "Ten in the Ring": "링 위의 10연승", "Exposing the Trafficker": "밀매꾼 폭로",
        "Fixing the Pump": "펌프 수리", "Restoring the Arcane Furnace": "비술로 복구", "An Invention of Your Own": "나만의 발명",
        "Cures ailments": "상태 이상 회복", "Cures every ailment": "모든 상태 이상 회복", "goes first": "선공",
        "Dishes last 3 more battles": "요리 효과가 3전투 더 지속",
        "×2 at night (all day on the Bright Moon Isle)": "밤에 ×2 (호월섬에서는 하루 종일)",
        "×2 when one of your spirits in the battle has a bond of 500 or more (out of 1000)": "전투 중인 성령의 친밀도가 500 이상(1000 중)이면 ×2",
        "×2 when thrown in the first round": "첫 턴에 던지면 ×2",
    },
}
G["ko"]["Restoring the Arcane Furnace"] = "비술 용광로 복구"

STATUS = ["Attack Up", "Defence Up", "Armor Break", "Poison", "Burn", "Freeze", "Stun", "Sleep", "Silence", "Slow", "Haste",
          "Weaken", "Shield", "Taunt", "Immune", "Soothe", "Bind", "Regen"]
ST = {"ja": {"Attack Up": "攻撃アップ", "Defence Up": "防御アップ"}, "ko": {"Attack Up": "공격 상승", "Defence Up": "방어 상승"}}
ELEM = {"ja": {"light": "光", "wood": "木", "fire": "火", "water": "水", "earth": "土", "dark": "闇"},
        "ko": {"light": "빛", "wood": "나무", "fire": "불", "water": "물", "earth": "땅", "dark": "어둠"}}
STAT = {  # "<name> +N%" / "<name> +N points"
    "ja": {"Experience": "経験値", "Magic Defence": "魔法防御", "Max MP": "最大MP", "Gold from battles": "戦闘で得るゴールド",
           "Critical rate": "会心率", "Hit rate": "命中率", "Catch rate": "捕獲率", "Bond gained": "なつき度の上がり方",
           "Crafting experience": "製作の経験値", "Chance of an extra find when gathering": "採集でおまけが見つかる確率"},
    "ko": {"Experience": "경험치", "Magic Defence": "마법 방어", "Max MP": "최대 MP", "Gold from battles": "전투 골드",
           "Critical rate": "치명타율", "Hit rate": "명중률", "Catch rate": "포획률", "Bond gained": "친밀도 상승량",
           "Crafting experience": "제작 경험치", "Chance of an extra find when gathering": "채집 추가 획득 확률"},
}


class Site:
    def __init__(self, lang):
        self.lang = lang
        self.g = G[lang]
        self.t = Table(lang)
        self.zh_en = json.load(open(os.path.join(GAME, "data", "i18n_en.json"), encoding="utf-8"))["exact"]

    def st(self, name):
        if name in ST[self.lang]:
            return ST[self.lang][name]
        return self.t(name)

    def atom(self, a):
        ja = self.lang == "ja"
        if a in self.g:
            return self.g[a]
        m = re.match(r"^(Physical|Magic) damage (\d+)%( ×\d+)?(?: \((\w+)\))?$", a)
        if m:
            kind = ("物理ダメージ" if m.group(1) == "Physical" else "魔法ダメージ") if ja else ("물리 피해" if m.group(1) == "Physical" else "마법 피해")
            s = "%s %s%%%s" % (kind, m.group(2), (m.group(3) or "").strip() and " " + m.group(3).strip() or "")
            if m.group(4):
                s += ("（%s）" if ja else " (%s)") % ELEM[self.lang].get(m.group(4), m.group(4))
            return s
        m = re.match(r"^Shield (\d+) turns? \(strength = (\d+)% of Magic\)$", a)
        if m:
            return ("シールド%sターン（強度＝魔攻の%s%%）" if ja else "보호막 %s턴 (강도 = 마법 공격의 %s%%)") % (m.group(1), m.group(2))
        m = re.match(r"^(%s) (\d+) turns?(?: \((\d+)%%\))?$" % "|".join(STATUS), a)
        if m:
            s = ("%s%sターン" if ja else "%s %s턴") % (self.st(m.group(1)), m.group(2))
            if m.group(3):
                s += ("（%s%%）" if ja else " (%s%%)") % m.group(3)
            return s
        m = re.match(r"^Heals (\d+)%$", a)
        if m:
            return ("回復 %s%%" if ja else "회복 %s%%") % m.group(1)
        m = re.match(r"^Restores (\d+) (HP|MP)$", a)
        if m:
            return ("%s を %s 回復" if ja else "%s %s 회복") % (m.group(2), m.group(1))
        m = re.match(r"^Revives a fallen ally \((\d+)% HP\)$", a)
        if m:
            return ("倒れた味方を復活（HP %s%%）" if ja else "쓰러진 아군 부활 (HP %s%%)") % m.group(1)
        m = re.match(r"^(.+?) \+(\d+)(%| points?)$", a)
        if m and m.group(1) in STAT[self.lang]:
            unit = "%" if m.group(3) == "%" else ("ポイント" if ja else "포인트")
            return "%s +%s%s" % (STAT[self.lang][m.group(1)], m.group(2), unit)
        m = re.match(r"^Lv\.(\d+) \((specialist|advanced|class trial)\)$", a)
        if m:
            w = {"specialist": ("専門", "전문"), "advanced": ("上級", "상급"), "class trial": ("転職試練", "전직 시련")}[m.group(2)][0 if ja else 1]
            return ("Lv.%s（%s）" if ja else "Lv.%s (%s)") % (m.group(1), w)
        m = re.match(r"^×2 against (\w+) spirits$", a)
        if m:
            return ("%s属性の星霊に×2" if ja else "%s 속성 성령에게 ×2") % ELEM[self.lang].get(m.group(1).lower(), m.group(1))
        m = re.match(r"^([^()]+) \(([^()]+)\)$", a)        # v118: a merchant and where they stand: "Fernan (Starlight Capital)"
        if m:
            who, where = self.t(m.group(1)), self.t(m.group(2))
            if not misses(who) and not misses(where):
                return ("%s（%s）" if ja else "%s (%s)") % (who, where)
        m = re.match(r"^(.+) line$", a)
        if m:
            n = self.t(m.group(1))
            if not misses(n):
                return ("%s系統" if ja else "%s 계열") % n
        r = self.t(a)
        return r if not misses(r) else None

    def effect(self, s):
        """An effect line: pieces joined by ", " (and "; " between whole effects); "Cures A, B" keeps its list."""
        ja = self.lang == "ja"
        out_groups = []
        for grp in s.split("; "):
            parts, items, cures = grp.split(", "), [], None
            for p in parts:
                if p.startswith("Cures ") and p not in self.g:
                    cures = [p[6:]]
                    items.append(cures)
                    continue
                if cures is not None and p in STATUS:
                    cures.append(p)
                    continue
                cures = None
                items.append(p)
            res = []
            for it in items:
                if isinstance(it, list):
                    names = [self.st(x) for x in it]
                    res.append(("%sを治す" if ja else "%s 회복") % ("・".join(names) if ja else ", ".join(names)))
                else:
                    a = self.atom(it)
                    if a is None:
                        return None
                    res.append(a)
            out_groups.append(("、" if ja else ", ").join(res))
        return ("／" if ja else " / ").join(out_groups)

    def __call__(self, zh, en):
        if en in self.g:
            return self.g[en]
        if zh in self.zh_en:
            r = self.t(self.zh_en[zh])
            if not misses(r):
                return r
        r = self.t(en)
        if not misses(r):
            return r
        r = self.effect(en)
        return r if r is not None else en


def walk(o, fn):
    """Every [zh, en] pair (strings, or two equal-length string lists) gains ja, ko after it: [zh, en, ja, ko]."""
    if isinstance(o, dict):
        return {k: walk(v, fn) for k, v in o.items()}
    if isinstance(o, list):
        if len(o) == 2 and all(isinstance(x, str) for x in o):
            return [o[0], o[1]] + [f(o[0], o[1]) for f in fn]
        if len(o) == 2 and all(isinstance(x, list) and x and all(isinstance(y, str) for y in x) for x in o) and len(o[0]) == len(o[1]):
            return [o[0], o[1]] + [[f(a, b) for a, b in zip(o[0], o[1])] for f in fn]
        return [walk(v, fn) for v in o]
    return o


def check():
    left = {}
    for lang in ("ja", "ko"):
        s = Site(lang)
        for f in ("classes_data.json", "items_data.json"):
            acc = []
            walk(json.load(open(os.path.join(HERE, f), encoding="utf-8")), [lambda zh, en: acc.append(s(zh, en)) or ""])
            bad = sorted({x for x in acc if isinstance(x, str) and misses(x)})
            left[(lang, f)] = bad
    return left


if __name__ == "__main__":
    for k, v in check().items():
        print(k, len(v))
        for x in v[:20]:
            print("   ", x)
