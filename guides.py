"""Text of the guide pages added in December 2026: the spirit guide, the world map, raising spirits, and life & crafting,
plus more game questions. zh / en / ja / ko by hand (zh-cn is made from zh by build.py). Numbers are the game's own
(src/core/pets/pet_bag.gd, src/core/life/life.gd, src/core/endgame/ascend.gd, src/core/cycle/cycle.gd …)."""

# ---------------------------------------------------------------- the spirit guide (data: tools_spirits.py)
DEX_T = {
    "zh": {"title": "星靈圖鑑", "desc": "星芽の物語的 160 種星靈：屬性、在哪裡出沒、怎麼進化，還有隱藏星靈和家寵，資料直接取自遊戲。",
           "lede": "遊戲裡的圖鑑一共 %d 種星靈，其中 %d 種是稀有星靈；另外還有 %d 種隱藏星靈，遇到之前都是「？？？」。下面是每一種星靈的屬性、第一次可以遇到的地方和野生等級，以及進化的條件。出沒地點寫著「暗雷」的，是不會在地圖上走動、藏在野外的星靈，走一段路之後才會突然出現；暗雷不等於稀有（說明在「星靈養成」）。資料直接取自遊戲。",
           "all": "全部", "isle": "依島嶼", "element": "依屬性", "rare": "稀有", "ride": "可騎乘", "starter": "初始夥伴（三選一）",
           "evo": "Lv.{lv} 進化成{to}", "bond": "親密度 %d", "item": "要%s", "from": "由%s進化", "prime": "Lv.{lv} 變成第二形態「{to}」",
           "fresh": "二周目「重新出發」：%s專屬主線的獎勵", "ambush": "%s野外（暗雷）", "guardian": "%s野外（暗雷，終章之後）", "wild": "野生 Lv.%s",
           "evolve_only": "只能靠進化取得", "count": "顯示 %s 種",
           "hidden_h": "隱藏星靈", "hidden_p": "%d 種隱藏星靈不算在 160 種裡，遇到之前圖鑑只會顯示「？？？」。其中兩種要在晨露村完成隱藏的條件才會遇到，另一種在收服過 60 種星靈後，由翠芽草原的小光送給你。",
           "skills": "技能", "pages_h": "書頁星靈", "pages_p": "4 種書頁星靈只在第三趟旅程出現，不算在 160 種裡，遊戲的圖鑑也另外有一頁。把那座島的書頁找回來之後，牠就會出現在那座島的野外。", "pages_at": "第三趟旅程・%s", "house_h": "家寵", "house_p": "%d 個家寵系列也不在 160 種裡。完成晨露村芙蘭的委託可以免費選一隻，也可以在選單的「商店」買。詳細請看「星靈養成」。",
           "roles": {"atk": "物攻型", "matk": "法攻型", "spd": "速攻型", "tank": "坦型", "heal": "治療型", "support": "輔助型", "control": "控制型"}},
    "en": {"title": "Spirit guide", "desc": "The 160 spirits of Starbud Chronicles: element, where they live, how they evolve, plus hidden spirits and house pets, straight from the game.",
           "lede": "The in-game guide holds %d spirits, %d of them rare, plus %d hidden spirits that show as “???” until you meet them. Here is each one's element, the first places you can meet it with its wild level, and what it needs to evolve. A spirit marked “random encounter” never walks about on the map: it hides in the fields and jumps out after you have walked a while (see Raising spirits). The data comes straight from the game.",
           "all": "All", "isle": "By isle", "element": "By element", "rare": "Rare", "ride": "Rideable", "starter": "First partner (pick one of three)",
           "evo": "Evolves into {to} at Lv.{lv}", "bond": "bond %d", "item": "needs %s", "from": "Evolves from %s", "prime": "Second form “{to}” at Lv.{lv}",
           "fresh": "Second journey, “A fresh start”: reward of the %s's own main quests", "ambush": "Fields of the %s (random encounter)", "guardian": "Fields of the %s (random encounter, after the epilogue)", "wild": "Wild Lv.%s",
           "evolve_only": "Only by evolving", "count": "Showing %s",
           "hidden_h": "Hidden spirits", "hidden_p": "%d hidden spirits are not among the 160 and show as “???” until you meet one. Two are met in Morningdew Village once its hidden conditions are met; the other is a present from Hikari on Sprout Plain once you have caught 60 kinds.",
           "skills": "Moves", "pages_h": "Book-page spirits", "pages_p": "The 4 book-page spirits appear only on the third journey. They are not among the 160 and have a page of their own in the in-game guide. Once you have brought an isle's page back, its spirit turns up in the wild there.", "pages_at": "Third journey, %s", "house_h": "House pets", "house_p": "%d house pet lines are not among the 160 either. Fran's request in Morningdew Village lets you choose one free, and the Shop in the menu sells them too. See Raising spirits.",
           "roles": {"atk": "Attacker", "matk": "Caster", "spd": "Speedster", "tank": "Tank", "heal": "Healer", "support": "Support", "control": "Control"}},
    "ja": {"title": "星霊図鑑", "desc": "星芽の物語の星霊160種。属性、出会える場所、進化の条件、隠し星霊と家ペットまで、ゲームのデータそのままです。",
           "lede": "ゲームの図鑑には星霊が%d種（そのうちレア星霊が%d種）。ほかに、出会うまで「？？？」の隠し星霊が%d種います。ここでは星霊ごとに、属性、最初に出会える場所と野生のレベル、進化の条件をまとめました。「ランダムエンカウント」とある星霊は、マップを歩きまわらず野外に隠れていて、しばらく歩くと急に現れます（「星霊の育て方」で説明しています）。データはゲームからそのまま取っています。",
           "all": "すべて", "isle": "島ごと", "element": "属性ごと", "rare": "レア", "ride": "乗れる", "starter": "最初の相棒（3匹から1匹）",
           "evo": "Lv.{lv}で{to}に進化", "bond": "なかよし度%d", "item": "%sが必要", "from": "%sから進化", "prime": "Lv.{lv}で第二形態「{to}」",
           "fresh": "二周目「新しい出発」：%s専用メインクエストの報酬", "ambush": "%sの野外（ランダムエンカウント）", "guardian": "%sの野外（ランダムエンカウント・終章のあと）", "wild": "野生 Lv.%s",
           "evolve_only": "進化でのみ入手", "count": "%s種を表示",
           "hidden_h": "隠し星霊", "hidden_p": "隠し星霊%d種は160種に入らず、出会うまで図鑑では「？？？」のままです。2種は朝露村の隠された条件を満たすと出会え、もう1種は60種の星霊を捕まえると翠芽草原のヒカリがくれます。",
           "skills": "技", "pages_h": "ページの星霊", "pages_p": "ページの星霊4種は3回目の旅だけにあらわれます。160種には入らず、ゲームの図鑑にも専用のページがあります。その島のページを取りもどすと、島の野外にあらわれます。", "pages_at": "3回目の旅・%s", "house_h": "家ペット", "house_p": "家ペットの%d系統も160種には入りません。朝露村のフランの依頼で1匹を無料で選べるほか、メニューの「ショップ」でも買えます。くわしくは「星霊の育て方」へ。",
           "roles": {"atk": "物理アタッカー", "matk": "魔法アタッカー", "spd": "スピード型", "tank": "盾役", "heal": "回復役", "support": "サポート", "control": "妨害役"}},
    "ko": {"title": "성령 도감", "desc": "별싹 이야기의 성령 160종. 속성, 만나는 곳, 진화 조건, 숨겨진 성령과 반려동물까지 게임 데이터 그대로입니다.",
           "lede": "게임 도감에는 성령이 %d종(그중 희귀 성령 %d종) 있습니다. 그 밖에 만나기 전까지 「？？？」로 보이는 숨겨진 성령이 %d종 있습니다. 여기서는 성령마다 속성, 처음 만날 수 있는 곳과 야생 레벨, 진화 조건을 정리했습니다. 「무작위 조우」라고 적힌 성령은 맵을 돌아다니지 않고 야외에 숨어 있다가 한참 걸으면 갑자기 나타납니다(「성령 키우기」에서 설명합니다). 데이터는 게임에서 그대로 가져왔습니다.",
           "all": "전체", "isle": "섬별", "element": "속성별", "rare": "희귀", "ride": "탈 수 있음", "starter": "첫 동료(셋 중 하나)",
           "evo": "Lv.{lv}에 {to}(으)로 진화", "bond": "친밀도 %d", "item": "%s 필요", "from": "%s에서 진화", "prime": "Lv.{lv}에 제2형태 「{to}」",
           "fresh": "2회차 「새 출발」: %s 전용 메인 퀘스트 보상", "ambush": "%s 야외(무작위 조우)", "guardian": "%s 야외(무작위 조우, 종장 이후)", "wild": "야생 Lv.%s",
           "evolve_only": "진화로만 얻을 수 있음", "count": "%s종 표시",
           "hidden_h": "숨겨진 성령", "hidden_p": "숨겨진 성령 %d종은 160종에 들어가지 않고, 만나기 전까지 도감에 「？？？」로 나옵니다. 2종은 아침이슬 마을의 숨겨진 조건을 채우면 만날 수 있고, 나머지 1종은 성령 60종을 포획하면 새싹 초원의 히카리가 줍니다.",
           "skills": "기술", "pages_h": "페이지 성령", "pages_p": "페이지 성령 4종은 세 번째 여행에만 나타납니다. 160종에는 들어가지 않으며 게임 도감에도 전용 페이지가 있습니다. 그 섬의 페이지를 되찾으면 섬 야외에 나타납니다.", "pages_at": "세 번째 여행 · %s", "house_h": "반려동물", "house_p": "반려동물 %d계통도 160종에 들어가지 않습니다. 아침이슬 마을 프랑의 의뢰로 한 마리를 무료로 고를 수 있고, 메뉴의 「상점」에서도 살 수 있습니다. 자세한 내용은 「성령 키우기」를 보세요.",
           "roles": {"atk": "물리 공격형", "matk": "마법 공격형", "spd": "속공형", "tank": "탱커형", "heal": "회복형", "support": "보조형", "control": "방해형"}},
}

# ---------------------------------------------------------------- the world map (data: tools_world.py)
WORLD_T = {
    "zh": {"title": "世界地圖", "desc": "星芽の物語的八座浮空島：每個城鎮、野外和迷宮的位置、野生星靈等級和首領。",
           "lede": "四季島一共有八座浮空島。中間是中央島，南邊是春島，西北邊是夏島，東北邊是秋島，西南邊是冬島；東邊雲上的是遺忘島。旭日島和皓月島要在第二趟旅程（打開物語之書）才去得了。下面的地圖和遊戲裡的「世界」地圖一樣，點一下可以放大。",
           "big": "看大圖", "cols": ["地點", "類型", "野生星靈", "首領"], "kinds": {"town": "城鎮", "field": "野外", "dungeon": "迷宮"},
           "boss": "%s（Lv.%d）", "rooms": "裡面有：%s", "later": "第二趟旅程才開放", "top": "回到上面"},
    "en": {"title": "World map", "desc": "The eight floating isles of Starbud Chronicles: every town, field and dungeon, with wild levels and bosses.",
           "lede": "The Four Seasons are eight floating isles. The Central Isle is in the middle; the Spring Isle lies to the south, the Summer Isle to the northwest, the Autumn Isle to the northeast and the Winter Isle to the southwest. Above the clouds to the east is the Forgotten Isle. The Sunrise Isle and the Bright Moon Isle can only be reached on a second journey (from the Book of Tales). The map below is the game's own world map; tap it to see it larger.",
           "big": "Open the large map", "cols": ["Place", "Kind", "Wild spirits", "Boss"], "kinds": {"town": "Town", "field": "Field", "dungeon": "Dungeon"},
           "boss": "%s (Lv.%d)", "rooms": "Inside: %s", "later": "Opens on a second journey", "top": "Back to the top"},
    "ja": {"title": "世界地図", "desc": "星芽の物語の8つの浮き島。町、野外、ダンジョンの場所と、野生星霊のレベル、ボス。",
           "lede": "四季の島は8つの浮き島でできています。まんなかが中央島、南が春の島、北西が夏の島、北東が秋の島、南西が冬の島。東の雲の上には忘れられた島があります。旭日島と皓月島へは、2回目の旅（物語の書をひらく）でしか行けません。下の地図はゲームの「世界」マップと同じです。タップすると大きく表示されます。",
           "big": "大きな地図を見る", "cols": ["場所", "種類", "野生の星霊", "ボス"], "kinds": {"town": "町", "field": "野外", "dungeon": "ダンジョン"},
           "boss": "%s（Lv.%d）", "rooms": "中にあるもの：%s", "later": "2回目の旅で行ける", "top": "上へ戻る"},
    "ko": {"title": "세계 지도", "desc": "별싹 이야기의 여덟 부유섬. 마을, 야외, 던전의 위치와 야생 성령 레벨, 보스.",
           "lede": "사계의 섬은 여덟 개의 부유섬으로 이루어져 있습니다. 가운데가 중앙섬, 남쪽이 봄 섬, 북서쪽이 여름 섬, 북동쪽이 가을 섬, 남서쪽이 겨울 섬입니다. 동쪽 구름 위에는 잊힌 섬이 있습니다. 아침해섬과 호월섬은 두 번째 여행(이야기의 책을 펼침)에서만 갈 수 있습니다. 아래 지도는 게임의 「세계」 지도와 같습니다. 누르면 크게 볼 수 있습니다.",
           "big": "큰 지도 보기", "cols": ["장소", "종류", "야생 성령", "보스"], "kinds": {"town": "마을", "field": "야외", "dungeon": "던전"},
           "boss": "%s (Lv.%d)", "rooms": "안에 있는 곳: %s", "later": "두 번째 여행에서 열림", "top": "위로"},
}

