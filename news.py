"""News (Jaychen 2026-12-25: 「Fb跟官網內容持續更新發文」). Newest first. An entry with a later date is already in the page but
stays hidden until that day (Taipei), so the site and the fan page change together without another push.
pic: assets/news/<pic>.jpg (or a picture of the site); link: (page, words per language); answer: folded text."""

W = {
    "zh": {"title": "最新消息", "desc": "星芽の物語的更新、活動和小遊戲。", "lede": "更新、活動和小遊戲都在這裡。", "all": "看全部消息", "answer": "看答案"},
    "en": {"title": "News", "desc": "Updates, events and small games from Starbud Chronicles.", "lede": "Updates, events and small games.", "all": "All news", "answer": "Show the answer"},
    "ja": {"title": "お知らせ", "desc": "星芽の物語のアップデート、イベント、ミニゲーム。", "lede": "アップデートやイベント、ミニゲームのお知らせです。", "all": "すべてのお知らせ", "answer": "答えを見る"},
    "ko": {"title": "소식", "desc": "별싹 이야기의 업데이트, 이벤트, 미니 게임.", "lede": "업데이트와 이벤트, 미니 게임 소식입니다.", "all": "소식 모두 보기", "answer": "정답 보기"},
}
FB, STORE = "fb", "store"

