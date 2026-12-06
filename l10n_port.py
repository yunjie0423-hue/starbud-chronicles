"""The game's own text tables, reused for the site's Japanese, Korean and Simplified Chinese pages.

A Python copy of src/core/util/l10n.gd (Starbud repo): ja / ko turn the English into Japanese / Korean with
data/l10n_<lang>.json ({"exact": {en: text}, "patterns": [[en with {1}.., text with {1}..]]});
zh-cn turns the Traditional text Simplified with data/l10n_cn.json (whole strings, phrases, then characters).
"""
import json
import os
import re

GAME = os.environ.get("STARBUD_GAME", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "starbud"))
LETTERS = re.compile(r"[A-Za-z]")
LEAD = re.compile(r"^([\s✓✔·•↓↑←→↗↘↙↖★☆✦✨♪※▶►\-–—*\[(「『（]*)([\s\S]*?)([\s\])」』）↓↑←→↗↘↙↖]*)$")
TAIL = re.compile(r"^([\s\S]*?[A-Za-z'!?)])((?: ×| x| Lv\.| ?\+| -| MP ?| )\s*[0-9][0-9/.,%]*)$")
PAREN = re.compile(r"^(.+?) ?\(([^()]+)\)([!?.]?)$")
JOSA = re.compile(r"([가-힣0-9A-Za-z][)」』\"']?)(이\(가\)|을\(를\)|은\(는\)|과\(와\)|와\(과\)|\(으\)로|\(이\)라고|\(이\)야)")


def _to_regex(tpl):
    out, i = "^", 0
    while i < len(tpl):
        c = tpl[i]
        if c == "{" and i + 2 < len(tpl) and tpl[i + 1].isdigit() and tpl[i + 2] == "}":
            out += r"([\s\S]*?)"
            i += 3
            continue
        out += re.escape(c)
        i += 1
    return out + "$"


def _balanced(s):
    return all(s.count(a) == s.count(b) for a, b in [("(", ")"), ("（", "）"), ("[", "]"), ("「", "」"), ("『", "』")])


def _left(s):
    return len(LETTERS.findall(s))


class Table:
    def __init__(self, lang):
        self.lang = lang
        d = json.load(open(os.path.join(GAME, "data", "l10n_%s.json" % ("cn" if lang == "zh-cn" else lang)), encoding="utf-8"))
        self.exact = d.get("exact", {})
        self.chars = d.get("chars", {})
        self.phrases = d.get("phrases", {})
        self.pat = []
        for a, b in d.get("patterns", []):
            try:
                self.pat.append((re.compile(_to_regex(a)), b))
            except re.error:
                pass
        self.memo = {}

    def __call__(self, s):
        if not isinstance(s, str) or s == "":
            return s
        if self.lang == "zh-cn":
            return self._cn(s)
        out = self._tr(s, 0)
        return self._josa(out) if self.lang == "ko" else out

    def _cn(self, s):
        if s in self.exact:
            return self.exact[s]
        for w, r in self.phrases.items():
            if w in s:
                s = s.replace(w, r)
        return "".join(self.chars.get(c, c) for c in s)

    def _tr(self, s, depth):
        ja = self.lang == "ja"
        if s.strip() == "" or not LETTERS.search(s):
            return s
        if s in self.exact:
            return self.exact[s]
        core = s.strip()
        if core != s and core in self.exact:
            lead = s[: s.find(core)]
            return lead + self.exact[core] + s[len(lead) + len(core):]
        if depth > 6:
            return s
        m = LEAD.match(s)
        if m and m.group(2) and (m.group(1).strip() or m.group(3).strip()) and _balanced(m.group(2)):
            inner = self._tr(m.group(2), depth + 1)
            if inner != m.group(2):
                l1, l3 = m.group(1), m.group(3)
                if ja:
                    l1, l3 = l1.replace("(", "（"), l3.replace(")", "）")
                return l1 + inner + l3
        if s in self.memo:
            return self.memo[s]
        best, best_n, tried = s, _left(s), 0
        for rx, tpl in self.pat:
            mm = rx.match(s)
            if not mm:
                continue
            res = tpl
            for g in range(1, (rx.groups or 0) + 1):
                res = res.replace("{%d}" % g, self._tr(mm.group(g), depth + 1))
            n = _left(res)
            if n < best_n:
                best, best_n = res, n
            tried += 1
            if tried >= 3 or best_n == 0:
                break
        if best_n > 0:
            for sep in ["\n", "  ", " · ", " + ", ": ", "：", ", ", "、", "; "]:
                if sep not in s:
                    continue
                parts = [self._tr(p, depth + 1) for p in s.split(sep)]
                j = sep
                if sep in (", ", "、"):
                    j = "、" if ja else ", "
                elif sep in (": ", "："):
                    j = "：" if ja else ": "
                elif sep == " + ":
                    j = "＋" if ja else " + "
                elif sep == "; ":
                    j = "；" if ja else "; "
                res = j.join(parts)
                n = _left(res)
                if n < best_n:
                    best, best_n = res, n
                break
        if best_n > 0:
            t = TAIL.match(s)
            if t:
                res = self._tr(t.group(1), depth + 1) + t.group(2)
                n = _left(res)
                if n < best_n:
                    best, best_n = res, n
        if best_n > 0:
            p = PAREN.match(s)
            if p:
                o, c = ("（", "）") if ja else ("(", ")")
                res = self._tr(p.group(1), depth + 1) + o + self._tr(p.group(2), depth + 1) + c + p.group(3)
                n = _left(res)
                if n < best_n:
                    best, best_n = res, n
        if best_n > 0 and s.count(" ") == 1 and s.split(" ")[0] in ("Novice", "Specialist", "Senior", "Master", "Grand", "Prime"):
            words = s.split(" ")
            if all(w in self.exact for w in words):
                best = ("" if ja else " ").join(self.exact[w] for w in words)
        self.memo[s] = best
        return best

    def _josa(self, s):
        if "(" not in s:
            return s
        out, at = "", 0
        for m in JOSA.finditer(s):
            word = m.group(1)
            ch = ord(word[0])
            last = word[0]
            bat = -1
            if 0xAC00 <= ch <= 0xD7A3:
                bat = (ch - 0xAC00) % 28
            elif last.isascii() and last.isalpha():
                prev = s[m.start(1) - 1].lower() if m.start(1) > 0 else ""
                bat = {"m": 16, "n": 4, "g": 21 if prev == "n" else 0, "l": 8}.get(last.lower(), 0)
            elif last.isdigit():
                bat = [21, 8, 0, 16, 0, 0, 1, 8, 8, 0][int(last)]
            if bat < 0:
                continue
            j = m.group(2)
            pick = {"이(가)": "이" if bat else "가", "을(를)": "을" if bat else "를", "은(는)": "은" if bat else "는",
                    "과(와)": "과" if bat else "와", "와(과)": "과" if bat else "와",
                    "(으)로": "으로" if bat and bat != 8 else "로", "(이)라고": "이라고" if bat else "라고", "(이)야": "이야" if bat else "야"}[j]
            out += s[at: m.start(2)] + pick
            at = m.end(2)
        return out + s[at:]


def misses(text):
    """English words of 3+ letters still in a translated string (for the check)."""
    ok = {"Lv", "HP", "MP", "XP", "EXP", "Wi", "Fi", "Bluetooth", "iPhone", "iPad", "Android", "App", "Store", "Steam",
          "Game", "Center", "Google", "Play", "Epic", "Games", "Online", "Services", "Facebook", "iOS", "Windows", "SDK", "EOS"}
    return [w for w in re.findall(r"[A-Za-z]{3,}", text) if w not in ok]