# ---------------------------------------------------------------- raising spirits
RAISE_T = {
    "zh": {"title": "星靈養成", "desc": "星芽の物語的星靈怎麼養：背包、親密度、進化、技能、強化、孵蛋、家寵、稀有與異色星靈，以及 Lv.100 之後的覺醒。",
           "lede": "抓到星靈只是開始。這一頁整理了讓星靈變強的每一條路：從餵食、進化、學技能，到強化、孵蛋，再到 Lv.100 之後的覺醒。",
           "top": "回到上面",
           "sections": [
               ("bag", "背包與牧場", [
                   "星靈背包一開始有 15 格：前 5 隻是出戰隊伍，其他是備用。在選單的「商店」可以一次開到 50 格；以前用金幣擴充過的格數都會保留。背包滿了就不能捕捉新的星靈，可以先寄放到牧場，不用花錢。",
                   "備用的星靈只能在城鎮裡換上場；在野外只能調整前 5 隻的順序。",
                   "用不到的星靈可以寄放在牧場的「星靈小屋」，放多少隻都可以，不佔背包。也可以交給晨露村的米露，她會替牠找到適合的地方，並送你一點金幣當謝禮；送走之後就不能要回來。"]),
               ("bond", "親密度、情緒與命名", [
                   "餵食零食、一起打贏戰鬥都會增加親密度，最高 1000。親密度越高，攻擊和魔攻越強（最多 +5%），也是進化、騎乘（要 300）和覺醒的條件。牧場擺家具、吃料理、讀心得書「親和」都能讓親密度漲得更快。",
                   "每隻星靈都有情緒，60 是平常；越高戰鬥越強（最多 +20%），越低越弱。到旅館休息、餵食都會讓心情變好。",
                   "在選單的「星靈」頁可以替星靈取名字（最多 8 個字）。"]),
               ("evolve", "進化與技能", [
                   "等級和親密度到了就能進化，有些還要進化結晶之類的道具。可以進化時，選單「星靈」頁的名字旁會出現「可進化」。每一種星靈的條件都寫在「星靈圖鑑」裡。",
                   "星靈最多會 4 招。在星光王城的書商費南、浮空古城的歐米買技能書（兩人賣的不一樣），可以教牠新招；新招會換掉最後一招，被換掉的招式之後可以在星靈頁重新想起來。",
                   "項圈、護符和小飾品是星靈的裝備，可以再加能力，有的還帶屬性。"]),
               ("plus", "星靈強化", [
                   "重複抓到的星靈可以拿來強化同一條進化線的星靈。每強化一級，全部能力 +3%，最高 +10，和裝備一樣。",
                   "成功率：+1 一定成功，+2 是 90%，+3 是 75%，+4 是 60%，+5 是 45%，+6 是 35%，+7 是 25%，+8 是 15%，+9 是 10%，+10 只有 5%。不論成功或失敗，拿去當素材的那隻都會離開；失敗時等級不會掉。",
                   "在選單「星靈」頁選一隻按「強化」；也可以打開背包的「星靈」分頁，每隻都標了目前的 +N，可以強化的會標「可強化」，還能依「同系列」或「等級」排序，從那裡直接強化。",
                   "自己孵出來的星靈也可以當素材，稀有星靈也不例外。"]),
               ("hatch", "孵蛋", [
                   "完成第四章之後，牧場會開放孵蛋屋。選兩隻 Lv.15 以上、親密度 100 以上的星靈，付 300 金幣，就會得到一顆蛋，孵出來的是其中一隻那條進化線的第一型態。",
                   "孵出來的星靈每一項素質，有一半的機會繼承父母比較好的那一邊，所以通常比野生的強一點；之後也可以拿去強化。",
                   "血脈：父母強化得越高，小孩越強。爸媽的強化等級加起來每 +1，小孩全部能力多 0.25%（兩隻 +10 就是 +5%），繼承到好素質的機會也多 2.5%（兩隻 +10 一定拿到比較好的那一邊）。強化等級本身不會遺傳，小孩從 +0 開始。",
                   "放進孵蛋屋之後，每打贏一場戰鬥蛋就會長大一點，大約 8 場就孵出來了。孵蛋屋同時最多放 2 顆蛋。偶爾會孵出異色的星靈，「寵物培育」的技能等級越高越容易。"]),
               ("house", "家寵", [
                   "家寵是 5 個家裡常見的寵物系列：胖橘貓、法鬥、柴犬、博美和貴賓，各有 3 個型態，越長越圓。",
                   "免費的方法：完成轉職試煉後，找晨露村星靈用品店的芙蘭，採 10 株晨露草給她，就能從五隻裡選一隻，每個存檔選一次。和朋友連線爬試煉塔也有機會遇到。想直接帶回家，或五隻都要，可以到選單的「商店」買；買的家寵不佔免費的那一次。",
                   "家寵不能孵蛋，但可以和朋友交易。換到朋友的同系列家寵，就能拿來強化自己的家寵，這是家寵變強的路。"]),
               ("rare", "稀有、隱藏與異色星靈", [
                   "稀有星靈每種屬性兩種，一共 14 種，只會偶爾在野外出現。牠們沒有進化，但到 Lv.60 會變成第二形態「極・」：身體大 1.3 倍、基礎能力 +20%、成長 +6%，最多可以會 6 招。",
                   "有些星靈不會在地圖上走來走去，而是藏在野外，走了一段路才會跳出來，叫做「暗雷」。暗雷不等於稀有，詳細說明在下一節。",
                   "隱藏星靈有 3 種，遇到之前圖鑑只會顯示「？？？」。",
                   "異色星靈是特別少見的個體，抓到時會跳出「✨異色！」，之後名字旁也會一直帶著 ✨。第一趟旅程大約 512 隻裡有 1 隻，第二趟之後是 384 隻裡 1 隻。"]),
               ("ambush", "暗雷：走著走著才跳出來的星靈", [
                   "「暗雷」是一種遇到星靈的方式。野外地圖上走來走去、看得到的星靈叫「明雷」，碰到才會開打。暗雷的星靈不會出現在地圖上，牠們藏在野外，你走了一段路之後才會突然跳出來：角色頭上冒出「！」，接著直接進入戰鬥，一樣可以捕捉。",
                   "什麼時候會遇到：只在有野生星靈的野外地圖，而且要自己走路才算；對話、開選單、站著不動都不算。遇到一次之後，要先走一小段才會再遇到，之後大約連續走一分鐘會遇到一次。組隊時只算隊長的腳步，遇到時全隊一起戰鬥。",
                   "為什麼要有暗雷：下面這些星靈，在任何一張地圖上都看不到牠們走動。沒有暗雷的話就抓不到第一隻，也就沒辦法讓牠進化或孵蛋，圖鑑會一直缺一塊。所以把牠們藏在各島的野外。",
                   "各島的暗雷星靈——中央島：炎炎龍、泡泡龜、芽芽鹿；春島：芽芽鹿、青葉鹿；夏島：炎炎龍、泡泡龜；秋島：齒輪仔、發條鳥；冬島：冰晶兔、企鵝仔、月月靈、晶石仔；遺忘島：影球、小星偶。同一座島有好幾種時，每次隨機跳出其中一種。三隻初始星靈（炎炎龍、泡泡龜、芽芽鹿）都會以暗雷出現，所以一開始選了哪一隻當夥伴，另外兩隻都抓得到。",
                   "主線終章之後，五座島的暗雷會再多一種守護獸的幼體，比其他暗雷少見——中央島：麒麟仔；春島：花冠鹿仔；夏島：赤焰龍仔；秋島：金羽獅仔；冬島：冰晶狐仔。",
                   "只有上面列出的這些星靈是暗雷，牠們的進化型不是。進化型有的在後面的地圖就是看得到的野生星靈，例如齒輪仔進化後的銅輪獸，在秋島的豐收農田就看得到；有的只能靠進化得到，例如青葉鹿進化後的森語靈鹿。每一隻在哪裡遇到，星靈圖鑑都有寫。",
                   "暗雷的星靈比同一張地圖的野生星靈強：等級高 3 級，戰鬥中各項能力是 110%。相對地，抓到的也比較好：天賦在 16～31 之間（野生是 0～31），而且全部能力 +5%，星靈頁會標示「暗雷 +5%」。掛機時遇到暗雷，照掛機設定裡「遇到稀有星靈或暗雷」那一項停下或繼續。",
                   "暗雷不等於稀有：稀有星靈（每種屬性 2 種）是看得到的明雷，只是很少走出來。暗雷的星靈則是看不到、要靠走路碰運氣。在星靈圖鑑裡，出沒地點後面寫著「（暗雷）」的就是。",
                   "小提醒：星芽熟練度的「探險」裡有一項會讓暗雷變少，想多遇到暗雷的話先不要點它。"]),
               ("school", "星靈學校", [
                   "牧場裡的設施。把星靈寄放在星靈小屋，再送去上學，之後你每打贏一場，牠就拿到那場一半的經驗，最高練到隊伍裡最高等的星靈。要付學費。"]),
               ("awaken", "Lv.100 之後：覺醒", [
                   "Lv.100、親密度 1000 的星靈，可以用星芽結晶覺醒，最多 5 星。每一星全部能力 +2%；3 星時可以選一項特性（堅毅、迅捷、強襲、靈力、守護其中之一）；5 星的星靈走路時會發光。",
                   "每一星需要的星芽結晶是 3、4、5、6、8 個。星芽結晶只能在星蝕挑戰和試煉塔 101 層以上拿到，商店不賣。"]),
               ("eclipse", "Lv.100 之後：星蝕挑戰", [
                   "用 Lv.100 的隊伍，挑戰變強的遠古遺跡和四季神獸（春、夏、秋、冬）。難度分 1～10 級，一次開一級：打贏這一級，下一級才會開。每一級敵人體力 +12%、傷害 +6%，不能捕捉。",
                   "獎勵是星芽結晶：每打贏一次，拿到的數量約等於星蝕等級（打四季神獸多 1 個），星蝕 1 拿 1～2 個，星蝕 10 拿 10～11 個。星蝕 6 以上還會拿到遠古精華（星蝕 9 以上 2 個），可以讓傳說裝備變成遠古品質。",
                   "難度在冒險公會的「星芽成長 › 星蝕挑戰」選，選好的難度也會用在試煉塔 101 層以上：每 5 層拿星芽結晶，星蝕等級越高拿越多（最多 4 個）。連線時，房主也可以開「合作挑戰：星蝕」和朋友一起打。",
                   "開放條件：第二周目（翻開《物語之書》）走完第十二章「說給月亮聽」。一周目可以先到試煉塔 101 層以上拿星芽結晶。"]),
           ]},
    "en": {"title": "Raising spirits", "desc": "How to raise spirits in Starbud Chronicles: the bag, bond, evolution, skills, strengthening, eggs, house pets, rare and shiny spirits, and awakening after Lv.100.",
           "lede": "Catching a spirit is only the start. This page gathers every way to make your spirits stronger: feeding, evolving and new moves, strengthening and eggs, and awakening after Lv.100.",
           "top": "Back to the top",
           "sections": [
               ("bag", "The bag and the ranch", [
                   "The spirit bag starts with 15 places: the first 5 are your battle party, the rest are spares. The Shop in the menu can open it to 50 at once; places you bought with gold before are kept. With a full bag you cannot catch more, but leaving spirits at the ranch is free.",
                   "Spares can only be swapped into the party in a town; in the field you can only reorder the first five.",
                   "Spirits you are not using can stay in the Spirit House at your ranch, as many as you like, outside the bag. You can also hand one to Miru in Morningdew Village: she finds it a good home and gives you a little gold to say thank you. A spirit handed over cannot be taken back."]),
               ("bond", "Bond, mood and names", [
                   "Snacks and battles won together raise bond, up to 1000. The higher it is, the stronger the spirit's attack and magic (up to +5%), and bond is what evolving, riding (300) and awakening ask for. Furniture at the ranch, dishes and the Affinity insight book all make it grow faster.",
                   "Every spirit has a mood; 60 is normal. Higher makes it fight better (up to +20%), lower makes it worse. A rest at an inn and feeding cheer it up.",
                   "On the Spirits page of the menu you can give a spirit a name of its own (up to 8 characters)."]),
               ("evolve", "Evolving and moves", [
                   "Once a spirit reaches the right level and bond (some also need an item such as an Evolution Crystal), it can evolve; the Spirits page marks it. Every spirit's conditions are in the Spirit guide.",
                   "A spirit knows up to 4 moves. Skill books from Fernan the bookseller in Starlight Capital or Omi in The Sky Ruins (each sells different ones) teach new ones; a new move replaces the last, and a replaced move can be remembered again from the Spirits page.",
                   "Collars, charms and trinkets are gear for spirits: more stats, some with an element."]),
               ("plus", "Strengthening spirits", [
                   "A spirit caught twice can strengthen another of the same evolution line. Each step adds 3% to every stat, up to +10, the same as equipment.",
                   "Chances: +1 always works, +2 is 90%, +3 is 75%, +4 is 60%, +5 is 45%, +6 is 35%, +7 is 25%, +8 is 15%, +9 is 10% and +10 only 5%. The spirit given leaves whether it works or not; a failure never lowers the level reached.",
                   "Pick a spirit on the Spirits page of the menu and press Strengthen. Or open the Spirits tab of the bag: each spirit shows its +N, the ones that can be strengthened are marked, the list can be sorted by series or level, and you can strengthen from there.",
                   "Spirits you hatched yourself can be given too, rare ones included."]),
               ("hatch", "Eggs", [
                   "After Chapter 4 the ranch opens its hatchery. Choose two spirits at Lv.15 or above with bond 100 or more and pay 300 gold for an egg; it hatches into the first form of one parent's line.",
                   "For each stat, the young one has an even chance to take the better of its parents', so it usually comes out a little stronger than a wild one, and it can then be strengthened.",
                   "Bloodline: the more its parents are strengthened, the stronger the young one. Every + the two parents have between them adds 0.25% to all its stats (two +10 parents: +5%) and 2.5% to the chance of taking the better parent's talents (two +10 parents: always). The strengthening itself is not passed on; the young one starts at +0.",
                   "An egg grows with every battle you win and hatches after about 8. The hatchery holds 2 eggs at a time. Now and then a shiny one hatches, more often the higher your Spirit Breeding skill."]),
               ("house", "House pets", [
                   "House pets are five lines of everyday pets: a chubby ginger cat, a French bulldog, a Shiba, a Pomeranian and a poodle, each with 3 forms that grow rounder.",
                   "To get one free, finish your class trial, then bring 10 Morningdew Grass to Fran at the spirit shop in Morningdew Village and choose one of the five, once per save. Climbing the Trial Tower with friends can also bring one. To take one home at once, or to have all five, buy them in the Shop in the menu; those do not use up your free choice.",
                   "House pets cannot lay eggs, but they can be traded with friends. Trade for a friend's house pet of the same line and you can use it to strengthen your own: that is how a house pet grows stronger."]),
               ("rare", "Rare, hidden and shiny spirits", [
                   "There are 14 rare spirits, two of each element, that only now and then appear in the wild. They do not evolve, but at Lv.60 they take a second form, “Prime”: 1.3 times the size, base stats +20%, growth +6%, and up to 6 moves.",
                   "Some spirits never walk around on the map: they hide in the fields and jump out after you have walked a while. That is a random encounter, which is not the same as rare; the next section explains it.",
                   "There are 3 hidden spirits, shown as “???” in the guide until you meet them.",
                   "A shiny spirit is a specially rare one: catching it shows “✨ Shiny!”, and a ✨ stays by its name: about 1 in 512 on your first journey, 1 in 384 after that."]),
               ("ambush", "Random encounters: spirits that jump out as you walk", [
                   "A random encounter is one way to meet a spirit. The spirits you can see walking about in the fields start a fight when you touch them. Spirits met in random encounters never show on the map: they hide in the fields and jump out after you have walked a while. A “!” pops up over your head and the fight starts straight away. You can catch them like any other.",
                   "When they happen: only on field maps that have wild spirits, and only while you walk yourself. Talking, menus and standing still do not count. After one, you walk a short way before another can come, then about one for every minute of steady walking. In a party only the leader's steps count, and the whole party fights together.",
                   "Why they exist: none of the spirits below ever walk about on any map. Without random encounters you could never catch the first one, so you could never evolve it or hatch eggs from it, and the Spirit guide would always have a gap. So they hide in the fields of each isle.",
                   "Who hides where — Central Isle: Emberling, Bubbleturt, Sproutfawn; Spring Isle: Sproutfawn, Leafdeer; Summer Isle: Emberling, Bubbleturt; Autumn Isle: Cogling, Windup Bird; Winter Isle: Crystal Bunny, Pengling, Moonlet, Shardling; Forgotten Isle: Shadeball, Starlet Doll. Where an isle has several, one of them is picked at random each time. All three starter spirits (Emberling, Bubbleturt, Sproutfawn) turn up as random encounters, so whichever one you chose as your partner, you can still catch the other two.",
                   "After the main story's epilogue, each of five isles adds a guardian's cub, rarer than the others — Central Isle: Kirin Cub; Spring Isle: Crown Fawn; Summer Isle: Crimson Drakeling; Autumn Isle: Goldfeather Cub; Winter Isle: Crystal Kit.",
                   "Only the spirits listed above are random encounters; their evolved forms are not. Some evolved forms are ordinary wild spirits you can see on later maps (Cogling's evolution, Brasswheel, walks about in the Autumn Isle's Harvest Fields); others can only be had by evolving (Leafdeer's evolution, for one). The Spirit guide says where each one is met.",
                   "A random-encounter spirit is stronger than the wild spirits of the same map: 3 levels higher, with 110% of every stat in the fight. In return, one you catch is better too: its talents are 16–31 (wild ones 0–31) and all its stats are +5%, shown on its spirit page as “Random encounter +5%”. While auto-hunting, the “Rare spirit or random encounter” setting decides whether the hunt stops for one.",
                   "Random does not mean rare. Rare spirits (two of each element) are seen walking on the map, just seldom. Random-encounter spirits are never seen; you meet them by walking. In the Spirit guide, a place marked “(random encounter)” is one of these.",
                   "Tip: one of the Explore skills in Starbud mastery makes random encounters less frequent. If you want more of them, leave it for later."]),
               ("school", "The Spirit School", [
                   "A building at the ranch. Leave a spirit in the Spirit House and send it to school: every battle you win then gives it half of that battle's experience, up to the level of the highest spirit in your party. It charges a fee."]),
               ("awaken", "After Lv.100: awakening", [
                   "A spirit at Lv.100 with bond 1000 can be awakened with Starbud Crystals, up to 5 stars. Each star adds 2% to every stat; at 3 stars you choose a trait (Tough, Swift, Fierce, Mystic or Guard); a 5-star spirit glows as it walks.",
                   "The stars cost 3, 4, 5, 6 and 8 crystals. Starbud Crystals come only from eclipse challenges and from the Trial Tower past floor 100; no shop sells them."]),
               ("eclipse", "After Lv.100: Eclipse", [
                   "Take a Lv.100 party against stronger versions of the Ancient Ruins and the four Season Beasts (spring, summer, autumn and winter). There are ten levels, opened one at a time: win a level to open the next. Each level gives foes +12% HP and +6% damage, and nothing can be caught.",
                   "The reward is Starbud Crystals: each win gives about as many as the Eclipse level (one more against a Season Beast), from 1–2 at Eclipse 1 to 10–11 at Eclipse 10. From Eclipse 6 you also get Ancient Essence (two from Eclipse 9), which raises a legendary piece to Ancient quality.",
                   "Pick the level under Starbud Growth › Eclipse at the Adventurers' Guild. The level you pick also applies to the Trial Tower past floor 100, where every fifth floor gives Starbud Crystals, more the higher the Eclipse level (up to 4). When playing together, the host can open \"Co-op challenge: Eclipse\" for the whole party.",
                   "Opens once Chapter 12, Tell It to the Moon, is finished in a later telling (open The Book of Tales). In the first telling, Starbud Crystals can already be found from floor 101 of the Trial Tower up."]),
           ]},
    "ja": {"title": "星霊の育て方", "desc": "星芽の物語の星霊の育て方。バッグ、なかよし度、進化、技、強化、タマゴ、家ペット、レアと色違いの星霊、Lv.100からの覚醒まで。",
           "lede": "星霊を捕まえたら、そこからが本番。ごはんや進化、新しい技から、強化とタマゴ、Lv.100からの覚醒まで、星霊を強くする方法をこのページにまとめました。",
           "top": "上へ戻る",
           "sections": [
               ("bag", "バッグと牧場", [
                   "星霊バッグは最初15枠。前の5匹が戦闘メンバー、残りは控えです。メニューの「ショップ」で一度に50枠まで広げられます。これまでにゴールドで増やした枠はそのまま残ります。バッグがいっぱいだと新しい星霊は捕まえられませんが、牧場には無料で預けられます。",
                   "控えの星霊と入れかえられるのは町の中だけ。野外では前の5匹の順番だけ変えられます。",
                   "使わない星霊は牧場の「星霊の小屋」にあずけられます。何匹でもOKで、バッグの枠は使いません。朝露村のミルにたくすこともできます。ミルがその子にぴったりの場所を見つけて、お礼に少しゴールドをくれます。たくした星霊はもどってきません。"]),
               ("bond", "なかよし度、きもち、名前", [
                   "おやつをあげたり、いっしょに戦闘に勝ったりすると、なかよし度が上がります（最大1000）。高いほど攻撃と魔攻が強くなり（最大+5%）、進化、騎乗（300）、覚醒の条件にもなります。牧場の家具、料理、心得の書「親和」でもっと早く上がります。",
                   "星霊にはきもちがあり、60がふつう。高いほど戦闘で強く（最大+20%）、低いほど弱くなります。宿屋で休んだり、ごはんをあげたりすると元気になります。",
                   "メニューの「星霊」ページで、星霊に名前をつけられます（8文字まで）。"]),
               ("evolve", "進化と技", [
                   "レベルとなかよし度がそろうと進化できます（進化の結晶などの道具がいる子も）。進化できるときは「星霊」ページの名前の横に表示が出ます。星霊ごとの条件は「星霊図鑑」にあります。",
                   "星霊が覚えられる技は4つまで。星明かりの王都の本屋フェルナンや、天空の古城のオミが売る技の書で新しい技を教えられます（二人の品ぞろえはちがいます）。新しい技は最後の技と入れかわり、忘れた技はあとで「星霊」ページで思い出せます。",
                   "首輪、お守り、小物は星霊の装備。能力が上がり、属性つきのものもあります。"]),
               ("plus", "星霊の強化", [
                   "2匹目以降に捕まえた星霊で、同じ進化系統の星霊を強化できます。1段階ごとに全能力+3%、装備と同じく最大+10。",
                   "成功率は、+1が必ず成功、+2が90%、+3が75%、+4が60%、+5が45%、+6が35%、+7が25%、+8が15%、+9が10%、+10はたった5%。成功しても失敗しても、素材にした星霊はいなくなります。失敗しても強化段階は下がりません。",
                   "メニューの「星霊」ページで星霊を選んで「強化」。バッグの「星霊」タブからもできます。いまの+Nと「強化できる」が表示され、「同じ系統」や「レベル」で並べかえて、そのまま強化できます。",
                   "自分でふ化させた星霊も素材にできます。レア星霊も同じです。"]),
               ("hatch", "タマゴ", [
                   "第4章を終えると、牧場のふ化小屋がひらきます。Lv.15以上、なかよし度100以上の星霊を2匹えらんで300ゴールドはらうと、タマゴがもらえます。生まれるのは、どちらかの進化系統の最初の姿です。",
                   "生まれた星霊は、能力ごとに半分の確率で親の良いほうを受けつぐので、たいてい野生の子より少し強くなります。そのあと強化にも使えます。",
                   "血脈：両親の強化が高いほど、子は強く生まれます。両親の強化段階の合計が+1ごとに、子の全能力+0.25%（+10どうしなら+5%）、良い素質を受けつぐ確率も+2.5%（+10どうしなら必ず）。強化段階そのものは受けつがれず、子は+0から始まります。",
                   "タマゴは戦闘に勝つたびに育ち、だいたい8回で生まれます。ふ化小屋に置けるのは2個まで。ときどき色違いが生まれ、「星霊の育成」のスキルが高いほど出やすくなります。"]),
               ("house", "家ペット", [
                   "家ペットは、身近なペット5系統。ぽっちゃり茶トラ、フレンチブルドッグ、柴犬、ポメラニアン、プードルで、それぞれ3つの姿があり、育つほど丸くなります。",
                   "無料でもらう方法：転職の試練のあと、朝露村の星霊用品店のフランに朝露草を10本わたすと、5匹から1匹選べます（セーブデータごとに1回）。友だちと試練の塔にのぼっても出会えることがあります。すぐに連れて帰りたいとき、5匹そろえたいときは、メニューの「ショップ」で買えます。買った家ペットは無料の1回には数えません。",
                   "家ペットはタマゴを作れませんが、友だちと交換できます。友だちの同じ系統の家ペットと交換すれば、自分の家ペットの強化に使えます。これが家ペットを強くする方法です。"]),
               ("rare", "レア、隠し、色違いの星霊", [
                   "レア星霊は各属性2種ずつ、全部で14種。野外でたまにしか現れません。進化はしませんが、Lv.60で第二形態「極・」になります。体が1.3倍、基礎能力+20%、成長+6%、技は6つまで覚えられます。",
                   "マップの上を歩いていない星霊もいます。野外に隠れていて、しばらく歩くと飛び出してきます。これがランダムエンカウントで、レアとは別のものです。くわしくは次の節で。",
                   "隠し星霊は3種。出会うまで図鑑では「？？？」のままです。",
                   "色違いの星霊はとてもめずらしい個体です。捕まえると「✨色違い！」と出て、そのあとも名前の横に✨がつきます。1回目の旅ではだいたい512匹に1匹、2回目からは384匹に1匹です。"]),
               ("ambush", "ランダムエンカウント：歩いていると飛び出してくる星霊", [
                   "ランダムエンカウントは星霊との出会い方のひとつです。野外のマップを歩き回っている、目に見える星霊は、ぶつかると戦闘になります。ランダムエンカウントの星霊はマップに姿を見せません。野外に隠れていて、しばらく歩くと急に飛び出してきます。頭の上に「！」が出て、そのまま戦闘になり、ふつうどおり捕まえられます。",
                   "出会えるとき：野生の星霊がいる野外のマップだけで、自分で歩いているときだけ数えます。会話、メニュー、立ち止まっている間は数えません。一度出会ったあとは少し歩くまで出ず、そのあとはだいたい1分歩き続けると1回です。パーティではリーダーの歩数だけを数え、全員で一緒に戦います。",
                   "なぜあるのか：下の星霊は、どのマップでも歩いている姿が見られません。ランダムエンカウントがなければ最初の1匹が捕まえられず、進化もタマゴもできないので、図鑑がいつまでも埋まりません。そこで各島の野外に隠れています。",
                   "島ごとの星霊——中央島：エンエンリュウ、アワガメ、メバエジカ／春の島：メバエジカ、アオバジカ／夏の島：エンエンリュウ、アワガメ／秋の島：ハグルマン、ぜんまい鳥／冬の島：ヒョウショウウサギ、ペンギッコ、ツキッコ、ショウセッキ／忘れられた島：シャドーボール、ほし人形。何種類かいる島では、毎回そのうち1種がランダムで出ます。最初の3匹の星霊（エンエンリュウ、アワガメ、メバエジカ）はどれもランダムエンカウントで出てくるので、最初にどれを相棒に選んでも、ほかの2匹も捕まえられます。",
                   "メインストーリーの終章のあとは、5つの島に守護獣の子どもが加わります。ほかより出にくいです——中央島：キリンッコ／春の島：ハナカンムリジカ／夏の島：セキエンリュウッコ／秋の島：キンバネジシッコ／冬の島：ヒョウショウコ。",
                   "ランダムエンカウントなのは上の星霊だけで、進化した姿はちがいます。進化形には、あとのマップでふつうに歩いている野生の星霊もいます（ハグルマンの進化形ドウリンジュウは、秋の島・豊作の畑で見られます）。進化でしか手に入らないものもいます（アオバジカの進化形など）。どこで出会えるかは「星霊図鑑」に書いてあります。",
                   "ランダムエンカウントの星霊は、同じマップの野生の星霊より強いです。レベルが3高く、戦闘中の能力はすべて110%です。そのかわり、捕まえた星霊も優秀です。資質が16〜31（野生は0〜31）で、全能力が+5%。星霊のページに「ランダムエンカウント +5%」と表示されます。放置狩り中にランダムエンカウントが出たときは、放置狩りの設定「レア星霊・ランダムエンカウント」に従って止まるか続けます。",
                   "ランダムエンカウント＝レアではありません。レア星霊（各属性2種）はマップを歩いている姿が見えます。めったに出てこないだけです。ランダムエンカウントの星霊は見えず、歩いて出会うしかありません。「星霊図鑑」で出現場所に「（ランダムエンカウント）」とあるのがそれです。",
                   "ヒント：星芽熟練度の「探検」には、ランダムエンカウントを減らす項目があります。たくさん出会いたいなら、後回しにしましょう。"]),
               ("school", "星霊学校", [
                   "牧場にある施設です。星霊を星霊の小屋にあずけて学校に通わせると、きみが戦闘に勝つたびにその戦闘の経験値の半分をもらえます。パーティでいちばん高いレベルの星霊までしか上がりません。授業料がかかります。"]),
               ("awaken", "Lv.100から：覚醒", [
                   "Lv.100でなかよし度1000の星霊は、星芽の結晶で覚醒できます（最大5つ星）。星1つごとに全能力+2%。3つ星で特性を1つ選べます（堅毅・迅捷・強襲・霊力・守護）。5つ星の星霊は歩くと光ります。",
                   "必要な星芽の結晶は、星ごとに3・4・5・6・8個。星芽の結晶は星食チャレンジと試練の塔の100階より上でしか手に入らず、お店では売っていません。"]),
               ("eclipse", "Lv.100から：星食チャレンジ", [
                   "Lv.100のパーティで、強くなった太古の遺跡と四季の神獣（春・夏・秋・冬）に挑みます。難易度は1〜10で、ひとつずつ解放：その難易度に勝つと次が開きます。1段階ごとに敵のHP+12%、ダメージ+6%、捕獲はできません。",
                   "報酬は星芽の結晶：1回勝つごとに、星食の難易度とほぼ同じ数（四季の神獣なら1個多い）。星食1で1〜2個、星食10で10〜11個。星食6以上では太古のエッセンス（星食9以上は2個）も手に入り、伝説の装備を太古の品質に上げられます。",
                   "難易度は冒険者ギルドの「星芽の成長 › 星食チャレンジ」で選びます。選んだ難易度は試練の塔の101階から上にも使われ、5階ごとに星芽の結晶がもらえます（難易度が高いほど多く、最大4個）。通信プレイでは、ホストが「協力チャレンジ：星食」を開いてみんなで挑めます。",
                   "解放条件：2周目以降（物語の書を開く）で第十二章「月に話して」をクリア。1周目でも、試練の塔の101階から上で星芽の結晶が手に入ります。"]),
           ]},
    "ko": {"title": "성령 키우기", "desc": "별싹 이야기의 성령 키우는 법. 가방, 친밀도, 진화, 기술, 강화, 알, 반려동물, 희귀·이로치 성령, Lv.100 이후의 각성까지.",
           "lede": "성령을 포획하는 건 시작일 뿐입니다. 먹이 주기와 진화, 새 기술부터 강화와 알, Lv.100 이후의 각성까지 성령을 강하게 만드는 방법을 이 페이지에 모았습니다.",
           "top": "위로",
           "sections": [
               ("bag", "가방과 목장", [
                   "성령 가방은 처음에 15칸입니다. 앞의 5마리가 전투 파티, 나머지는 예비입니다. 메뉴의 「상점」에서 한 번에 50칸까지 넓힐 수 있습니다. 전에 골드로 늘린 칸은 그대로 남습니다. 가방이 가득 차면 새 성령을 포획할 수 없지만, 목장에는 무료로 맡길 수 있습니다.",
                   "예비 성령은 마을 안에서만 파티에 넣을 수 있습니다. 야외에서는 앞의 5마리 순서만 바꿀 수 있습니다.",
                   "쓰지 않는 성령은 목장의 「성령 오두막」에 맡길 수 있습니다. 몇 마리든 괜찮고 가방 칸을 쓰지 않습니다. 아침이슬 마을의 미루에게 맡길 수도 있습니다. 미루가 그 아이에게 맞는 곳을 찾아 주고, 고마움의 표시로 골드를 조금 줍니다. 맡긴 성령은 되돌려 받을 수 없습니다."]),
               ("bond", "친밀도, 기분, 이름", [
                   "간식을 주거나 함께 전투에서 이기면 친밀도가 오릅니다(최대 1000). 높을수록 공격과 마법 공격이 강해지고(최대 +5%), 진화, 탑승(300), 각성의 조건이기도 합니다. 목장의 가구, 요리, 심득서 「친화」로 더 빨리 오릅니다.",
                   "성령마다 기분이 있고 60이 보통입니다. 높을수록 전투에서 강하고(최대 +20%) 낮을수록 약해집니다. 여관에서 쉬거나 먹이를 주면 기분이 좋아집니다.",
                   "메뉴의 「성령」 페이지에서 성령에게 이름을 붙일 수 있습니다(8글자까지)."]),
               ("evolve", "진화와 기술", [
                   "레벨과 친밀도가 차면 진화할 수 있습니다(진화의 결정 같은 도구가 필요한 성령도 있습니다). 진화할 수 있으면 「성령」 페이지의 이름 옆에 표시됩니다. 성령마다의 조건은 「성령 도감」에 있습니다.",
                   "성령은 기술을 4개까지 배웁니다. 별빛 왕성의 서적상 페르난이나 하늘의 고성의 오미가 파는 기술서로 새 기술을 가르칠 수 있습니다(두 사람이 파는 책은 다릅니다). 새 기술은 마지막 기술과 바뀌고, 잊은 기술은 나중에 「성령」 페이지에서 다시 떠올릴 수 있습니다.",
                   "목걸이, 부적, 장신구는 성령의 장비입니다. 능력치가 오르고, 속성이 붙은 것도 있습니다."]),
               ("plus", "성령 강화", [
                   "두 번째로 포획한 성령으로 같은 진화 계통의 성령을 강화할 수 있습니다. 한 단계마다 모든 능력치 +3%, 장비와 같이 최대 +10입니다.",
                   "성공률은 +1은 반드시 성공, +2는 90%, +3은 75%, +4는 60%, +5는 45%, +6은 35%, +7은 25%, +8은 15%, +9는 10%, +10은 겨우 5%입니다. 성공하든 실패하든 재료로 쓴 성령은 떠납니다. 실패해도 강화 단계는 내려가지 않습니다.",
                   "메뉴의 「성령」 페이지에서 성령을 고르고 「강화」를 누르세요. 가방의 「성령」 탭에서도 할 수 있습니다. 지금의 +N과 「강화 가능」이 표시되고, 「같은 계열」이나 「레벨」로 정렬해서 바로 강화할 수 있습니다.",
                   "직접 부화시킨 성령도 재료로 쓸 수 있습니다. 희귀 성령도 마찬가지입니다."]),
               ("hatch", "알", [
                   "제4장을 마치면 목장의 부화장이 열립니다. Lv.15 이상, 친밀도 100 이상인 성령 두 마리를 고르고 300골드를 내면 알을 받습니다. 태어나는 건 둘 중 한쪽 진화 계통의 첫 번째 모습입니다.",
                   "태어난 성령은 능력치마다 절반의 확률로 부모 중 좋은 쪽을 물려받기 때문에, 보통 야생보다 조금 강합니다. 그 뒤 강화에도 쓸 수 있습니다.",
                   "혈맥: 부모의 강화가 높을수록 새끼가 강하게 태어납니다. 부모 강화 단계의 합이 +1마다 새끼의 모든 능력치 +0.25%(+10 둘이면 +5%), 좋은 자질을 물려받을 확률도 +2.5%(+10 둘이면 반드시)입니다. 강화 단계 자체는 물려받지 않고, 새끼는 +0부터 시작합니다.",
                   "알은 전투에서 이길 때마다 자라서 8번쯤 이기면 태어납니다. 부화장에는 알을 2개까지 둘 수 있습니다. 가끔 이로치가 태어나며, 「성령 육성」 스킬이 높을수록 잘 나옵니다."]),
               ("house", "반려동물", [
                   "반려동물은 주변에서 흔히 보는 애완동물 5계통입니다. 통통한 치즈 고양이, 프렌치 불도그, 시바견, 포메라니안, 푸들이며 각각 3가지 모습이 있고 클수록 동글동글해집니다.",
                   "무료로 얻는 방법: 전직 시련을 마친 뒤 아침이슬 마을 성령 용품점의 프랑에게 아침이슬풀 10개를 가져다주면 다섯 마리 중 한 마리를 고를 수 있습니다(저장 데이터마다 한 번). 친구와 함께 시련의 탑을 오르다 만날 수도 있습니다. 바로 데려오고 싶거나 다섯 마리를 모두 갖고 싶다면 메뉴의 「상점」에서 살 수 있습니다. 산 반려동물은 무료 선택 횟수에 들어가지 않습니다.",
                   "반려동물은 알을 만들 수 없지만 친구와 교환할 수 있습니다. 친구의 같은 계통 반려동물과 교환하면 내 반려동물 강화에 쓸 수 있습니다. 이것이 반려동물을 강하게 만드는 방법입니다."]),
               ("rare", "희귀, 숨겨진, 이로치 성령", [
                   "희귀 성령은 속성마다 2종씩 모두 14종으로, 야외에서 가끔만 나타납니다. 진화하지 않지만 Lv.60에 제2형태 「극・」이 됩니다. 몸이 1.3배, 기초 능력치 +20%, 성장 +6%이고 기술을 6개까지 배웁니다.",
                   "맵 위를 돌아다니지 않는 성령도 있습니다. 야외에 숨어 있다가 한참 걸으면 튀어나오는데, 이것이 무작위 조우이며 희귀와는 다릅니다. 자세한 설명은 다음 절에 있습니다.",
                   "숨겨진 성령은 3종이며, 만나기 전까지 도감에 「？？？」로 나옵니다.",
                   "이로치 성령은 아주 드문 특별한 개체입니다. 포획하면 「✨이로치!」가 뜨고, 그 뒤로도 이름 옆에 ✨가 붙습니다. 첫 번째 여행에서는 약 512마리 중 1마리, 두 번째부터는 384마리 중 1마리입니다."]),
               ("ambush", "무작위 조우: 걷다 보면 튀어나오는 성령", [
                   "무작위 조우는 성령을 만나는 방법 중 하나입니다. 야외 맵을 돌아다니는, 눈에 보이는 성령은 부딪히면 전투가 시작됩니다. 무작위 조우 성령은 맵에 나타나지 않습니다. 야외에 숨어 있다가 한참 걸으면 갑자기 튀어나옵니다. 머리 위에 「!」가 뜨고 바로 전투가 시작되며, 다른 성령처럼 포획할 수 있습니다.",
                   "만나는 때: 야생 성령이 있는 야외 맵에서만, 직접 걸을 때만 셉니다. 대화, 메뉴, 가만히 서 있는 동안은 세지 않습니다. 한 번 만난 뒤에는 조금 걸어야 다시 나오고, 그다음에는 대략 1분 동안 계속 걸으면 한 번 나옵니다. 파티에서는 리더의 걸음만 세며, 만나면 파티 전원이 함께 싸웁니다.",
                   "왜 있나요: 아래 성령들은 어느 맵에서도 돌아다니는 모습을 볼 수 없습니다. 무작위 조우가 없으면 첫 마리를 잡을 수 없어 진화도 알 부화도 못 하고, 도감이 영영 채워지지 않습니다. 그래서 섬마다 야외에 숨어 있습니다.",
                   "섬별 성령 — 중앙섬: 활활용, 거품거북, 새싹사슴 / 봄 섬: 새싹사슴, 푸른잎사슴 / 여름 섬: 활활용, 거품거북 / 가을 섬: 톱니돌이, 태엽새 / 겨울 섬: 얼음토끼, 펭귄돌이, 달토리, 수정돌이 / 잊힌 섬: 섀도볼, 꼬마별 인형. 여러 종이 있는 섬에서는 매번 그중 한 종이 무작위로 나옵니다. 처음 세 성령(활활용, 거품거북, 새싹사슴)은 모두 무작위 조우로 나오므로, 처음에 어느 성령을 동료로 골랐든 나머지 두 마리도 잡을 수 있습니다.",
                   "메인 스토리 종장 이후에는 다섯 섬에 수호수의 새끼가 더해지며, 다른 성령보다 드물게 나옵니다 — 중앙섬: 기린돌이 / 봄 섬: 화관사슴 / 여름 섬: 적염 아기용 / 가을 섬: 금깃사자새끼 / 겨울 섬: 얼음여우새끼.",
                   "무작위 조우인 것은 위의 성령들뿐이고, 진화한 모습은 아닙니다. 진화형 중에는 뒤쪽 맵에서 보이는 평범한 야생 성령도 있고(톱니돌이의 진화형 구리바퀴는 가을 섬 · 풍년 밭에서 볼 수 있습니다), 진화로만 얻을 수 있는 것도 있습니다(푸른잎사슴의 진화형 등). 어디서 만나는지는 「성령 도감」에 적혀 있습니다.",
                   "무작위 조우 성령은 같은 맵의 야생 성령보다 강합니다. 레벨이 3 높고, 전투 중 모든 능력치가 110%입니다. 대신 포획한 성령도 더 좋습니다. 자질이 16~31(야생은 0~31)이고 모든 능력치가 +5%이며, 성령 페이지에 「무작위 조우 +5%」라고 표시됩니다. 자동 사냥 중 무작위 조우가 나오면, 자동 사냥 설정의 「희귀 성령·무작위 조우」에 따라 멈추거나 계속합니다.",
                   "무작위 조우는 희귀와 다릅니다. 희귀 성령(속성마다 2종)은 맵에서 돌아다니는 모습이 보이고, 다만 드물게 나올 뿐입니다. 무작위 조우 성령은 보이지 않아서 걸어 다니며 만나야 합니다. 「성령 도감」에서 출현 장소 뒤에 「(무작위 조우)」라고 적힌 것이 그렇습니다.",
                   "팁: 성아 숙련도의 「탐험」에는 무작위 조우를 줄이는 항목이 있습니다. 많이 만나고 싶다면 나중에 찍으세요."]),
               ("school", "성령 학교", [
                   "목장에 있는 시설입니다. 성령을 성령 오두막에 맡기고 학교에 보내면, 네가 전투에서 이길 때마다 그 전투 경험치의 절반을 받습니다. 파티에서 가장 레벨이 높은 성령까지만 오릅니다. 수업료가 듭니다."]),
               ("awaken", "Lv.100 이후: 각성", [
                   "Lv.100에 친밀도 1000인 성령은 별싹 결정으로 각성할 수 있습니다(최대 5성). 별 하나마다 모든 능력치 +2%. 3성에서 특성을 하나 고릅니다(견고·신속·강습·영력·수호). 5성 성령은 걸을 때 빛납니다.",
                   "별마다 필요한 별싹 결정은 3·4·5·6·8개입니다. 별싹 결정은 성식 도전과 시련의 탑 101층 이상에서만 얻을 수 있고, 상점에서는 팔지 않습니다."]),
               ("eclipse", "Lv.100 이후: 성식 도전", [
                   "Lv.100 파티로 강해진 태고 유적과 사계 신수(봄·여름·가을·겨울)에 도전합니다. 난이도는 1~10이며 한 단계씩 열립니다: 그 단계를 이기면 다음 단계가 열립니다. 단계마다 적의 HP +12%, 피해 +6%, 포획은 할 수 없습니다.",
                   "보상은 별싹 결정: 한 번 이길 때마다 성식 단계와 거의 같은 수(사계 신수는 1개 더)를 받습니다. 성식 1은 1~2개, 성식 10은 10~11개. 성식 6 이상은 태고의 정수(성식 9 이상은 2개)도 주며, 전설 장비를 태고 품질로 올릴 수 있습니다.",
                   "난이도는 모험가 길드의 '별싹 성장 › 성식 도전'에서 고릅니다. 고른 난이도는 시련의 탑 101층 이상에도 적용되어, 5층마다 별싹 결정을 받습니다(단계가 높을수록 많이, 최대 4개). 통신 플레이에서는 호스트가 '협력 도전: 성식'을 열어 함께 도전할 수 있습니다.",
                   "개방 조건: 2회차 이후(이야기의 책 펼치기)에 제12장 '달에게 말해 줘'를 클리어. 1회차에도 시련의 탑 101층부터 별싹 결정을 얻을 수 있습니다."]),
           ]},
}