NEWS = [
    {"id": "new-year", "from": "2027-01-01", "pic": "news/new-year.jpg", "link": (FB, {"zh": "到粉絲頁留言", "en": "Tell us on Facebook", "ja": "Facebookでコメントする", "ko": "페이스북에 댓글 남기기"}),
     "zh": ("新年快樂", ["謝謝你陪星芽の物語走到 2027 年。今年的第一隻星靈，你想收服誰？"]),
     "en": ("Happy New Year", ["Thank you for walking into 2027 with Starbud Chronicles. Which spirit would you like to befriend first this year?"]),
     "ja": ("あけましておめでとうございます", ["2027年も星芽の物語をよろしくお願いします。今年最初の星霊は、だれを仲間にしたいですか？"]),
     "ko": ("새해 복 많이 받으세요", ["2027년까지 별싹 이야기와 함께해 주셔서 고맙습니다. 올해 첫 성령은 누구를 동료로 맞고 싶나요?"])},
    {"id": "fireworks", "from": "2026-12-31", "pic": "news/fireworks.jpg", "link": ("spirits.html", {"zh": "看星靈圖鑑", "en": "Open the spirit guide", "ja": "星霊図鑑を見る", "ko": "성령 도감 보기"}),
     "zh": ("今晚的煙火，是花火狸放的", ["夏島的沙海有一隻愛放煙火的狸貓，叫花火狸。", "破關後，第二趟旅程選擇從 Lv.1 重新開始，就會在夏島的故事裡認識牠。"]),
     "en": ("Tonight's fireworks are by the Firework Tanuki", ["On the Sand Sea of the summer isle lives a tanuki who loves fireworks: the Firework Tanuki.", "Finish the story, begin the second journey again from Lv.1, and you will meet it on the summer isle."]),
     "ja": ("今夜の花火は、花火だぬきが上げました", ["夏の島の砂の海に、花火が大好きなたぬき「花火だぬき」がいます。", "クリア後、2回目の旅をLv.1からやり直すと、夏の島の物語で出会えます。"]),
     "ko": ("오늘 밤 불꽃놀이는 불꽃놀이 너구리가 쏘았어요", ["여름섬의 모래 바다에는 불꽃놀이를 좋아하는 너구리, 불꽃놀이 너구리가 살아요.", "이야기를 끝낸 뒤 두 번째 여행을 Lv.1부터 다시 시작하면 여름섬 이야기에서 만날 수 있어요."])},
    {"id": "house-pets", "from": "2026-12-30", "pic": "news/house-pets.jpg", "link": (FB, {"zh": "到粉絲頁投票", "en": "Vote on Facebook", "ja": "Facebookで投票する", "ko": "페이스북에서 투표하기"}),
     "zh": ("只能帶一隻回家，你選誰？", ["橘糰糰、法鬥豆、柴丸、博美球、捲捲，每一隻的屬性和擅長都不同。", "完成晨露村芙蘭的委託，每個存檔可以免費選一隻。"]),
     "en": ("Only one can come home. Who is it?", ["Tangerine Tot, Frenchie Bean, Shiba Maru, Pom Puff and Curly each have their own element and strengths.", "Finish Fran's request in Morningdew Village and you can choose one for free in each save."]),
     "ja": ("おうちに連れて帰れるのは1匹だけ。だれにする？", ["ミカンダンゴ、フレブルまめ、シバマル、ポメポフ、モコモコ。属性も得意なことも、みんな違います。", "朝露村のフランの依頼を終えると、セーブデータごとに1匹を無料で選べます。"]),
     "ko": ("한 마리만 데려갈 수 있다면, 누구?", ["귤뭉치, 프렌치불 콩, 시바마루, 포메볼, 곱슬이는 속성도 잘하는 일도 모두 달라요.", "아침이슬 마을 프랑의 의뢰를 마치면 저장 데이터마다 한 마리를 무료로 고를 수 있어요."])},
    {"id": "find-shiba", "from": "2026-12-29", "pic": "news/find-shiba.jpg",
     "zh": ("找找看：柴丸躲在哪裡？", ["這是遊戲裡的牧場，柴丸真的在這張圖裡。你花了幾秒找到？"]),
     "en": ("Where is Shiba Maru hiding?", ["This is the ranch in the game, and Shiba Maru really is in the picture. How many seconds did it take you?"]),
     "ja": ("さがしてみよう：シバマルはどこ？", ["ゲームの中の牧場です。シバマルは本当にこの絵の中にいます。何秒で見つかりましたか？"]),
     "ko": ("찾아보세요: 시바마루는 어디에?", ["게임 속 목장이에요. 시바마루는 정말로 이 그림 안에 있어요. 몇 초 만에 찾았나요?"]),
     "answer": {"zh": "在左邊的告示牌後面，只露出一張臉。", "en": "Behind the notice board on the left, with only the face showing.", "ja": "左の掲示板のうしろから、顔だけ出しています。", "ko": "왼쪽 게시판 뒤에서 얼굴만 내밀고 있어요."}},
    {"id": "v1-0-10", "from": "2026-12-27", "pic": "shot-people.jpg", "link": ("raising.html", {"zh": "看家寵怎麼強化", "en": "How house pets grow stronger", "ja": "家ペットの強化を見る", "ko": "반려동물 강화 보기"}),
     "zh": ("1.0.10 版送審了，iPhone 和 Android 一起", ["新版已經送到 App Store 和 Google Play 審核，通過後就能更新。iPhone 目前可以先下載 1.0.9。", "島上的人物都變立體，動作也更生動；兩顆星靈球換上新圖示。", "遠距連線接通更快；開隊伍語音時，進房間前會先問麥克風權限，隊友才聽得到你。", "商店買過的家寵可以再買，拿來強化同一隻。任務框蓋到搖桿、少數地方走路被擋住，也一起修好了。"]),
     "en": ("Version 1.0.10 is in review, for iPhone and Android together", ["The new version has gone to the App Store and Google Play for review, and you can update once it is approved. On iPhone, 1.0.9 is there to download now.", "The people of the islands now have depth and livelier motion, and two star balls have new icons.", "Far-away play connects faster. For party voice, the game asks about the microphone before you enter a room, so your friends can hear you.", "A house pet you bought in the Shop can be bought again to strengthen it. The quest panel no longer covers the stick, and a few blocked paths are clear."]),
     "ja": ("バージョン1.0.10を申請しました。iPhoneとAndroid同時です", ["新しいバージョンはApp StoreとGoogle Playで審査中です。承認されるとアップデートできます。iPhoneでは、いま1.0.9をダウンロードできます。", "島の人たちが立体になり、動きもいきいきしました。星霊ボール2種のアイコンも新しくなりました。", "遠距離プレイがつながりやすくなりました。パーティーボイスは、部屋に入る前にマイクの許可を聞くので、友だちに声が届きます。", "ショップで買った家ペットは、強化用に追加で買えます。クエスト欄がスティックに重なる問題と、一部で道がふさがる問題も直しました。"]),
     "ko": ("1.0.10 버전 심사 중, iPhone과 Android 함께", ["새 버전을 App Store와 Google Play에 제출했고, 승인되면 업데이트할 수 있어요. iPhone에서는 지금 1.0.9를 내려받을 수 있어요.", "섬사람들이 입체가 되고 움직임도 더 생생해졌어요. 성령 볼 두 종류의 아이콘도 새로워졌어요.", "원거리 연결이 더 빨라졌어요. 파티 음성은 방에 들어가기 전에 마이크 권한을 먼저 물어서, 친구에게 목소리가 들려요.", "상점에서 산 반려동물은 강화에 쓰려고 더 살 수 있어요. 퀘스트 창이 조이스틱을 가리던 문제와 일부 길이 막히던 문제도 고쳤어요."])},
    {"id": "v1-0-9", "from": "2026-12-25", "pic": "shot-battle.jpg", "link": (STORE, {"zh": "到 App Store 下載", "en": "Get it on the App Store", "ja": "App Storeでダウンロード", "ko": "App Store에서 받기"}),
     "zh": ("1.0.9 版上架，改成免費下載", ["iPhone 和 iPad 版現在免費下載。沒有廣告，也沒有抽卡，整個故事不花錢就能玩完。", "這一版星靈換了新的臉，家寵長大後可以騎，試煉塔可以和朋友一起爬，選單也多了「商店」。", "Android 版正在 Google Play 審核。"]),
     "en": ("Version 1.0.9 is out, and free to download", ["The iPhone and iPad version is now free to download. No ads and no gacha, and the whole story can be finished without paying.", "The spirits have new faces, grown house pets can be ridden, the Trial Tower can be climbed with friends, and the menu has a Shop.", "The Android version is being reviewed by Google Play."]),
     "ja": ("バージョン1.0.9を配信、無料ダウンロードに", ["iPhone・iPad版が無料でダウンロードできるようになりました。広告もガチャもなく、物語は最後まで無料で遊べます。", "星霊の顔が新しくなり、成長した家ペットに乗れるようになりました。試練の塔は友だちと一緒に登れます。メニューには「ショップ」が加わりました。", "Android版はGoogle Playで審査中です。"]),
     "ko": ("1.0.9 버전 출시, 이제 무료 다운로드", ["iPhone과 iPad 버전을 무료로 내려받을 수 있어요. 광고도 뽑기도 없고, 이야기는 끝까지 무료로 즐길 수 있어요.", "성령의 얼굴이 새로워졌고, 다 자란 집 반려 성령을 탈 수 있어요. 시련의 탑은 친구와 함께 오를 수 있고, 메뉴에 「상점」이 생겼어요.", "Android 버전은 Google Play에서 심사 중이에요."])},
    {"id": "spirit-guide", "from": "2026-12-22", "pic": "shot-dex.jpg", "link": ("spirits.html", {"zh": "看星靈圖鑑", "en": "Open the spirit guide", "ja": "星霊図鑑を見る", "ko": "성령 도감 보기"}),
     "zh": ("星靈圖鑑補上技能說明", ["官網的星靈圖鑑現在寫了每隻星靈的技能效果，也可以只看能騎的星靈。"]),
     "en": ("The spirit guide now explains every move", ["The guide on this site lists what each spirit's moves do, and can show only the spirits you can ride."]),
     "ja": ("星霊図鑑にスキルの説明を追加", ["公式サイトの星霊図鑑で、すべての星霊のスキル効果が読めます。乗れる星霊だけを表示することもできます。"]),
     "ko": ("성령 도감에 기술 설명 추가", ["공식 사이트의 성령 도감에서 모든 성령의 기술 효과를 볼 수 있고, 탈 수 있는 성령만 골라 볼 수도 있어요."])},
    {"id": "search", "from": "2026-12-21", "pic": "shot-capital.jpg", "link": ("search.html", {"zh": "開始搜尋", "en": "Search the site", "ja": "検索する", "ko": "검색하기"}),
     "zh": ("官網可以搜尋了", ["星靈、道具、任務、地點和玩法說明，輸入名字就能直接跳到那一段。"]),
     "en": ("You can search this site", ["Type the name of a spirit, item, quest or place and jump straight to it."]),
     "ja": ("公式サイトで検索できるようになりました", ["星霊、アイテム、クエスト、場所、遊び方の説明を、名前で探してすぐに開けます。"]),
     "ko": ("공식 사이트에서 검색할 수 있어요", ["성령, 아이템, 퀘스트, 장소, 플레이 방법을 이름으로 찾아 바로 열 수 있어요."])},
]

# shown when its day has come in Taipei; the home page shows the newest three
SCRIPT = """<script>
(function () {
  var today = new Date(Date.now() + 8 * 3600000).toISOString().slice(0, 10);
  var most = %d, n = 0;
  document.querySelectorAll('[data-from]').forEach(function (a) {
    var on = a.dataset.from <= today && n < most;
    a.hidden = !on;
    if (on) n += 1;
  });
})();
</script>"""
