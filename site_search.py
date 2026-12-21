#!/usr/bin/env python3
"""Keyword search for the site (friend 2026-12-21: 「官網有關鍵字搜尋功能嗎？」).

After build.py has written every page, this
  1. gives each table row and each unanchored heading an id, so a result can jump straight to it;
  2. reads every page of one language into search.json next to it (one record per spirit, quest, item row,
     place, and per heading with the text under it);
  3. search.html (built by build.py with page()) loads that file and searches it in the browser.
No server: GitHub Pages only serves files.
"""
import json, os, re, unicodedata
from bs4 import BeautifulSoup

PAGES = ["spirits.html", "items.html", "quests.html", "world.html", "classes.html", "raising.html", "life.html",
         "crew.html", "multiplayer.html", "faq.html", "story.html", "support.html", "index.html"]

T = {
    "zh": {"title": "搜尋", "desc": "在星芽の物語官網裡找星靈、道具、任務、地點和玩法說明。",
           "label": "關鍵字", "ph": "例如：炎炎龍、魔力水、心得書、暗雷", "go": "搜尋",
           "lede": "星靈、道具、任務、地點、職業技能和玩法說明都找得到。用空格隔開兩個字，會找同時有這兩個字的地方。",
           "found": "找到 %d 筆", "more": "只列出前 %d 筆，加一個字縮小範圍。",
           "none": "找不到「%s」。換個寫法試試，或到遊戲問答看看。", "loading": "載入中…", "fail": "搜尋資料沒有載入，請重新整理頁面。",
           "try": "常找的："},
    "zh-cn": {"title": "搜索", "desc": "在星芽の物语官网里找星灵、道具、任务、地点和玩法说明。",
              "label": "关键字", "ph": "例如：炎炎龙、魔力水、心得书、暗雷", "go": "搜索",
              "lede": "星灵、道具、任务、地点、职业技能和玩法说明都找得到。用空格隔开两个字，会找同时有这两个字的地方。",
              "found": "找到 %d 条", "more": "只列出前 %d 条，加一个字缩小范围。",
              "none": "找不到「%s」。换个写法试试，或到游戏问答看看。", "loading": "加载中…", "fail": "搜索数据没有加载，请刷新页面。",
              "try": "常找的："},
    "en": {"title": "Search", "desc": "Find spirits, items, quests, places and how-tos on the Starbud Chronicles site.",
           "label": "Keywords", "ph": "e.g. Emberling, ether, skill book", "go": "Search",
           "lede": "Spirits, items, quests, places, class skills and how-tos. Two words separated by a space find the places that have both.",
           "found": "%d found", "more": "Showing the first %d. Add a word to narrow it down.",
           "none": "Nothing found for “%s”. Try other words, or look in Questions.", "loading": "Loading…", "fail": "The search data didn't load. Please reload the page.",
           "try": "Often searched:"},
    "ja": {"title": "検索", "desc": "星芽の物語公式サイトの星霊・アイテム・クエスト・場所・遊び方を探せます。",
           "label": "キーワード", "ph": "例：エンエンリュウ、魔力水、心得の書", "go": "検索",
           "lede": "星霊、アイテム、クエスト、場所、職業スキル、遊び方の説明が探せます。スペースで区切ると、両方を含むところを探します。",
           "found": "%d 件見つかりました", "more": "最初の %d 件だけ表示しています。言葉を足して絞り込んでください。",
           "none": "「%s」は見つかりませんでした。別の言い方で探すか、よくある質問を見てください。", "loading": "読み込み中…", "fail": "検索データを読み込めませんでした。ページを再読み込みしてください。",
           "try": "よく探される言葉："},
    "ko": {"title": "검색", "desc": "별싹 이야기 공식 사이트에서 성령, 아이템, 퀘스트, 장소, 플레이 방법을 찾아보세요.",
           "label": "검색어", "ph": "예: 활활용, 마력수, 심득서", "go": "검색",
           "lede": "성령, 아이템, 퀘스트, 장소, 직업 스킬, 플레이 방법을 찾을 수 있어요. 띄어쓰기로 두 단어를 쓰면 둘 다 있는 곳을 찾아요.",
           "found": "%d개 찾음", "more": "앞의 %d개만 보여요. 단어를 더 넣어 좁혀 보세요.",
           "none": "「%s」을(를) 찾지 못했어요. 다른 말로 찾아보거나 자주 묻는 질문을 확인해 보세요.", "loading": "불러오는 중…", "fail": "검색 데이터를 불러오지 못했어요. 페이지를 새로 고침해 주세요.",
           "try": "자주 찾는 말:"},
}
MAX_SHOWN = 60


def _norm(s):
    s = unicodedata.normalize("NFKC", s)
    return re.sub(r"\s+", " ", s).strip()