# ---------------------------------------------------------------- life and crafting
LIFE_T = {
    "zh": {"title": "生活與製作", "desc": "星芽の物語的生活技能：採集、釣魚、農耕、烹飪、製藥、鍛造、裁縫、工藝與寵物培育，自己做裝備的品質，以及牧場。",
           "lede": "冒險之外，還可以採集、釣魚、種田，把素材做成料理、藥水、裝備和家具。生活技能不用拜師，打開選單的「生活」就能開始；做得越多等級越高，能做的東西也越多。",
           "top": "回到上面",
           "sections": [
               ("skills", "十一種生活技能", [
                   "採集類：採礦、伐木、採藥、釣魚、農耕。製作類：烹飪、製藥、鍛造、裁縫、工藝。還有寵物培育（孵蛋）。",
                   "每一種技能最高 Lv.60。用得越多經驗越多，等級在選單「生活」頁看得到。心得書「巧手」「鍛造」能讓製作經驗多 20%。"]),
               ("gather", "採集", [
                   "野外有礦石、木材和藥草的採集點。走到旁邊，右下的按鈕會變成「採集」，點一下就能拿到素材。採過的點 1 分鐘後就會長回來。釣點可以在原地一直釣。",
                   "每座島有自己的素材，例如春島的礦石、冬島的木材；配方會寫要哪一座島的哪一種素材。打倒野生星靈也會掉藥草和木材。",
                   "心得書「採集」讓採集時多拿一份的機率 +30%。"]),
               ("fishing", "釣魚", [
                   "要有釣竿，走到野外有魚影的水邊就能釣。",
                   "按住「拋竿」蓄力、放開甩竿；浮標被拉下去、頭上冒出「！」時快拉竿。收線時按住讓綠框往上、放開往下，把亂竄的魚框住，進度滿了就釣起來。完美拋竿更容易遇到稀有的魚。"]),
               ("craft", "製作", [
                   "打開選單的「生活」→「料理與製作」，在哪裡都能做。上方選一種技能，下面列出配方和需要的素材，素材夠就能做。",
                   "烹飪：做料理，吃了之後接下來幾場戰鬥有加成。製藥：做回復藥和魔力藥水。鍛造：做武器和重型防具。裁縫：做輕型防具和星靈的項圈、護符。工藝：做家具和飾品。",
                   "每一種製作技能從 Lv.0 就有第一階的配方，等級越高開放越多。"]),
               ("gear", "自己做裝備", [
                   "鍛造、裁縫和工藝可以做出每一個等級的武器和防具，從新手裝備一路到最高等級。",
                   "做出來的裝備可能比普通的更好：精良（能力 ×1.08）、稀有（×1.15）、史詩（×1.25）。技能等級剛好達到配方要求時，機率是精良 15%、稀有 4%、史詩 0.5%；每比配方高 1 級，機率再提高一點，最多高 30 級時是精良 30%、稀有 16%、史詩 3.5%。",
                   "自己做的裝備也能強化到 +10，用不到時可以分解成星芽碎片。"]),
               ("ranch", "牧場", [
                   "星光王城旁邊有你自己的牧場。",
                   "農田：4 塊田，把背包裡的藥草類素材種下去，大約 8 分鐘（遊戲進行的時間）就能收成，每塊收 3 份以上，農耕等級越高收越多。",
                   "家具：最多擺 12 件。家具會提高舒適度，星靈每打贏一場多得一些親密度。家具可以用工藝自己做，也可以買。",
                   "孵蛋屋（第四章之後）、星靈學校和星靈打工也都在牧場，請看「星靈養成」和「星靈打工」。"]),
           ]},
    "en": {"title": "Life and crafting", "desc": "Life skills in Starbud Chronicles: gathering, fishing, farming, cooking, alchemy, smithing, tailoring, crafting and spirit breeding, the quality of gear you make, and the ranch.",
           "lede": "Away from adventuring you can gather, fish and farm, and turn what you find into dishes, potions, gear and furniture. Life skills need no teacher: open Life in the menu and start. The more you make, the higher the level, and the more you can make.",
           "top": "Back to the top",
           "sections": [
               ("skills", "Eleven life skills", [
                   "Gathering: mining, logging, herbalism, fishing and farming. Making: cooking, alchemy, smithing, tailoring and crafting. And spirit breeding (eggs).",
                   "Every skill goes up to Lv.60. Use it to gain experience; the Life page of the menu shows the levels. The Deft Hands and Smithing insight books add 20% to crafting experience."]),
               ("gather", "Gathering", [
                   "Fields have gathering spots for ore, wood and herbs. Walk up to one and the button at the bottom right becomes Gather. A spot you have gathered from grows back after one minute. At a fishing spot you can keep fishing where you stand.",
                   "Every isle has its own materials, such as Spring Isle ore or Winter Isle wood; a recipe says which isle's material it needs. Wild spirits drop herbs and wood too.",
                   "The Gathering insight book adds 30% to the chance of an extra one."]),
               ("fishing", "Fishing", [
                   "You need a fishing rod. Go to water in the wild where fish shadows show.",
                   "Hold Cast to power up and let go to throw. When the float is pulled under and a “!” pops up, strike. While reeling, hold to raise the green box and let go to lower it, keeping the darting fish inside until the bar fills. A perfect cast makes rare fish likelier."]),
               ("craft", "Making things", [
                   "Open Life → Cooking & Crafting in the menu; it works anywhere. Choose a skill at the top: the recipes and their materials are listed below, and you can make anything you have the materials for.",
                   "Cooking makes dishes that help for the next few battles. Alchemy makes healing and mana potions. Smithing makes weapons and heavy armour. Tailoring makes light armour and spirit collars and charms. Crafting makes furniture and accessories.",
                   "Every making skill has its first recipes at Lv.0, and more open as the level rises."]),
               ("gear", "Making your own gear", [
                   "Smithing, tailoring and crafting make weapons and armour of every level, from a beginner's sword to the very top.",
                   "What you make can come out better than common: Fine (stats ×1.08), Rare (×1.15) or Epic (×1.25). With your skill exactly at the recipe's level the chances are 15% Fine, 4% Rare and 0.5% Epic; each level above it raises them a little, up to 30% Fine, 16% Rare and 3.5% Epic at 30 levels above.",
                   "Gear you made can be strengthened to +10 like any other, and taken apart into Starbud shards when you no longer need it."]),
               ("ranch", "The ranch", [
                   "Your own ranch is next to the Starlight Capital.",
                   "Fields: 4 plots. Plant herbs from your bag and harvest them after about 8 minutes of play: 3 or more from each plot, more as your farming level rises.",
                   "Furniture: up to 12 pieces. Furniture adds comfort, and your spirits gain a little more bond with every battle won. Make it with crafting, or buy it.",
                   "The hatchery (after Chapter 4), the Spirit School and the gathering crew are at the ranch too: see Raising spirits and Gathering crew."]),
           ]},
    "ja": {"title": "生活と製作", "desc": "星芽の物語の生活スキル。採集、釣り、畑、料理、調合、鍛冶、裁縫、工芸、星霊の育成、自分で作る装備の品質、そして牧場。",
           "lede": "冒険のあいまに、採集や釣り、畑仕事をして、集めた素材を料理や薬、装備、家具に変えられます。生活スキルは弟子入り不要。メニューの「生活」をひらけば始められます。たくさん作るほどレベルが上がり、作れるものも増えます。",
           "top": "上へ戻る",
           "sections": [
               ("skills", "11の生活スキル", [
                   "採集系：採掘、木こり、薬草採り、釣り、薬草栽培。製作系：料理、調合、鍛冶、裁縫、工芸。それから星霊の育成（タマゴ）。",
                   "どのスキルも最大Lv.60。使うほど経験値がたまり、レベルはメニューの「生活」ページで見られます。心得の書「器用な手」「鍛冶」で製作の経験値が20%増えます。"]),
               ("gather", "採集", [
                   "野外には鉱石、木材、薬草の採集ポイントがあります。近くに行くと右下のボタンが「採集」に変わり、タップすると素材が手に入ります。採ったポイントは、1分たつとまた採れます。釣り場では、その場で続けて釣れます。",
                   "島ごとに素材がちがいます（春の島の鉱石、冬の島の木材など）。レシピには、どの島のどの素材がいるか書いてあります。野生の星霊も薬草や木材を落とします。",
                   "心得の書「採集」で、1個多くもらえる確率が+30%になります。"]),
               ("fishing", "釣り", [
                   "釣り竿が必要です。野外の、魚の影が見える水辺で釣れます。",
                   "「投げる」を長押しして力をためて、はなすと投げます。ウキがしずんで頭に「！」が出たらすぐに合わせます。巻くときは、押すと緑の枠が上がり、はなすと下がります。にげまわる魚を枠に入れつづけて、ゲージがたまれば釣り上げ。完璧に投げられると、めずらしい魚に会いやすくなります。"]),
               ("craft", "製作", [
                   "メニューの「生活」→「料理と製作」をひらけば、どこでも作れます。上でスキルをえらぶと、下にレシピと必要な素材が出ます。素材がそろえば作れます。",
                   "料理：食べるとこのあと数回の戦闘で効果。調合：回復薬と魔力の薬。鍛冶：武器と重い防具。裁縫：軽い防具と、星霊の首輪やお守り。工芸：家具とアクセサリー。",
                   "どの製作スキルもLv.0から最初のレシピがあり、レベルが上がるほど増えていきます。"]),
               ("gear", "自分で装備を作る", [
                   "鍛冶、裁縫、工芸で、すべてのレベルの武器と防具が作れます。はじめの装備からいちばん上まで。",
                   "作った装備は、ふつうより良くなることがあります。上質（能力×1.08）、レア（×1.15）、エピック（×1.25）。スキルのレベルがレシピの条件ちょうどなら、上質15%、レア4%、エピック0.5%。1レベル上回るごとに少しずつ上がり、30レベル上で上質30%、レア16%、エピック3.5%になります。",
                   "自分で作った装備も+10まで強化でき、いらなくなったら分解して星芽のかけらにできます。"]),
               ("ranch", "牧場", [
                   "星明かりの王都のとなりに、きみだけの牧場があります。",
                   "畑：4区画。バッグの薬草などの素材を植えると、約8分（遊んでいる時間）で収穫でき、1区画で3個以上。薬草栽培のレベルが高いほどたくさんとれます。",
                   "家具：12個まで置けます。家具で快適さが上がり、星霊は戦闘に勝つたびになかよし度が少し多く上がります。工芸で作っても、買ってもOK。",
                   "ふ化小屋（第4章のあと）、星霊学校、星霊のお仕事も牧場にあります。「星霊の育て方」と「星霊のおしごと」を見てください。"]),
           ]},
    "ko": {"title": "생활과 제작", "desc": "별싹 이야기의 생활 스킬. 채집, 낚시, 재배, 요리, 제약, 단조, 재봉, 공예, 성령 육성, 직접 만든 장비의 품질, 그리고 목장.",
           "lede": "모험하는 틈틈이 채집하고 낚시하고 밭을 일구어, 모은 재료로 요리와 물약, 장비, 가구를 만들 수 있습니다. 생활 스킬은 스승이 필요 없습니다. 메뉴의 「생활」을 열면 바로 시작할 수 있습니다. 많이 만들수록 레벨이 오르고 만들 수 있는 것도 늘어납니다.",
           "top": "위로",
           "sections": [
               ("skills", "11가지 생활 스킬", [
                   "채집: 채굴, 벌목, 약초 채집, 낚시, 약초 재배. 제작: 요리, 제약, 단조, 재봉, 공예. 그리고 성령 육성(알).",
                   "모든 스킬은 최대 Lv.60입니다. 쓸수록 경험치가 쌓이고, 레벨은 메뉴의 「생활」 페이지에서 볼 수 있습니다. 심득서 「솜씨 좋은 손」「단조」로 제작 경험치가 20% 늘어납니다."]),
               ("gather", "채집", [
                   "야외에는 광석, 목재, 약초 채집 지점이 있습니다. 가까이 가면 오른쪽 아래 버튼이 「채집」으로 바뀌고, 누르면 재료를 얻습니다. 채집한 지점은 1분이 지나면 다시 자랍니다. 낚시터에서는 그 자리에서 계속 낚을 수 있습니다.",
                   "섬마다 재료가 다릅니다(봄 섬의 광석, 겨울 섬의 목재 등). 레시피에 어느 섬의 어떤 재료가 필요한지 적혀 있습니다. 야생 성령도 약초와 목재를 떨어뜨립니다.",
                   "심득서 「채집」으로 하나 더 얻을 확률이 +30%가 됩니다."]),
               ("fishing", "낚시", [
                   "낚싯대가 필요합니다. 야외에서 물고기 그림자가 보이는 물가에서 낚을 수 있습니다.",
                   "「던지기」를 길게 눌러 힘을 모으고, 떼면 던집니다. 찌가 가라앉고 머리 위에 「！」가 뜨면 바로 당기세요. 감을 때는 누르면 초록 칸이 올라가고 떼면 내려갑니다. 이리저리 도망치는 물고기를 칸 안에 넣어 게이지를 채우면 낚습니다. 완벽하게 던지면 희귀한 물고기를 만나기 쉬워집니다."]),
               ("craft", "제작", [
                   "메뉴의 「생활」→「요리와 제작」을 열면 어디서든 만들 수 있습니다. 위에서 스킬을 고르면 아래에 레시피와 필요한 재료가 나옵니다. 재료가 있으면 만들 수 있습니다.",
                   "요리: 먹으면 이후 몇 번의 전투에서 효과. 제약: 회복약과 마력 물약. 단조: 무기와 무거운 방어구. 재봉: 가벼운 방어구와 성령의 목걸이, 부적. 공예: 가구와 장신구.",
                   "모든 제작 스킬은 Lv.0부터 첫 레시피가 있고, 레벨이 오를수록 늘어납니다."]),
               ("gear", "장비 직접 만들기", [
                   "단조, 재봉, 공예로 모든 레벨의 무기와 방어구를 만들 수 있습니다. 첫 장비부터 가장 높은 레벨까지.",
                   "만든 장비는 보통보다 좋게 나올 때가 있습니다. 고급(능력치 ×1.08), 희귀(×1.15), 에픽(×1.25). 스킬 레벨이 레시피 조건과 딱 같으면 고급 15%, 희귀 4%, 에픽 0.5%이고, 1레벨 높을 때마다 조금씩 올라 30레벨 높으면 고급 30%, 희귀 16%, 에픽 3.5%가 됩니다.",
                   "직접 만든 장비도 +10까지 강화할 수 있고, 필요 없으면 분해해서 별싹 조각으로 바꿀 수 있습니다."]),
               ("ranch", "목장", [
                   "별빛 왕성 옆에 너만의 목장이 있습니다.",
                   "밭: 4칸. 가방의 약초 같은 재료를 심으면 약 8분(플레이한 시간) 뒤에 수확할 수 있고, 한 칸에서 3개 이상 나옵니다. 약초 재배 레벨이 높을수록 더 많이 거둡니다.",
                   "가구: 12개까지 놓을 수 있습니다. 가구는 쾌적함을 높여, 성령이 전투에서 이길 때마다 친밀도가 조금 더 오릅니다. 공예로 만들어도 되고 사도 됩니다.",
                   "부화장(제4장 이후), 성령 학교, 성령 아르바이트도 목장에 있습니다. 「성령 키우기」와 「성령 아르바이트」를 보세요."]),
           ]},
}

# ---------------------------------------------------------------- more game questions (appended to the FAQ page)
FAQ_MORE = {
    "zh": [
        ("旅人是誰？可以一起冒險嗎？", ["旅人是遊戲裡的其他冒險者。他們會在野外打星靈，也會在星光王城的中央大街擺攤，賣你商店買不到的東西；「收購單」是旅人缺素材時貼的，價錢比賣給商店好。",
                                    "在市集的「旅人名冊」可以雇用等級不比你高的旅人，最多 3 位，陪你打滿 40 場戰鬥，回城鎮也不會離開。首領戰和試煉塔都能帶，塔裡每一層算一場；競技場、切磋、轉職試煉和星蝕不能帶。隊伍（玩家加上雇用的旅人）最多 4 人。"]),
        ("試煉塔是什麼？", ["在星光王城的冒險公會。一層一層往上打，每 5 層有守護者，每 10 層是存檔點，輸了會回到存檔點。塔裡不能逃跑，也不能捕捉。",
                         "一共 100 層；打過第 100 層之後還能一直往上爬到 999 層，101 層以上拿得到星芽結晶。",
                         "和朋友連線時，房主可以在房間選「合作挑戰：試煉塔」一起打房主那一層。打贏後，房主和進度在同一層的隊友都升一層；打輸時，同一層的人退回存檔點。打開「自動往上爬」，贏了就會接著打下一層，一個人或組隊都可以。那一層的敵人等級不低於隊伍主角的平均等級時，打贏後每個人各有 5% 的機會帶回一隻稀有星靈：家寵、蓬蓬雲、六翼天使或墮天使。敵人的等級是「層數＋6」，最高 100：隊伍平均 Lv.93 時要第 87 層以上才會掉，平均 Lv.100 時要第 94 層以上。層數不到，打幾次都不會掉。"]),
        ("競技場和 PK 怎麼玩？", ["競技場在冒險公會：選一個等級段，再選一位旅人當對手。對手和你差不多等級或更高，才會計入競技場積分，等級從青銅、白銀、黃金、白金到星鑽。",
                               "在野外或街上遇到旅人，也可以找他切磋。打贏之前用星靈球抓到對手的星靈，那隻就真的歸你；對方的星靈比野生的難抓。和朋友連線時也可以友誼對戰，或 2 對 2。"]),
        ("第二趟旅程（物語之書）是什麼？", ["打完最後一章之後，可以打開物語之書，再走一次故事。這會開一個新的存檔，打完的那個存檔不會動到。",
                                        "可以帶著現在的主角（等級、職業、裝備都留著），敵人會強很多；也可以重新從 Lv.1 開始。不論哪一種，所有星靈、圖鑑、照片、時裝、家具和牧場、收藏品、生活技能，以及試煉塔和競技場的紀錄都會留下來。",
                                        "第二趟的敵人是 1.3 倍強，有只在這時出現的隱藏守護者，通往旭日島和皓月島的路也會打開。"]),
        ("第二趟選「重新出發」有什麼好處？", ["從 Lv.1 重新開始的主角，戰鬥經驗和生活技能經驗都是兩倍，心得也會留著。星靈隨時可以從小屋領回，戰鬥時能力會同步到主角等級 +5，強化、覺醒和招式都不變。",
                                          "每座島多三段只在這個模式出現的主線，走完會遇到那座島專屬的稀有星靈，一共八隻。",
                                          "把這一趟走到最後，主角和星靈的全部能力會永久 +3%，最多累積五趟（+15%），第一、三、五趟各有一個稱號。"]),
        ("第三趟旅程有什麼不一樣？有真結局嗎？", ["有。第二趟走完第十二章之後，在標題畫面那個存檔旁按「翻開物語之書」，就能開始第三趟。一樣會開新的存檔，可以帶著現在的主角（敵人 1.6 倍強），或從 Lv.1 重新出發（1.3 倍）。",
                                              "這一次書頁被風吹亂了：春和冬、夏和秋的天氣和野生星靈都對調。故事全新，要到每座島把書頁找回來，島才會恢復原本的季節，最後會走到只有第三趟才看得到的真結局。結局內容請到遊戲裡看，這裡先不說。",
                                              "找回書頁的島會出現「書頁星靈」，一座島一隻，共四隻，圖鑑裡有自己的一頁。想要更難，翻開時可以加上規則（只帶 3 隻星靈、不能用回復藥、每場只能丟一次球），每加一條，金幣和經驗多 25%。走到真結局，會得到稱號「那一天來的人」，噗星也能換上「夜色說書人」的樣子。"]),
        ("成就和稱號在哪裡看？", ["選單的「圖鑑」頁按「看成就」，一共 46 個（iPhone、iPad 上也會記在 Game Center）。完成的成就可以按「設為稱號」，掛在名字上。"]),
        ("商店賣什麼？", ["打開選單就看得到「商店」。賣的都是買一次就永遠是你的東西，沒有抽獎：家寵（單隻或五隻一套）、蓬蓬雲和兩隻天使（單隻或三隻一套）、把星靈背包從 15 格開到 50 格、把牧場採集隊從 3 隻開到 6 隻。價錢以 App Store 或 Google Play 顯示的為準。",
                        "這些星靈在遊戲裡都免費拿得到：家寵找晨露村的芙蘭；蓬蓬雲在收服過 60 種星靈後，找翠芽草原的小光；兩隻天使跟著晨露村村民的線索找；和朋友連線爬試煉塔也有機會遇到。",
                        "買的星靈是 Lv.1、能力固定，不會是異色。每個存檔都能各領一次。換手機或重裝時，在商店按「恢復購買」就會回來。未成年的朋友，買之前請先問過家長。"]),
        ("虛寶碼怎麼用？", ["打開選單的「設定」，按「虛寶碼」旁的「輸入」，貼上碼就能領獎勵。虛寶碼會在粉絲專頁的活動免費送。iPhone 和 iPad 版沒有虛寶碼；家寵和蓬蓬雲不用碼也能在遊戲裡免費拿到，請看「商店賣什麼？」。"]),
        ("Lv.100 之後還能變強嗎？", ["可以。Lv.100 之後的經驗會變成「星芽熟練度」，每升一級得到 1 點，到冒險公會分配到探險、生活、星靈、戰鬥四區。",
                                  "星靈可以覺醒到 5 星（請看「星靈養成」）。主角可以在冒險公會換成別的職業並精通它，精通到 10 會得到那個職業的印記，八個職業都精通會得到稱號「萬象旅人」。",
                                  "還有星蝕挑戰（難度 1～10）。和等級比你低的朋友一起玩時，可以把等級同步成房主的等級，幫忙還能拿到引導者點數。"]),
    ],
    "en": [
        ("Who are the travellers? Can they join me?", ["Travellers are the world's other adventurers. They hunt spirits in the fields and run stalls on the Central Street of the Starlight Capital, selling things the shops do not have. Their buying notices, posted when they need materials, pay better than a shop does.",
                                                        "From the Travelers list at the market you can hire travellers no higher in level than you, up to 3, to fight beside you for 40 battles; going back to a town does not end it. They come along to bosses and the Trial Tower, where each floor counts as one battle, but not to the Arena, duels, advancement trials or the Eclipse. A party (players and hired travellers) holds up to 4."]),
        ("What is the Trial Tower?", ["It is at the Adventurers' Guild in the Starlight Capital. Fight your way up floor by floor: every 5th floor has a guardian and every 10th is a checkpoint you return to if you lose. You cannot run or catch spirits in the tower.",
                                      "There are 100 floors; once floor 100 is cleared you can keep climbing to floor 999, and from floor 101 up you find Starbud Crystals.",
                                      "When linked with friends, the host can pick Co-op challenge: Trial Tower in the room to fight the host's floor together. A win moves the host, and every friend who was on that same floor, up one; after a loss those on that floor go back to the checkpoint. Turn on Auto-climb and the next floor starts by itself after each win, alone or in a party. When that floor's foes are at least the average level of the party's heroes, each player has a 5% chance after a win of a rare spirit: a house pet, the Puffcloud, the Six-Winged Seraph or the Fallen Angel. The foes' level is the floor number plus 6, up to 100: a party averaging Lv.93 needs floor 87 or higher, and one averaging Lv.100 needs floor 94 or higher. Below that floor, no number of wins will bring one."]),
        ("How do the Arena and duels work?", ["The Arena is at the Adventurers' Guild: choose a level band, then a traveller to face. Only opponents about your level or higher count toward your Arena points, which rank you from Bronze through Silver, Gold and Platinum to Star Diamond.",
                                              "You can also challenge travellers you meet in the fields or the street. Catch a foe's spirit with a ball before you win and it is really yours, though a trainer's spirit is harder to catch than a wild one. With friends you can hold friendly matches, or fight two against two."]),
        ("What is the second journey (the Book of Tales)?", ["After the last chapter you can open the Book of Tales and live the story again. It starts a new save; the finished one is never touched.",
                                                             "Take your hero as they are (level, class and gear) against much stronger foes, or start fresh from Lv.1. Either way you keep every spirit, the guide, photos, outfits, furniture and the ranch, keepsakes, life skills, and your tower and Arena records.",
                                                             "Foes are 1.3 times as strong the second time, hidden guardians appear only then, and the ways to the Sunrise Isle and the Bright Moon Isle open."]),
        ("Why choose a fresh start for the second journey?", ["A hero who begins again from Lv.1 earns double experience in battle and in life skills, and keeps every insight. Your spirits can be fetched from the hut at any time: in battle they fight at the hero's level + 5, with their strengthening, stars and moves unchanged.",
                                                              "Each isle has three more main quests that appear only this way, and they lead to a rare spirit of that isle: eight in all.",
                                                              "Read this journey to its end and every stat of the hero and of your spirits rises by 3% for good, up to five journeys (+15%), with a title at the first, third and fifth."]),
        ("What is different about the third journey? Is there a true ending?", ["Yes, there is. Once you have finished Chapter 12 of the second journey, press Open the Book of Tales beside that save on the title screen. It starts a new save again: take your hero as they are (foes are 1.6 times as strong) or start fresh from Lv.1 (1.3 times).",
                                                                               "This time the wind has mixed up the pages. Spring and winter have swapped their weather and wild spirits, and so have summer and autumn. The story is all new: find each isle's page to bring its own season back, and you will reach a true ending seen only on the third journey. We will leave what happens for you to find out in the game.",
                                                                               "An isle whose page is back gains a book-page spirit, one on each of the four isles, with a page of their own in the field guide. For a harder journey, add rules when you open the book (only 3 spirits, no healing items, one ball a battle). Each rule gives 25% more gold and experience. Reaching the true ending earns the title The One Who Came and a new look for Pop, Storyteller in night colors."]),
        ("Where are achievements and titles?", ["Press Show achievements on the Guide page of the menu: there are 46 (on iPhone and iPad they are also kept in Game Center). A finished achievement can be worn as a title by your name (Wear as title)."]),
        ("What does the Shop sell?", ["The Shop is in the menu. Everything in it is bought once and yours for good, with no random draws: house pets (one, or all five), the Puffcloud and the two angels (one, or all three), the spirit bag opened from 15 places to 50, and the ranch's gathering crew from 3 spirits to 6. The App Store or Google Play shows the price in your own currency.",
                                      "Every one of these spirits can also be had free in the game: house pets from Fran in Morningdew Village, the Puffcloud from Hikari on Sprout Plain once you have caught 60 kinds, and the two angels by following the villagers' clues in Morningdew Village. Climbing the Trial Tower with friends can bring one too.",
                                      "Bought spirits come at Lv.1 with fixed talents and never in the rare colour, and every save can claim them once. On a new phone, or after reinstalling, press Restore purchases in the Shop. If you are under age, ask a parent before buying."]),
        ("How do I use a gift code?", ["Open Settings in the menu, press Enter next to Gift code and paste the code to get its reward. Gift codes are given out free in the fan page's events. The iPhone and iPad version has no gift codes; house pets and the Puffcloud can be had free in the game without one, see “What does the Shop sell?”."]),
        ("Can I keep growing after Lv.100?", ["Yes. Experience after Lv.100 goes into Starbud Proficiency: each level of it is a point to spend at the Adventurers' Guild in four zones (Exploring, Life, Spirits and Battle).",
                                              "Spirits can be awakened to 5 stars (see Raising spirits). Your hero can change to another class at the guild and master it; mastery 10 gives that class's emblem, and mastering all eight earns the title Wanderer of All Paths.",
                                              "There are also eclipse challenges (difficulty 1 to 10). Playing with a friend of lower level, you can match the host's level and earn guide points for the help."]),
    ],
    "ja": [
        ("旅人ってだれ？いっしょに冒険できる？", ["旅人は、この世界のほかの冒険者たちです。野外で星霊と戦ったり、星明かりの王都の中央大通りに露店を出して、お店にないものを売ったりしています。素材が足りない旅人が出す「買取票」は、お店に売るより高く買ってくれます。",
                                              "市場の「旅人名簿」で、きみよりレベルが高くない旅人を3人まで雇えます。40回の戦闘が終わるまでいっしょに戦ってくれて、町にもどっても別れません。ボス戦と試練の塔にも連れていけます（塔は1階を1回と数えます）。闘技場、手合わせ、転職試練、星食には連れていけません。パーティ（プレイヤーと雇った旅人）は4人までです。"]),
        ("試練の塔って？", ["星明かりの王都の冒険者ギルドにあります。1階ずつ上を目指し、5階ごとに守護者、10階ごとにセーブポイントがあります。負けるとセーブポイントにもどります。塔の中では逃げることも捕まえることもできません。",
                          "全部で100階。100階をクリアすると999階まで上へのぼれて、101階から上では星芽の結晶が手に入ります。",
                          "仲間とつないでいるときは、ホストがルームで「協力チャレンジ：試練の塔」を選ぶと、ホストの階をみんなで戦えます。勝つと、ホストと、同じ階まで進んでいる仲間が1階上がります。負けると、その階の人はセーブポイントにもどります。「自動で登る」をオンにすると、勝つたびに次の階が始まります（ひとりでも、パーティでも）。その階の敵のレベルがパーティの主人公の平均レベル以上なら、勝つとそれぞれ 5% の確率でレアな星霊（おうちペット、モコモコグモ、六翼の天使、堕天使）が仲間になります。敵のレベルは「階＋6」で、最高100です。平均 Lv.93 のパーティなら87階から、平均 Lv.100 なら94階から出ます。階が足りないと、何回勝っても出ません。"]),
        ("闘技場と対戦はどうやるの？", ["闘技場は冒険者ギルドにあります。レベル帯をえらび、相手の旅人をえらびます。自分と同じくらいか上のレベルの相手だけがポイントになり、ブロンズ、シルバー、ゴールド、プラチナ、スターダイヤとランクが上がります。",
                                     "野外や街で出会った旅人とも手合わせできます。勝つ前に相手の星霊を星霊ボールで捕まえると、本当にきみのものになります（野生より捕まえにくい）。友だちとは、友好対戦や2対2もできます。"]),
        ("2回目の旅（物語の書）って？", ["最後の章を終えると、物語の書をひらいて、もう一度物語を旅できます。新しいセーブデータになり、クリアしたデータはそのまま残ります。",
                                      "いまの主人公（レベル、職業、装備）のまま、ずっと強い敵と戦うことも、Lv.1からやり直すこともできます。どちらでも、すべての星霊、図鑑、写真、着せかえ、家具と牧場、コレクション、生活スキル、試練の塔と闘技場の記録は引きつがれます。",
                                      "2回目の敵は1.3倍強く、そのときだけ現れる隠れた守護者がいて、旭日島と皓月島への道もひらきます。"]),
        ("2回目の旅で「新たな出発」を選ぶといいことは？", ["Lv.1 からやり直す主人公は、戦闘と生活スキルの経験値が 2 倍になり、心得もそのまま残ります。星霊はいつでも小屋から連れ出せて、戦闘では主人公のレベル +5 に合わせて戦います。強化・覚醒・技は変わりません。",
                                                      "それぞれの島に、このモードだけのメインクエストが 3 つ増え、その島だけのレア星霊に出会えます。全部で 8 体です。",
                                                      "最後まで旅を終えると、主人公と星霊の全能力が永久に +3%。5 回まで重なり（+15%）、1・3・5 回目に称号がもらえます。"]),
        ("3回目の旅は何が違うの？ 真のエンディングはある？", ["あります。2回目の旅で第十二章を終えたら、タイトル画面でそのセーブデータの横にある「物語の書を開く」を押すと、3回目が始まります。今回も新しいセーブデータになり、いまの主人公のまま（敵は1.6倍）でも、Lv.1からの新たな出発（1.3倍）でも旅ができます。",
                                                      "今度は風でページがばらばらになり、春と冬、夏と秋の天気と野生の星霊が入れかわっています。物語はすべて新しく、島ごとにページを見つけるともとの季節がもどり、最後は3回目だけの真のエンディングへ。内容はぜひゲームの中で見てください。",
                                                      "ページがもどった島には「ページの星霊」が1匹ずつ、全部で4匹あらわれ、図鑑にも専用のページがあります。もっと難しくしたいときは、ひらくときにルール（戦う星霊は3体まで、回復アイテム禁止、星霊ボールは1戦1回）を足せます。1つにつき、ゴールドと経験値が25%増えます。真のエンディングにたどりつくと、称号「あの日来てくれた人」と、ポップの姿「夜色の語り部」が手に入ります。"]),
        ("実績と称号はどこで見られる？", ["メニューの「図鑑」ページで「実績を見る」を押します。全部で46個（iPhoneとiPadではGame Centerにも記録されます）。達成した実績は「称号にする」で名前につけられます。"]),
        ("ショップでは何が買えますか？", ["メニューに「ショップ」があります。どれも一度買えばずっと自分のもので、くじ引きはありません。家ペット（1匹ずつ、または5匹セット）、モコモコグモと天使2匹（1匹ずつ、または3匹セット）、星霊バッグを15枠から50枠に広げるもの、牧場の採集隊を3匹から6匹に増やすものです。値段はApp StoreまたはGoogle Playに表示されます。",
                                      "これらの星霊は、どれもゲームの中で無料で手に入ります。家ペットは朝露村のフランから、モコモコグモは60種の星霊を捕まえたあと翠芽草原のヒカリから、天使2匹は朝露村の人たちの手がかりをたどって。友だちと試練の塔にのぼっても出会えることがあります。",
                                      "買った星霊はLv.1で能力は決まっていて、色違いにはなりません。セーブデータごとに1回ずつ受け取れます。機種変更や再インストールのときは、ショップの「購入を復元」を押してください。未成年の方は、買う前に保護者に相談してください。"]),
        ("ギフトコードの使い方は？", ["メニューの「設定」をひらき、「ギフトコード」の「入力」を押して、コードを貼りつけると報酬がもらえます。ギフトコードはFacebookページのイベントで無料で配っています。iPhone・iPad版にギフトコードはありません。家ペットとモコモコグモは、コードがなくてもゲームの中で無料で手に入ります。「ショップでは何が買えますか？」を見てください。"]),
        ("Lv.100からも強くなれる？", ["なれます。Lv.100からの経験値は「星芽の熟練度」になり、1レベルごとに1ポイント。冒険者ギルドで、探検・生活・星霊・戦闘の4つのエリアにふりわけます。",
                                   "星霊は5つ星まで覚醒できます（「星霊の育て方」を見てください）。主人公は冒険者ギルドで別の職業になってきわめることができ、きわめ度10でその職業の印をもらえます。8つの職業すべてをきわめると称号「万象の旅人」がもらえます。",
                                   "星食チャレンジ（難易度1〜10）もあります。レベルの低い友だちと遊ぶときは、ホストのレベルに合わせて戦い、手伝ったぶん導き手ポイントがもらえます。"]),
    ],
    "ko": [
        ("여행자는 누구인가요? 함께 모험할 수 있나요?", ["여행자는 이 세계의 다른 모험가들입니다. 야외에서 성령과 싸우고, 별빛 왕성의 중앙 거리에 노점을 열어 상점에 없는 물건을 팝니다. 재료가 부족한 여행자가 올리는 「매입서」은 상점에 파는 것보다 비싸게 사 줍니다.",
                                                    "시장의 「여행자 명부」에서 나보다 레벨이 높지 않은 여행자를 3명까지 고용할 수 있습니다. 전투 40번을 채울 때까지 함께 싸워 주며, 마을에 돌아가도 떠나지 않습니다. 보스전과 시련의 탑에도 데려갈 수 있습니다(탑은 한 층이 한 번). 투기장, 대련, 전직 시련, 성식에는 데려갈 수 없습니다. 파티(플레이어와 고용한 여행자)는 4명까지입니다."]),
        ("시련의 탑은 무엇인가요?", ["별빛 왕성의 모험가 길드에 있습니다. 한 층씩 올라가며, 5층마다 수호자가, 10층마다 저장 지점이 있습니다. 지면 저장 지점으로 돌아갑니다. 탑 안에서는 도망칠 수도 포획할 수도 없습니다.",
                                   "모두 100층이고, 100층을 클리어하면 999층까지 더 올라갈 수 있으며 101층부터는 별싹 결정을 얻을 수 있습니다.",
                                   "친구와 연결했을 때는 방장이 방에서 '협동 도전: 시련의 탑'을 골라 방장의 층을 함께 싸울 수 있습니다. 이기면 방장과, 같은 층까지 진행한 친구가 한 층 올라갑니다. 지면 그 층의 사람은 저장 지점으로 돌아갑니다. 「자동 오르기」를 켜면 이길 때마다 다음 층이 이어집니다(혼자서도, 파티로도). 그 층의 적 레벨이 파티 주인공들의 평균 레벨 이상이면, 이긴 뒤 각자 5% 확률로 희귀 성령(집 펫, 몽실구름, 육익 천사, 타천사)을 데려옵니다. 적의 레벨은 '층수 + 6'이고 최고 100입니다. 평균 Lv.93인 파티는 87층부터, 평균 Lv.100이면 94층부터 나옵니다. 층이 모자라면 몇 번을 이겨도 나오지 않습니다."]),
        ("투기장과 대전은 어떻게 하나요?", ["투기장은 모험가 길드에 있습니다. 레벨대를 고르고 상대할 여행자를 고릅니다. 나와 비슷하거나 더 높은 레벨의 상대만 투기장 점수에 들어가며, 브론즈, 실버, 골드, 플래티넘, 스타 다이아로 등급이 오릅니다.",
                                          "야외나 거리에서 만난 여행자와도 겨룰 수 있습니다. 이기기 전에 상대의 성령을 성령 볼로 포획하면 정말 내 것이 됩니다(야생보다 포획하기 어렵습니다). 친구와는 친선전이나 2대2도 할 수 있습니다."]),
        ("두 번째 여행(이야기의 책)은 무엇인가요?", ["마지막 장을 마치면 이야기의 책을 펼쳐 이야기를 다시 여행할 수 있습니다. 새 저장 데이터가 만들어지고, 끝낸 데이터는 그대로 남습니다.",
                                                  "지금의 주인공(레벨, 직업, 장비)으로 훨씬 강한 적과 싸울 수도 있고, Lv.1부터 새로 시작할 수도 있습니다. 어느 쪽이든 모든 성령, 도감, 사진, 의상, 가구와 목장, 수집품, 생활 스킬, 시련의 탑과 투기장 기록은 이어집니다.",
                                                  "두 번째 여행의 적은 1.3배 강하고, 그때만 나타나는 숨겨진 수호자가 있으며, 아침해섬과 호월섬으로 가는 길도 열립니다."]),
        ("두 번째 여행에서 '새 출발'을 고르면 무엇이 좋나요?", ["Lv.1부터 다시 시작하는 주인공은 전투와 생활 스킬 경험치가 2배이고, 심득도 그대로 남습니다. 성령은 언제든 오두막에서 데려올 수 있으며, 전투에서는 주인공 레벨 +5에 맞춰 싸웁니다. 강화, 각성, 기술은 그대로입니다.",
                                                            "섬마다 이 모드에서만 나오는 메인 퀘스트가 세 개씩 늘어나고, 그 섬만의 희귀 성령을 만납니다. 모두 8마리입니다.",
                                                            "이 여행을 끝까지 마치면 주인공과 성령의 모든 능력이 영구히 +3% 오릅니다. 다섯 번까지 쌓이며(+15%), 첫 번째, 세 번째, 다섯 번째에 칭호를 받습니다."]),
        ("세 번째 여행은 무엇이 다른가요? 진짜 결말이 있나요?", ["있습니다. 두 번째 여행에서 제12장을 마친 뒤, 타이틀 화면에서 그 저장 데이터 옆의 「이야기의 책 펼치기」를 누르면 세 번째 여행이 시작됩니다. 이번에도 새 저장 데이터가 만들어지며, 지금의 주인공 그대로(적은 1.6배) 또는 Lv.1부터 새 출발(1.3배)로 여행할 수 있습니다.",
                                                             "이번에는 바람에 책장이 뒤섞여 봄과 겨울, 여름과 가을의 날씨와 야생 성령이 서로 바뀌어 있습니다. 이야기는 모두 새로우며, 섬마다 페이지를 되찾으면 원래 계절이 돌아오고, 마지막에는 세 번째 여행에서만 볼 수 있는 진짜 결말에 이릅니다. 내용은 게임에서 직접 확인해 주세요.",
                                                             "페이지를 되찾은 섬에는 「페이지 성령」이 한 마리씩, 모두 네 마리 나타나고 도감에도 전용 페이지가 있습니다. 더 어렵게 하고 싶다면 책을 펼칠 때 규칙(전투 성령 3마리까지, 회복 아이템 금지, 성령 볼은 전투당 1번)을 더할 수 있습니다. 규칙 하나마다 골드와 경험치가 25% 늘어납니다. 진짜 결말에 이르면 칭호 「그날 와 준 사람」과 팝의 새 모습 「밤빛 이야기꾼」을 얻습니다."]),
        ("업적과 칭호는 어디서 보나요?", ["메뉴의 「도감」 페이지에서 「업적 보기」를 누르세요. 모두 46개입니다(iPhone과 iPad에서는 Game Center에도 기록됩니다). 달성한 업적은 「칭호로 설정」으로 이름에 달 수 있습니다."]),
        ("상점에서는 무엇을 파나요?", ["메뉴에 「상점」이 있습니다. 모두 한 번 사면 계속 내 것이고 뽑기는 없습니다. 반려동물(한 마리씩 또는 다섯 마리 세트), 몽실구름과 천사 두 마리(한 마리씩 또는 세 마리 세트), 성령 가방을 15칸에서 50칸으로 넓히기, 목장 채집대를 3마리에서 6마리로 늘리기입니다. 가격은 App Store나 Google Play에 표시됩니다.",
                                      "이 성령들은 모두 게임에서 무료로도 얻을 수 있습니다. 반려동물은 아침이슬 마을의 프랑에게서, 몽실구름은 성령 60종을 포획한 뒤 새싹 초원의 히카리에게서, 천사 두 마리는 아침이슬 마을 사람들의 단서를 따라가면 됩니다. 친구와 시련의 탑을 오르다 만날 수도 있습니다.",
                                      "산 성령은 Lv.1이고 능력이 정해져 있으며 이로치는 나오지 않습니다. 저장 데이터마다 한 번씩 받을 수 있습니다. 휴대폰을 바꾸거나 다시 설치했다면 상점에서 「구매 복원」을 누르세요. 미성년자는 사기 전에 보호자에게 먼저 물어보세요."]),
        ("쿠폰 코드는 어떻게 쓰나요?", ["메뉴의 「설정」을 열고 「쿠폰 코드」 옆의 「입력」을 눌러 코드를 붙여 넣으면 보상을 받습니다. 쿠폰 코드는 페이스북 페이지 이벤트에서 무료로 나눠 줍니다. iPhone·iPad 버전에는 쿠폰 코드가 없습니다. 반려동물과 몽실구름은 코드 없이도 게임에서 무료로 얻을 수 있습니다. 「상점에서는 무엇을 파나요?」를 보세요."]),
        ("Lv.100 이후에도 강해질 수 있나요?", ["네. Lv.100 이후의 경험치는 「별싹 숙련도」가 되어 한 레벨마다 1포인트를 얻고, 모험가 길드에서 탐험·생활·성령·전투 네 구역에 나눠 씁니다.",
                                               "성령은 5성까지 각성할 수 있습니다(「성령 키우기」를 보세요). 주인공은 모험가 길드에서 다른 직업으로 바꿔 정통할 수 있고, 정통 10이 되면 그 직업의 인장을 받습니다. 여덟 직업을 모두 정통하면 칭호 「만상의 여행자」를 얻습니다.",
                                               "성식 도전(난이도 1~10)도 있습니다. 나보다 레벨이 낮은 친구와 놀 때는 호스트의 레벨에 맞춰 싸우고, 도와준 만큼 인도자 포인트를 받습니다."]),
    ],
}

NAV_MORE = {
    "zh": [("spirits.html", "星靈圖鑑"), ("world.html", "世界地圖"), ("raising.html", "星靈養成"), ("life.html", "生活與製作")],
    "en": [("spirits.html", "Spirit guide"), ("world.html", "World map"), ("raising.html", "Raising spirits"), ("life.html", "Life & crafting")],
    "ja": [("spirits.html", "星霊図鑑"), ("world.html", "世界地図"), ("raising.html", "星霊の育て方"), ("life.html", "生活と製作")],
    "ko": [("spirits.html", "성령 도감"), ("world.html", "세계 지도"), ("raising.html", "성령 키우기"), ("life.html", "생활과 제작")],
}