def add_anchors(path):
    """Ids on rows and headings that have none: 「#r12」, 「#h3」. The same page always gets the same ids."""
    text = open(path, encoding="utf-8").read()
    n = [0, 0]
    def row(m):
        n[0] += 1
        return '<tr id="r%d"><th scope="row">' % n[0]
    def head(m):
        n[1] += 1
        return '<%s id="h%d">' % (m.group(1), n[1])
    new = re.sub(r'<tr><th scope="row">', row, text)
    new = re.sub(r'<(h[23])>', head, new)
    if new != text:
        open(path, "w", encoding="utf-8").write(new)


def _text(el, skip):
    out = []
    for s in el.find_all(string=True):
        if skip and any(id(p) in skip for p in s.parents):
            continue
        if s.parent.name in ("script", "style"):
            continue
        out.append(str(s))
    return _norm(" ".join(out))


def records(path, page):
    soup = BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser")
    main = soup.find("main")
    if not main:
        return []
    h1 = main.find("h1")
    page_name = _norm(h1.get_text(" ")) if h1 else _norm(soup.title.get_text().split("｜")[0].split(" | ")[0])
    if page == "index.html":
        page_name = _norm(soup.title.get_text().split("｜")[0].split(" | ")[0])
    for el in main.select("p.back, nav.toc, .album, thead"):
        el.decompose()
    out, taken = [], set()
    def near_id(el):
        while el is not None and el is not main:
            if el.get("id"):
                return el["id"]
            el = el.parent
        return ""
    # one record per spirit, quest (articles) and per table row
    for el in main.find_all(["article", "tr"]):
        if el.name == "tr" and (el.find_parent("thead") or not el.find("th", scope="row")):
            continue
        if el.name == "article" and not el.get("id"):
            continue
        t = el.find(["h3", "h4"]) if el.name == "article" else el.find("th", scope="row")
        title = _norm(t.get_text(" ")) if t else ""
        small = t.find("small") if t else None
        if small:
            title = _norm(title.replace(_norm(small.get_text(" ")), ""))
        sec = el.find_parent("section")
        group = ""
        if sec and sec.find(["h2"]):
            group = _norm(sec.find("h2").get_text(" "))
        out.append({"t": title, "g": group, "x": _text(el, set()), "u": page + "#" + (el.get("id") or near_id(el))})
        taken.add(id(el))
    # one record per heading: the text under it until the next heading, leaving out what already has its own record
    heads = main.find_all(["h2", "h3"])
    for h in heads:
        if h.find_parent("article") or h.find_parent("tr"):
            continue
        parts = []
        for sib in h.next_siblings:
            if getattr(sib, "name", None) in ("h1", "h2") or (getattr(sib, "name", None) == "h3" and h.name == "h3"):
                break
            if getattr(sib, "name", None):
                if id(sib) in taken:
                    continue
                if sib.find(["article", "tr"]) is not None and any(id(a) in taken for a in sib.find_all(["article", "tr"])):
                    # a list of spirits / rows: keep only text outside them (the section's lede)
                    parts.append(_text(sib, taken))
                else:
                    parts.append(_text(sib, set()))
            elif str(sib).strip():
                parts.append(_norm(str(sib)))
        body = _norm(" ".join(p for p in parts if p))
        title = _norm(h.get_text(" "))
        if not body and not title:
            continue
        aid = h.get("id") or near_id(h)
        out.append({"t": title, "g": "", "x": body, "u": page + ("#" + aid if aid else "")})
    for r in out:
        r["p"] = page_name
        if len(r["x"]) > 1200:
            r["x"] = r["x"][:1200]
    return out


def build(root, lang_dirs):
    for lang, d in lang_dirs.items():
        base = os.path.join(root, d)
        allr = []
        for page in PAGES:
            path = os.path.join(base, page)
            if not os.path.exists(path):
                continue
            add_anchors(path)
            allr += records(path, page)
        # an item can sit in a row and again in a heading's text: same address and title once
        seen, uniq = set(), []
        for r in allr:
            k = (r["u"], r["t"])
            if k not in seen and (r["t"] or r["x"]):
                seen.add(k)
                uniq.append(r)
        with open(os.path.join(base, "search.json"), "w", encoding="utf-8") as f:
            json.dump(uniq, f, ensure_ascii=False, separators=(",", ":"))
        print("search", lang or "zh", len(uniq), "records", os.path.getsize(os.path.join(base, "search.json")) // 1024, "KB")


SCRIPT = r"""<script>
(function () {
  var W = %(words)s, MAX = %(max)d;
  var form = document.getElementById("sform"), box = document.getElementById("q"), out = document.getElementById("results"), info = document.getElementById("sinfo");
  var data = null, cjk = /[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/;
  function norm(s) { return (s || "").normalize("NFKC").toLowerCase(); }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]; }); }
  function mark(s, terms) {
    var low = norm(s), hits = [];
    terms.forEach(function (t) { var i = low.indexOf(t); while (i >= 0 && t) { hits.push([i, i + t.length]); i = low.indexOf(t, i + t.length); } });
    if (!hits.length || low.length !== s.length) return esc(s);
    hits.sort(function (a, b) { return a[0] - b[0]; });
    var res = "", at = 0;
    hits.forEach(function (h) { if (h[0] < at) return; res += esc(s.slice(at, h[0])) + "<mark>" + esc(s.slice(h[0], h[1])) + "</mark>"; at = h[1]; });
    return res + esc(s.slice(at));
  }
  function snippet(x, terms) {
    var low = norm(x), i = -1;
    for (var k = 0; k < terms.length && i < 0; k++) i = low.indexOf(terms[k]);
    if (i < 0) return x.length > 140 ? x.slice(0, 140) + "…" : x;
    var from = Math.max(0, i - 50), to = Math.min(x.length, i + 90);
    return (from > 0 ? "…" : "") + x.slice(from, to) + (to < x.length ? "…" : "");
  }
  function run(q) {
    q = (q || "").trim();
    var terms = norm(q).split(/\s+/).filter(Boolean);
    out.innerHTML = "";
    if (!terms.length) { info.textContent = ""; return; }
    var found = [];
    data.forEach(function (r) {
      var t = norm(r.t), all = t + " " + norm(r.g) + " " + norm(r.x), score = 0;
      for (var k = 0; k < terms.length; k++) {
        var w = terms[k];
        if (all.indexOf(w) < 0) return;
        score += t === w ? 100 : t.indexOf(w) === 0 ? 40 : t.indexOf(w) >= 0 ? 25 : 1;
      }
      found.push([score, r]);
    });
    found.sort(function (a, b) { return b[0] - a[0]; });
    if (!found.length) { info.textContent = W.none.replace("%%s", q); return; }
    info.textContent = W.found.replace("%%d", found.length) + (found.length > MAX ? " " + W.more.replace("%%d", MAX) : "");
    found.slice(0, MAX).forEach(function (f) {
      var r = f[1], li = document.createElement("li");
      li.innerHTML = '<a href="' + esc(r.u) + '"><span class="where">' + esc(r.p + (r.g && r.g !== r.t ? " › " + r.g : "")) + "</span>" +
        "<b>" + mark(r.t || r.p, terms) + "</b><span class=\"snip\">" + mark(snippet(r.x, terms), terms) + "</span></a>";
      out.appendChild(li);
    });
  }
  function fromUrl() { var m = /[?&]q=([^&]*)/.exec(location.search); return m ? decodeURIComponent(m[1].replace(/\+/g, " ")) : ""; }
  info.textContent = W.loading;
  fetch("search.json").then(function (r) { return r.json(); }).then(function (d) {
    data = d; var q = fromUrl(); box.value = q; run(q);
  }).catch(function () { info.textContent = W.fail; });
  form.addEventListener("submit", function (ev) {
    ev.preventDefault(); if (!data) return;
    history.replaceState(null, "", "?q=" + encodeURIComponent(box.value.trim())); run(box.value);
  });
  var timer = null;
  box.addEventListener("input", function () { if (!data) return; clearTimeout(timer); timer = setTimeout(function () { if (!box.value.trim() || box.value.trim().length >= 1) run(box.value); }, 200); });
  document.querySelectorAll(".try a").forEach(function (a) { a.addEventListener("click", function (ev) { if (!data) return; ev.preventDefault(); box.value = a.textContent; history.replaceState(null, "", "?q=" + encodeURIComponent(a.textContent)); run(a.textContent); }); });
})();
</script>"""


def body(lang, examples):
    """The page's <main> for build.py, with the script at the end."""
    t = T[lang]
    tries = "".join('<a href="?q=%s">%s</a>' % (_q(w), _h(w)) for w in examples)
    words = json.dumps({"found": t["found"], "more": t["more"], "none": t["none"], "loading": t["loading"], "fail": t["fail"]}, ensure_ascii=False)
    return ('<main><div class="wrap search"><h1>%s</h1><p class="lede">%s</p>'
            '<form id="sform" role="search" action="search.html"><label for="q">%s</label><div class="sbox">'
            '<input id="q" name="q" type="search" placeholder="%s" autocomplete="off" enterkeyhint="search" autofocus>'
            '<button type="submit">%s</button></div></form>'
            '<p class="try">%s%s</p><p id="sinfo" class="sinfo" aria-live="polite"></p><ol id="results" class="results"></ol></div></main>\n%s') % (
        _h(t["title"]), _h(t["lede"]), _h(t["label"]), _h(t["ph"]), _h(t["go"]), _h(t["try"]), tries,
        SCRIPT % {"words": words, "max": MAX_SHOWN})


def _h(s):
    import html
    return html.escape(s, quote=True)


def _q(s):
    from urllib.parse import quote
    return quote(s)
