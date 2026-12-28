#!/usr/bin/env python3
"""Writes the whole site from the words below: Traditional Chinese at the root, then zh-cn/, en/, ja/ and ko/.

Japanese and Korean page text is in i18n_jako.py; Simplified Chinese is made from the Traditional with the game's
own table, and the class and item data get Japanese and Korean from site_terms.py.

    python3 build.py            then open index.html

FB_URL is the fan page; while it is empty the buttons say the page is on its way.
STORE_URL is the App Store page; while it is empty the site says "coming soon".
"""
import html
import datetime
from news import NEWS, SCRIPT as NEWS_SCRIPT, W as NEWS_W
import json
import os

import i18n_jako as JK
from l10n_port import Table
from site_terms import Site, walk

ROOT = os.path.dirname(os.path.abspath(__file__))
LANGS = ["zh", "zh-cn", "en", "ja", "ko"]
LANG_DIR = {"zh": "", "zh-cn": "zh-cn/", "en": "en/", "ja": "ja/", "ko": "ko/"}
LANG_NAME = {"zh": "繁體中文", "zh-cn": "简体中文", "en": "English", "ja": "日本語", "ko": "한국어"}
LANG_TAG = {"zh": "zh-Hant-TW", "zh-cn": "zh-Hans", "en": "en", "ja": "ja", "ko": "ko"}
LI = {"zh": 0, "en": 1, "ja": 2, "ko": 3, "zh-cn": 4}      # index into the [zh, en, ja, ko, zh-cn] data pairs


def depth_of(lang):
    return 0 if lang == "zh" else 1


def west(lang):
    """Half-width punctuation and spaces (English, Korean); the others use full-width marks."""
    return lang in ("en", "ko")
FB_URL = "https://www.facebook.com/profile.php?id=61596832208574"
STORE_URL = "https://apps.apple.com/app/id6841761045"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.jaychen.starbud"
UPDATED = {"zh": "2026 年 12 月 14 日", "en": "14 December 2026"}

T = {
    "zh": {
        "lang": "zh-Hant-TW", "other": ("English", "en/"), "home": "星芽の物語",
        "title": "星芽の物語：失落的四季島｜Q 版星靈養成回合制 RPG",
        "desc": "帶著星靈夥伴走過春、夏、秋、冬四座島的 Q 版回合制 RPG。超過 150 隻星靈、8 種職業，最多 4 人一起冒險。App Store 和 Google Play 都能免費下載。",
        "nav": [("#isles", "遊戲介紹"), ("#album", "畫面"), ("story.html", "物語之書"), ("classes.html", "職業"), ("items.html", "道具"), ("quests.html", "任務"), ("multiplayer.html", "連線教學"), ("crew.html", "星靈打工"), ("faq.html", "遊戲問答"), ("support.html", "支援")],
        "logo": "assets/logo_zh.png", "logo_alt": "星芽の物語：失落的四季島",
        "art_alt": "主角和三隻夥伴星靈站在草丘上，望著雲海上的四座季節島",
        "h1": "四季停止轉動的那一天，你在星靈祭典上遇見了第一位夥伴。",
        "lede": "《星芽の物語：失落的四季島》是一款 Q 版的星靈養成回合制 RPG。帶著夥伴走過春、夏、秋、冬四座島，淨化被黑晶污染的守護星靈，把失落的循環找回來。",
        "soon": "App Store、Google Play 已上架", "soon_small": "iPhone、iPad 與 Android，免費下載",
        "store": "到 App Store 下載", "play": "到 Google Play 下載",
        "fb": "追蹤粉絲頁", "fb_wait": "粉絲頁準備中", "see": "先看看遊戲畫面",
        "isles": [
            ("spring", "春", "在路上遇見星靈", "超過 150 隻星靈住在草原、沙海和雪原上。用星靈球收服牠們，餵食、相處，看著牠們一段一段進化。運氣好的話，還會遇到顏色不一樣的稀有個體。", "shot-spring.jpg", "丟出星靈球的那一刻", "戰鬥中丟出星靈球：櫻花樹下的草地上，一顆藍色的球飛向野生星靈"),
            ("summer", "夏", "選一條自己的路", "劍士、騎士、弓箭手、魔法師、牧師、馴獸師、武鬥家、工匠，8 種職業各有導師和轉職試煉。戰鬥是回合制的：你和星靈並肩出招，屬性相剋會決定勝負。", "shot-summer.jpg", "夏島的沙海", "沙海：主角帶著日輪火鳳走在沙丘上，身邊有寶箱和採集點，遠處是營火和野生星靈"),
            ("autumn", "秋", "冒險之外的日子", "料理、製藥、鍛造、裁縫、工藝、釣魚，想做什麼就做什麼。你還有一座自己的牧場：種田、孵蛋、擺家具，留在倉庫的星靈也會出門打工。", "shot-autumn.jpg", "秋島的金楓村", "金楓村：石板路、枯山水庭園和滿地的紅葉，村民站在路邊"),
            ("winter", "冬", "和朋友一起走", "最多 4 個人一起探索、合作挑戰頭目、友誼對戰、交換道具和星靈。在同一個 Wi-Fi、手機熱點或藍牙範圍內就能連；朋友不在身邊，就用房間代碼遠距連線。不用註冊帳號；遠距連線時還能開隊伍語音，邊玩邊聊。", "shot-winter.jpg", "冬島的永夜雪原", "永夜雪原：主角帶著極地狼王走在雪地上，旁邊有雪人、寶箱和野生星靈"),
        ],
        "album_h": "再多看幾張", "prev": "上一張", "next": "下一張",
        "album": [("shot-capital.jpg", "星光王城的市集，路上都是別的旅人"), ("shot-battle.jpg", "技能命中的那一下"), ("shot-ranch.jpg", "自己的牧場"), ("shot-village.jpg", "晨露村，米露和奧托村長都住在這裡"), ("shot-starter.jpg", "第一位夥伴，三選一"), ("shot-dex.jpg", "星靈圖鑑")],
        "rest_h": "還有這些",
        "rest": ["從序章到終章的完整主線，加上 60 多個島民的委託", "100 層的試煉塔和分階級的競技場", "收集冊，以及 45 個 Game Center 成就", "免費下載，沒有廣告，也沒有抽卡；商店的東西不買也能玩完", "繁體中文、简体中文、English、日本語、한국어，五種語言都有配音", "iPhone 與 iPad（iOS 16 以上）和 Android（7.0 以上）都已上架，電腦版（Steam）準備中"],
        "foot_nav": [("faq.html", "遊戲問答"), ("support.html", "支援與常見問題"), ("privacy.html", "隱私權政策")],
        "foot": "© 2026 星芽の物語製作團隊", "foot_small": "畫面為開發中版本，上架時可能有些不同。",
    },
    "en": {
        "lang": "en", "other": ("繁體中文", "../"), "home": "Starbud Chronicles",
        "title": "Starbud Chronicles: The Lost Isles of the Four Seasons",
        "desc": "A cute turn-based RPG about raising spirits across the isles of spring, summer, autumn and winter. Over 150 spirits, 8 classes, up to 4 players. Free on the App Store and Google Play.",
        "nav": [("#isles", "The game"), ("#album", "Pictures"), ("story.html", "The Book of Tales"), ("classes.html", "Classes"), ("items.html", "Items"), ("quests.html", "Quests"), ("multiplayer.html", "Play together"), ("crew.html", "Gathering crew"), ("faq.html", "Questions"), ("support.html", "Support")],
        "logo": "../assets/logo_en.png", "logo_alt": "Starbud Chronicles",
        "art_alt": "The hero and three partner spirits on a grassy hill, looking out at four season isles above the clouds",
        "h1": "On the day the seasons stopped turning, you met your first partner at the Spirit Festival.",
        "lede": "Starbud Chronicles is a cute, turn-based RPG about raising spirits. Travel the isles of spring, summer, autumn and winter with your partners, purify the guardians tainted by dark crystal, and set the seasons turning again.",
        "soon": "Out now on the App Store and Google Play", "soon_small": "iPhone, iPad and Android. Free to download.",
        "store": "Get it on the App Store", "play": "Get it on Google Play",
        "fb": "Follow on Facebook", "fb_wait": "Facebook page on its way", "see": "See the game first",
        "isles": [
            ("spring", "Spring", "Meet spirits on the road", "Over 150 spirits live on the meadows, dunes and snowfields. Catch them, feed them, spend time with them, and watch them evolve stage by stage. With luck you will meet a rare one in different colours.", "shot-spring.jpg", "The moment a spirit ball is thrown", "A spirit ball in mid-air during a battle, flying at a wild spirit on a meadow under cherry trees"),
            ("summer", "Summer", "Choose your own path", "Swordsman, Knight, Archer, Mage, Priest, Tamer, Monk and Artisan: 8 classes, each with a mentor and trials to advance. Battles are turn-based. You and your spirit act side by side, and elements decide who has the edge.", "shot-summer.jpg", "The Sand Sea on the Summer Isle", "The Sand Sea: the hero walks the dunes with a phoenix spirit, past a chest and gathering spots, with a campfire and wild spirits in the distance"),
            ("autumn", "Autumn", "A life beyond adventure", "Cook, brew, smith, tailor, craft and fish, whichever you feel like. You also get a ranch of your own: farm it, hatch eggs, furnish it, and let the spirits in storage go out to work.", "shot-autumn.jpg", "Golden Maple Village on the Autumn Isle", "Golden Maple Village: stone paths, a raked garden and red leaves everywhere, villagers standing by the road"),
            ("winter", "Winter", "Travel with friends", "Up to 4 players explore together, take on bosses in co-op, have friendly matches and trade items and spirits. Connect on the same Wi-Fi, a phone hotspot or Bluetooth, or use a room code when your friends are far away. No account to register, and in far-away play the party can talk by voice as they go.", "shot-winter.jpg", "The Endless Night Snowfield on the Winter Isle", "The Endless Night Snowfield: the hero walks through the snow with a wolf spirit, past a snowman, chests and wild spirits"),
        ],
        "album_h": "A few more", "prev": "Previous", "next": "Next",
        "album": [("shot-capital.jpg", "The market in Starlight Capital, with other travellers on the road"), ("shot-battle.jpg", "A skill landing"), ("shot-ranch.jpg", "Your own ranch"), ("shot-village.jpg", "Morningdew Village, home of Miru and Mayor Otto"), ("shot-starter.jpg", "Your first partner, one of three"), ("shot-dex.jpg", "The spirit dex")],
        "rest_h": "And also",
        "rest": ["A full story from prologue to epilogue, plus over 60 requests from the islanders", "A 100-floor Trial Tower and a ranked Arena", "Collections, and 45 Game Center achievements", "Free to download, with no ads and no gacha; nothing in the Shop is needed to finish the game", "Five languages, all voiced: Traditional and Simplified Chinese, English, Japanese and Korean", "Out on iPhone and iPad (iOS 16 or later) and Android (7.0 or later); a computer version on Steam is on the way"],
        "foot_nav": [("faq.html", "Game questions"), ("support.html", "Support and questions"), ("privacy.html", "Privacy policy")],
        "foot": "© 2026 The Starbud Chronicles team", "foot_small": "Pictures are from a build in development and may differ at release.",
    },
}

SUPPORT = {
    "zh": ("支援與常見問題", [
        ("什麼時候上架？", ["iPhone 和 iPad 版已經在 App Store 上架，搜尋「星芽の物語」就找得到。Android 版也在 Google Play 上架了；電腦版的消息會在粉絲頁公告。"]),
        ("可以在哪些裝置上玩？", ["iPhone 和 iPad 需要 iOS 16 以上，Android 需要 7.0 以上，都是橫向畫面。"]),
        ("玩的時候需要網路嗎？", ["自己一個人玩不需要網路。", "和身邊的朋友一起玩，只要大家連到同一個 Wi-Fi、手機熱點，或在藍牙範圍內。", "用房間代碼和不在身邊的朋友遠距連線時，才需要網際網路。"]),
        ("和朋友連不起來怎麼辦？", ["請先確認每一台裝置的遊戲都更新到同一個版本，版本不同會連不上。", "用 Wi-Fi 時，請確認大家連的是同一個 Wi-Fi；第一次連線時，系統會問要不要允許「區域網路」或「藍牙」，請選允許。", "遠距連線時，請確認房間代碼沒有打錯，而且房主的房間還開著。"]),
        ("存檔放在哪裡？", ["存檔放在你的裝置上，不會在不同裝置之間同步。刪除 App 前，請先到「選單 › 存檔」最下面的「存檔備份」留一份。", "Android 按「備份」，在跳出的畫面選「雲端硬碟」，就能存到 Google 雲端硬碟；iPhone 和 iPad 按「匯出備份」，再到「檔案」App 的「星芽の物語」把它複製到 iCloud 雲碟。換新手機後，用「讀回」就能接著玩。"]),
        ("遊戲裡要另外花錢嗎？", ["不買也能玩完全部內容。遊戲免費下載，沒有廣告，也沒有抽卡，整個故事和所有星靈都能靠玩得到。遊戲裡的「商店」賣家寵、天使和雲，以及星靈背包和牧場採集隊的擴充，都是買一次就好；只有想多買幾隻家寵來強化時，才會重複購買。詳細請看遊戲問答的「商店賣什麼？」。"]),
        ("公開房間裡遇到不當的玩家怎麼辦？", ["遠距連線的公開房間會讓不認識的玩家一起玩。第一次使用前要先同意公開房間守則：不可以用不雅或冒犯他人的名字，不可以騷擾別人。", "看到違規的玩家，請在房間列表或房間裡按他旁邊的「檢舉」。檢舉會送給製作團隊，我們會在 24 小時內處理，違規的玩家會被停止使用公開房間。", "檢舉的同時，對方會加進你的封鎖名單：他進不了你開的房間，他開的公開房間也不會出現在你的列表。隊長還可以直接把人移出隊伍。", "不雅的名字會被遊戲自動擋下；別人看到的會是星號。"]),
        ("怎麼聯絡我們？", ["請到粉絲頁留言或傳訊息給我們。回報問題時，如果能附上裝置型號、系統版本和畫面截圖，我們會比較快找到原因。"]),
    ]),
    "en": ("Support and questions", [
        ("When does it come out?", ["The iPhone and iPad version is out now on the App Store. The Android version is out on Google Play. News about the computer version will be on the Facebook page."]),
        ("Which devices can I play on?", ["iPhone and iPad with iOS 16 or later, and Android 7.0 or later. The game is played in landscape."]),
        ("Do I need the internet to play?", ["Not when you play alone.", "To play with friends nearby, everyone only needs to be on the same Wi-Fi or phone hotspot, or within Bluetooth range.", "The internet is needed only when you use a room code to link with friends who are far away."]),
        ("I cannot connect with my friends.", ["First check that every device has the same version of the game. Different versions cannot link.", "On Wi-Fi, check that everyone is on the same network. The first time you link, the system asks whether to allow Local Network or Bluetooth: choose Allow.", "With a room code, check the code for typos and that the host's room is still open."]),
        ("Where is my save kept?", ["On your device; saves are not synced between devices. Before you delete the app, keep a copy under Save backups, at the bottom of Menu › Save.", "On Android press Back up and choose Drive to keep it in Google Drive. On iPhone and iPad press Export, then copy it from Starbud Chronicles in the Files app to iCloud Drive. On a new phone, press Restore to carry on."]),
        ("Is there anything else to pay for?", ["You can finish everything without paying. The game is free to download, with no ads and no gacha, and the whole story and every spirit can be earned by playing. The Shop in the game sells house pets, the angels and the cloud, and more room in the spirit bag and the ranch's gathering crew. Each is bought once; only extra house pets, used for strengthening, can be bought again. See “What does the Shop sell?” in the questions about the game."]),
        ("What if I meet a badly behaved player in a public room?", ["Public rooms in far-away play let people who do not know each other play together. Before the first use you agree to the public room rules: no obscene or offensive names, and no harassing other players.", "If someone breaks the rules, tap Report next to them in the room list or in the room. Reports go to the team; we act on them within 24 hours, and players who break the rules are removed from public rooms.", "Reporting also adds the player to your block list: they cannot join rooms you host, and their public rooms no longer appear in your list. A host can also remove a player from the party.", "Offensive names are stopped by the game; other players see them as stars."]),
        ("How do I reach you?", ["Leave a comment or send us a message on the Facebook page. When reporting a problem, the device model, system version and a screenshot help us find the cause faster."]),
    ]),
}

# v96 (Jaychen 2026-12-04): questions players asked while testing — how the game works, in plain words
FAQ = {
    "zh": ("遊戲問答", [
        ("怎麼收服星靈？", ["戰鬥中按「捕捉」，選一顆星靈球丟出去。對方體力越低、星靈球越好、你的等級比牠高，越容易成功；讓牠睡著、被束縛或被安撫時也比較好抓。", "星靈背包滿了就抓不了新的，先到星靈小屋寄放，或在選單的「星靈」頁放生。"]),
        ("怎麼知道一隻星靈抓過沒？", ["戰鬥中看名字的顏色：金色是還沒收服過的，白色是已經收服過的。", "圖鑑可以按島篩選，也可以只看「還沒收服」的；見過的星靈會寫出牠住在哪裡。"]),
        ("同一個地方的星靈等級差多少？", ["同一區的野生星靈最多只差 4 級，例如晨露草原是 Lv.2～4。走進一張地圖時，畫面上方會寫出這裡的野生星靈等級。", "如果你的星靈之間等級差很多，通常是因為上場次數不同，見下一題。"]),
        ("經驗值怎麼分？", ["主角和有上場戰鬥的星靈，每隻都拿到整份經驗，不是平分。", "背包前 5 隻裡這場沒上場的，一起平分 30%。第 6 隻以後的備用星靈和牧場休息區的星靈拿不到。", "想讓新抓的星靈追上進度，可以把牠送到牧場的「星靈學校」。"]),
        ("星靈學校是什麼？", ["牧場裡的設施。把星靈寄放在牧場休息區，再送去上學，之後你每打贏一場，牠就拿到那場一半的經驗。", "最高練到隊伍裡最高等的星靈再少 5 級。一開始有 2 個名額，可以花金幣擴建到 4 個；入學要付一次學費。上學期間不能出戰，到星靈小屋領回就放學了。"]),
        ("MP 會自己回滿嗎？", ["會慢慢回。在地圖上，主角和背包裡的星靈每分鐘回復最大 HP 和 MP 的 5%；戰鬥中不會自己回，打完剩多少，就從那裡接著回。倒下的星靈不會自己恢復。", "想馬上回滿，可以到旅館休息，或喝 MP 藥。掛機時可以設定 MP 低於幾 % 就自動喝。"]),
        ("情緒是什麼？", ["每隻星靈都有情緒，60 是平常。越高戰鬥越強（最多 +20%），越低越弱（最多 −30%）。", "星靈在戰鬥中倒下，情緒會直接歸 0。到旅館休息、餵零食就會恢復；連續出戰太多場也會累，休息一下就好。"]),
        ("主角倒下會怎樣？", ["主角倒下，戰鬥還會繼續，由星靈接著打；要整隊都倒下才算輸。", "打輸了會回到最後休息的城鎮，體力和 MP 剩 30%。等級、裝備、星靈和金幣都不會掉。"]),
        ("掛機怎麼用？", ["在有野生星靈的野外或迷宮，按地圖下面的「掛機」。角色會自己去找星靈，用自動戰鬥一場一場打。", "可以選要打幾場、遇到稀有星靈要不要停下來，也可以設定自動喝藥：HP、MP 各自低於幾 % 就喝、要用哪幾種藥，或乾脆不喝。推搖桿或按「停止」隨時可以接手。"]),
        ("合擊是什麼？", ["同一回合裡，只要有兩位以上的我方成員（主角、星靈、隊友都算）選「攻擊」打同一隻敵人，就會一起發動合擊；用技能或道具的不算。", "最多 5 位一起出手；每多 1 位，每一擊傷害 +10%，最多 +40%。敵人在合擊途中倒下，合擊就結束，還沒出手的成員這回合也算用掉了。"]),
        ("自動戰鬥會放技能嗎？", ["會。可以用的攻擊技能會輪流放，對方怕的屬性優先；MP 會留一點給喝藥。主角或星靈體力低時，會先用防禦技或補血。"]),
        ("技能是做什麼用的？", ["戰鬥中打開技能選單，每顆按鈕下面都有一行說明，例如「單體物理，威力 130」「自己：護盾 2 回合」。按鈕顏色也分了種類：橘色是物理、紫色是魔法、綠色是回復、藍色是輔助。", "選單的「手冊」裡有「技能說明」，列出主角和隊伍裡每隻星靈的每一招。"]),
        ("重複抓到的星靈有什麼用？", ["可以拿來強化同一條進化線的星靈：在選單的「星靈」頁按「強化」，選一隻當素材。每強化一級全部能力 +3%，最多 +10。", "等級越高越容易失敗（+1 一定成功，+5 是 45%，+10 只有 5%）。失敗時拿去的那隻會離開，但等級不會掉。"]),
        ("星靈怎麼進化？", ["等級和親密度到了就能進化，有些還需要道具。可以進化的星靈，在選單「星靈」頁的名字旁會出現「可進化」，點進去按「進化」就好。"]),
        ("怎麼騎星靈？", ["劇情開放騎乘之後，讓一隻可以騎的星靈當出戰的第一隻，地圖上就會出現「騎乘」按鈕。牠的親密度要到 300 才肯讓你騎。騎著走比較快。"]),
        ("一場戰鬥有回合限制嗎？", ["有。一般戰鬥最多 40 回合，首領戰和試煉塔的守護者（每 5 層一次）最多 80 回合。畫面左上角會寫現在是第幾回合。", "打滿還沒分出勝負，隊伍就會撤退，不算打贏，也沒有經驗和戰利品。在野外會留在原地，體力和 MP 維持剩下的量；在試煉塔算挑戰失敗。", "常常打滿的話，先解決會補血的敵人、多用對方怕的屬性，或提升等級和裝備；也可以和朋友組隊，或雇用旅人幫忙。"]),
        ("逃跑一直失敗怎麼辦？", ["逃跑成功率看速度，你的隊伍比對手快就容易逃。每失敗一次，下一次的成功率會再高一點。首領戰和試煉不能逃跑。"]),
        ("採集點為什麼不能採了？", ["採過的地方要等 1 分鐘才會長回來。長回來之前，走過去不會出現「採集」。釣點不用等，可以在原地一直釣。"]),
        ("怎麼換別的角色玩？", ["打開選單的「存檔／換角」頁，按「回主選單（換角色）」。會先自動存檔，之後可以選別的角色，或開新的旅程。"]),
    ]),
    "en": ("Game questions", [
        ("How do I catch a spirit?", ["In battle, choose Catch and throw a spirit ball. The lower its HP, the better the ball and the higher your level compared with its own, the likelier it is to work. A spirit that is asleep, bound or soothed is easier to catch too.", "When your spirit bag is full you cannot catch more: leave some at the Spirit House, or release one from the Spirits page of the menu."]),
        ("How can I tell whether I have caught a spirit before?", ["Look at its name in battle: gold means you have never caught one, white means you have.", "The field guide can show one isle at a time, or only the ones you have not caught yet; a spirit you have seen shows where it lives."]),
        ("How far apart are the levels of the spirits in one place?", ["Wild spirits in one area are at most 4 levels apart: on Morningdew Meadow, for example, Lv.2 to 4. When you enter a map, the banner at the top says the level of its wild spirits.", "If your own spirits are far apart in level, it is usually because some fight more often than others: see the next question."]),
        ("How is experience shared?", ["Your hero and every spirit that fought get the full amount each; it is not split.", "Spirits among the first five in your bag that did not come out share 30% between them. Spare spirits from the sixth on, and those resting at the ranch, get none.", "To help a new spirit catch up, send it to the Spirit School at your ranch."]),
        ("What is the Spirit School?", ["A building at your ranch. Leave a spirit in the ranch's rest area and send it to school: every battle you win then gives it half of that battle's experience.", "It can reach up to 5 levels below the strongest spirit in your party. There are 2 places at first and you can expand to 4 with gold; each pupil pays a fee once. Pupils cannot fight; take one back at the Spirit House and school is over."]),
        ("Does MP refill by itself?", ["Yes, little by little. Out on the map, your hero and the spirits in your bag get back 5% of their maximum HP and MP every minute. Nothing comes back by itself during a battle, and a fallen spirit does not recover this way.", "To fill up at once, rest at an inn or drink a mana potion. While auto-hunting you can choose to drink one when MP falls below a percentage."]),
        ("What is mood?", ["Every spirit has a mood; 60 is normal. Higher makes it fight better (up to +20%), lower makes it worse (down to −30%).", "A spirit that falls in battle drops to 0 mood. Rest at an inn or feed it snacks and it recovers; too many battles in a row tire it out, and a rest fixes that too."]),
        ("What happens when my hero falls?", ["The battle goes on and your spirits keep fighting; you only lose when the whole party is down.", "After a loss you return to the last town you rested in with 30% of your HP and MP. You keep your level, gear, spirits and gold."]),
        ("How does auto-hunting work?", ["On a field or in a dungeon with wild spirits, press Auto-hunt under the map. Your hero walks up to spirits and fights them one battle after another on auto.", "You choose how many battles, whether to stop for a rare spirit, and how potions are used: below what percentage of HP and of MP to drink, which potions, or none at all. Move the stick or press Stop to take over at any time."]),
        ("What is a Combo?", ["In one round, when two or more members of your side (hero, spirits and teammates all count) choose Attack on the same foe, they strike together in a Combo. Skills and items do not count.", "Up to 5 can join. Each extra member adds +10% to every blow, up to +40%. If the foe falls part-way, the Combo ends, and the members who had not struck yet have still used their turn."]),
        ("Does auto battle use skills?", ["Yes. It takes turns with every attack skill it can use, choosing ones the foe is weak to first, and keeps a little MP for potions. When someone is low on HP it guards or heals first."]),
        ("What does each skill do?", ["In battle, open the skill menu: every button has a line saying what it does, such as “Single foe, physical, power 130” or “Self: shield for 2 turns”. The colour shows the kind: orange physical, violet magic, green healing, blue support.", "The Handbook in the menu has a Skills page listing every move of your hero and of each spirit in your party."]),
        ("What can I do with a spirit I caught twice?", ["Use it to strengthen another spirit of the same evolution line: on the Spirits page of the menu, press Strengthen and pick one to give. Each step adds 3% to every stat, up to +10.", "Higher steps fail more often (+1 always works, +5 has a 45% chance, +10 only 5%). On a failure the one you gave is gone, but the level never drops."]),
        ("How do spirits evolve?", ["Once a spirit reaches the right level and bond (some also need an item), it can evolve. Spirits that can evolve are marked on the Spirits page of the menu; open one and press Evolve."]),
        ("How do I ride a spirit?", ["Once riding opens in the story, put a spirit that can be ridden first in your party and a Ride button appears on the map. It lets you ride once its bond reaches 300. Riding is faster than walking."]),
        ("Is there a limit on rounds in a fight?", ["Yes. An ordinary fight lasts up to 40 rounds. Boss fights and the Trial Tower's guardians (every 5th floor) last up to 80. The top left of the screen shows the current round.", "If nobody has won by then, your party falls back. It does not count as a win and gives no experience or loot. In the wild you stay where you are with the HP and MP you had left; in the Trial Tower it counts as a failed attempt.", "If you often run out of rounds, take down foes that heal first, use elements they are weak to, or raise your level and gear. You can also team up with friends or hire a traveller."]),
        ("I keep failing to run away.", ["Your chance depends on speed: the faster your party is than the foes, the easier it is. Every failed try makes the next one a little likelier. You cannot run from bosses or trials."]),
        ("Why can I not gather from a spot?", ["A spot you have gathered from takes one minute to grow back. Until then, walking up to it does not offer Gather. Fishing spots need no wait: you can keep fishing where you stand."]),
        ("How do I play another character?", ["Open the Save / Switch page of the menu and press Back to the main menu. The game saves first; then you can choose another character or start a new journey."]),
    ]),
}

EPIC = "https://legal.epicgames.com/epicgames/privacy-policy"
APPLE = "https://www.apple.com/legal/privacy/"
PRIVACY = {
    "zh": ("隱私權政策", "最後更新：", [
        ("簡單說", ["《星芽の物語：失落的四季島》（以下稱「本遊戲」）沒有帳號系統、沒有廣告、沒有分析或追蹤工具。我們不收集、不保存、也不販售你的個人資料，我們自己也沒有伺服器。"]),
        ("存檔", ["遊戲進度只存在你的裝置上，不會傳給我們。刪除 App 會一起刪掉存檔。"]),
        ("附近好友連線", ["用同一個 Wi-Fi、手機熱點或藍牙和身邊的朋友一起玩時，遊戲資料（例如你取的角色名稱、隊伍和戰鬥指令）只在參加的裝置之間直接傳送，不會經過我們。", "為此，本遊戲會向系統要求「區域網路」和「藍牙」的權限，這兩個權限只用在這個功能。"]),
        ("遠距連線（要不要用由你決定）", ["用房間代碼和不在身邊的朋友連線時，本遊戲會使用第三方服務 Epic Online Services（Epic Games, Inc.）來找到房間並建立連線。", "使用這個功能時，遊戲會在該服務上以一組匿名的裝置識別碼登入（不需要帳號，不含你的姓名或電子信箱），並傳送房間代碼、你取的角色名稱所組成的房間名稱，以及建立連線必需的網路資訊（例如 IP 位址）。遊戲資料在玩家的裝置之間傳送；直接連不上時，會經由 Epic 的中繼伺服器轉送。", '隊伍語音（可在設定裡關掉）：在遠距連線的房間裡，你按住說話（或選擇一直開著麥克風）時，麥克風的聲音會經由 Epic Online Services 即時傳給同一個房間的隊友。遊戲不錄音、不保存聲音；第一次使用時，系統會先問你是否允許使用麥克風。', '使用遠距連線時，Epic Online Services 也可能依它的隱私權政策，收集使用情形與效能資料用於分析。', 'Epic Games 如何處理這些資料，請見 <a href="%s" rel="noopener">Epic Games 隱私權政策</a>。不使用遠距連線，就不會有任何資料送到這個服務。' % EPIC]),
        ("公開房間與檢舉", ["你把遠距連線的房間設成公開時，房間名稱、你的角色名稱和等級會顯示在房間列表裡，使用房間列表的玩家都看得到。不設成公開，就只有拿到房間代碼的人看得到。", "你檢舉一位玩家時，遊戲會經由 Epic Online Services 把這些資料送給製作團隊：你和對方的匿名識別碼、對方的角色名稱和房間名稱、你選的檢舉原因。我們只用它來處理檢舉。", "封鎖名單只存在你的裝置上。"]),
        ("購買", ["遊戲裡的購買由 App Store 或 Google Play 處理，付款資料只交給它們，我們拿不到你的卡號或付款資料。買過哪些項目會記在你的裝置上，也能向商店查詢來「恢復購買」；你自己匯出的存檔備份裡，也會記著加買的家寵。"]),
        ("Game Center", ['成就由 Apple 的 Game Center 處理，適用 <a href="%s" rel="noopener">Apple 的隱私權政策</a>。你可以在裝置的設定裡關閉 Game Center。' % APPLE]),
        ("相機、麥克風、相簿和位置", ["本遊戲不使用相機和相簿，也不取得你的位置；麥克風只用在上面說的隊伍語音。遊戲裡的「相機」拍的是遊戲畫面，照片只存在遊戲自己的資料夾裡。"]),
        ("兒童", ["本遊戲不向任何人收集個人資料，兒童也一樣。"]),
        ("這個網站", ["這個網站不使用 Cookie，也沒有放任何追蹤程式。網站放在 GitHub Pages 上，GitHub 可能會像一般網站主機一樣記錄來訪的 IP 位址。"]),
        ("政策的更動與聯絡方式", ["這份政策有更動時，我們會更新這一頁和上面的日期。有任何問題，請到粉絲頁留言或傳訊息給我們。"]),
    ]),
    "en": ("Privacy policy", "Last updated: ", [
        ("In short", ["Starbud Chronicles: The Lost Isles of the Four Seasons (“the game”) has no accounts, no ads and no analytics or tracking tools. We do not collect, keep or sell your personal data, and we run no servers of our own."]),
        ("Your save", ["Your progress is kept only on your device and is never sent to us. Deleting the app deletes the save with it."]),
        ("Playing with friends nearby", ["When you play with friends on the same Wi-Fi, a phone hotspot or Bluetooth, game data (such as the name you gave your hero, your party and your battle commands) travels directly between the devices taking part. It does not pass through us.", "For this the game asks the system for Local Network and Bluetooth permission. Both are used for this feature only."]),
        ("Linking by room code (your choice)", ["When you use a room code to link with friends who are far away, the game uses a third-party service, Epic Online Services (Epic Games, Inc.), to find the room and set up the link.", "While you use this feature, the game signs in to that service with an anonymous device identifier (no account, and nothing that contains your name or email address) and sends the room code, a room name made from the name you gave your hero, and the network information needed to connect, such as your IP address. Game data travels between the players' devices; when a direct link is not possible it is relayed through Epic's servers.", 'Party voice (can be turned off in Settings): in a far-away room, while you hold to talk (or if you choose to keep the microphone on), your microphone is sent live through Epic Online Services to the players in the same room. The game does not record or keep any voice; the first time, your device asks whether the game may use the microphone.', 'While you use room codes, Epic Online Services may also collect usage and performance data for analytics under its own privacy policy.', 'How Epic Games handles this data is described in the <a href="%s" rel="noopener">Epic Games Privacy Policy</a>. If you do not use room codes, nothing is sent to this service.' % EPIC]),
        ("Public rooms and reports", ["When you make a far-away room public, the room name and your hero's name and level are shown in the room list, where anyone using the list can see them. If you do not make it public, only people with the room code can see it.", "When you report a player, the game sends these to the team through Epic Online Services: your and the other player's anonymous identifiers, the other player's hero name and room name, and the reason you picked. We use them only to handle the report.", "Your block list is kept only on your device."]),
        ("Purchases", ["Purchases in the game are handled by the App Store or Google Play. Your payment details go only to them; we never receive your card number or payment details. What you have bought is noted on your device, and the game can ask the store about it to restore your purchases. A save backup you export also notes the extra house pets you bought."]),
        ("Game Center", ['Achievements are handled by Apple\'s Game Center under <a href="%s" rel="noopener">Apple\'s privacy policy</a>. You can turn Game Center off in your device settings.' % APPLE]),
        ("Camera, microphone, photos and location", ["The game does not use the camera or your photo library, and does not read your location; the microphone is used only for party voice, described above. The in-game “camera” takes pictures of the game itself, and they stay in the game's own folder."]),
        ("Children", ["The game collects personal data from no one, children included."]),
        ("This website", ["This website uses no cookies and carries no tracking scripts. It is hosted on GitHub Pages, and GitHub may log visitors' IP addresses as any web host does."]),
        ("Changes and contact", ["When this policy changes we will update this page and the date above. If you have any questions, leave a comment or send us a message on the Facebook page."]),
    ]),
}


def e(text):
    return html.escape(text, quote=True)


def head(t, lang, title, desc, depth, page):
    up = "../" * depth
    canonical = ("en/" if lang == "en" else "") + ("" if page == "index.html" else page)
    alt_zh = "../" * depth + ("" if page == "index.html" else page) if lang == "en" else None
    lines = [
        "<!DOCTYPE html>",
        '<html lang="%s">' % t["lang"],
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % e(title),
        '<meta name="description" content="%s">' % e(desc),
        '<meta property="og:title" content="%s">' % e(title),
        '<meta property="og:description" content="%s">' % e(desc),
        '<meta property="og:type" content="website">',
        '<meta property="og:image" content="%sassets/og.jpg">' % up,
        '<meta name="twitter:card" content="summary_large_image">',
        '<link rel="icon" href="%sassets/favicon.png">' % up,
        '<link rel="apple-touch-icon" href="%sassets/apple-touch-icon.png">' % up,
        '<link rel="preload" href="%sassets/huninn-subset.woff2" as="font" type="font/woff2" crossorigin>' % up,
        '<link rel="stylesheet" href="%sassets/site.css">' % up,
        "</head>",
    ]
    return "\n".join(lines)


def bar(t, lang, depth, page):
    up = "../" * depth
    links = []
    for href, label in t["nav"]:
        if href.startswith("#") and page != "index.html":
            href = "index.html" + href
        links.append('<a href="%s">%s</a>' % (href, e(label)))
    # on a phone the page links fold into one 「選單」 button (no script: a <details>), next to the language menu
    menu = '<details class="menu"><summary>%s</summary><div>%s</div></details>' % (MENU_WORD[lang], "".join(links))
    return ('<header class="bar"><a class="home" href="%s"><img src="%sassets/favicon.png" alt="" width="40" height="40"><span>%s</span></a>'
            '<nav aria-label="%s"><span class="links">%s</span>%s%s%s</nav></header>%s') % (
        "index.html" if page != "index.html" else "#top", up, e(t["home"]), t.get("site", "Site"), "".join(links), find_link(lang, page), menu, lang_menu(lang, depth, page), "" if page == "index.html" else notice(lang))


def find_link(lang, page):
    """v2026-12-21: keyword search (a friend asked whether the site had one). Shown on phones too, next to the menu."""
    import site_search
    word = site_search.T[lang]["title"]
    return '<a class="find" href="search.html"%s aria-label="%s"><span aria-hidden="true">🔍</span><span class="w">%s</span></a>' % (
        ' aria-current="page"' if page == "search.html" else "", e(word), e(word))


SEARCH_TRY = {
    "zh": ["炎炎龍", "魔力水", "心得書", "暗雷", "釣魚"],
    "zh-cn": ["炎炎龙", "魔力水", "心得书", "暗雷", "钓鱼"],
    "en": ["Emberling", "Ether", "skill book", "Fishing"],
    "ja": ["エンエンリュウ", "魔力水", "釣り"],
    "ko": ["활활용", "마력수", "낚시"],
}


def search_page(lang):
    import site_search
    t = T[lang]
    st = site_search.T[lang]
    depth = depth_of(lang)
    title = "%s | %s" % (st["title"], t["home"]) if west(lang) else "%s｜%s" % (st["title"], t["home"])
    return "\n".join([head(t, lang, title, st["desc"], depth, "search.html"), '<body class="page">', bar(t, lang, depth, "search.html"),
                      site_search.body(lang, SEARCH_TRY[lang]), foot(t, lang, depth, "search.html"), "</body>\n</html>\n"])


MENU_WORD = {"zh": "選單", "zh-cn": "菜单", "en": "Menu", "ja": "メニュー", "ko": "메뉴"}


def lang_href(lang, to, page):
    href = "../" * depth_of(lang) + LANG_DIR[to] + ("" if page == "index.html" else page)
    return href or "index.html"


def lang_menu(lang, depth, page):
    items = "".join('<a href="%s" lang="%s"%s>%s</a>' % (lang_href(lang, l, page), LANG_TAG[l], ' aria-current="page"' if l == lang else "", LANG_NAME[l]) for l in LANGS)
    return '<details class="langs"><summary>%s</summary><div>%s</div></details>' % (e(LANG_NAME[lang]), items)


# One line under the bar on every page while the site is ahead of the stores (used 2026-12-25 while 1.0.9 was in review):
# {"zh": "…", "en": "…", "ja": "…", "ko": "…", "zh-cn": "…"}. Empty = no line.
NOTICE = {
    "zh": "這裡寫的是最新的 1.0.10 版。Android 版已經可以下載，iPhone 版正在審核，通過後就能更新；「再買」家寵、新的麥克風詢問等新內容，從這一版開始。",
    "en": "These pages describe the newest version, 1.0.10. It is out now on Android and in review for iPhone, where you can update once it is approved. Buying extra house pets and the other new things start with it.",
    "ja": "このサイトの内容は最新のバージョン1.0.10のものです。Android版は配信中、iPhone版は審査中で、承認されるとアップデートできます。家ペットの追加購入などの新しい内容は、このバージョンからです。",
    "ko": "이 사이트는 최신 1.0.10 버전 내용입니다. Android 버전은 지금 받을 수 있고, iPhone 버전은 심사 중이며 승인되면 업데이트할 수 있습니다. 반려동물 추가 구매 등 새 내용은 이 버전부터입니다.",
    "zh-cn": "这里写的是最新的 1.0.10 版。Android 版已经可以下载，iPhone 版正在审核，通过后就能更新；“再买”家宠、新的麦克风询问等新内容，从这一版开始。",
}


def notice(lang):
    return '<p class="notice">%s</p>' % e(NOTICE[lang]) if NOTICE.get(lang) else ""


def fb_button(t, cls="btn"):
    if FB_URL:
        return '<a class="%s" href="%s" rel="noopener">%s</a>' % (cls, FB_URL, e(t["fb"]))
    return '<span class="%s waiting">%s</span>' % (cls, e(t["fb_wait"]))


def foot(t, lang, depth, page):
    links = "".join('<a href="%s">%s</a>' % (h, e(l)) for h, l in t["foot_nav"])
    if FB_URL:
        links += '<a href="%s" rel="noopener">Facebook</a>' % FB_URL
    links += "".join('<a href="%s" lang="%s">%s</a>' % (lang_href(lang, l, page), LANG_TAG[l], LANG_NAME[l]) for l in LANGS if l != lang)
    return '<footer class="foot"><div class="wrap"><div>%s<small>%s</small></div><nav aria-label="%s">%s</nav></div></footer>' % (
        e(t["foot"]), e(t["foot_small"]), t.get("footer", "Footer"), links)


def index(lang):
    t = T[lang]
    depth = depth_of(lang)
    up = "../" * depth
    out = [head(t, lang, t["title"], t["desc"], depth, "index.html"), '<body id="top">']
    out.append('<div class="hero">%s' % bar(t, lang, depth, "index.html"))
    out.append('<img class="logo" src="%s" alt="%s" width="880" height="476">' % (t["logo"], e(t["logo_alt"])))
    out.append('<picture><source media="(max-width: 820px)" srcset="%sassets/keyart-960.jpg"><img class="art" src="%sassets/keyart.jpg" alt="%s" width="1920" height="1080"></picture>' % (up, up, e(t["art_alt"])))
    out.append('<div class="sky"></div></div>')
    store = '<a class="btn" href="%s" rel="noopener">%s</a>' % (STORE_URL, e(t["store"])) if STORE_URL else ""
    store += '<a class="btn" href="%s" rel="noopener">%s</a>' % (PLAY_URL, e(t["play"]))
    out.append('<section class="opening"><div class="wrap"><div><h1>%s</h1><p class="lede">%s</p></div>'
               '<div><p class="soon">%s<small>%s</small></p><div class="cta">%s%s<a class="btn quiet" href="#isles">%s</a></div></div></div></section>' % (
                   e(t["h1"]), e(t["lede"]), e(t["soon"]), e(t["soon_small"]), store, fb_button(t), e(t["see"])))
    out.append(notice(lang))
    out.append('<section class="latest"><div class="wrap"><h2>%s</h2><div class="row">%s</div><p class="go"><a href="news.html">%s</a></p></div></section>' % (
        e(NEWS_W[lang]["title"]), news_items(lang, up, 3), e(NEWS_W[lang]["all"])))
    out.append('<main id="isles">')
    for tone, seal, h, p, img, cap, alt in t["isles"]:
        seal_cls = "seal" if len(seal) == 1 else "seal word"
        out.append('<section class="isle %s"><div class="wrap"><div><div class="%s" aria-hidden="true">%s</div><h2>%s</h2><p>%s</p></div>'
                   '<figure class="shot"><img src="%sassets/%s" alt="%s" width="1280" height="720" loading="lazy"><figcaption>%s</figcaption></figure></div></section>' % (
                       tone, seal_cls, e(seal), e(h), e(p), up, img, e(alt), e(cap)))
    out.append('<section class="album" id="album"><div class="wrap head"><h2>%s</h2><div class="turn"><button type="button" data-turn="-1" aria-label="%s">&#8249;</button><button type="button" data-turn="1" aria-label="%s">&#8250;</button></div></div><div class="strip" tabindex="0">' % (e(t["album_h"]), e(t["prev"]), e(t["next"])))
    for img, cap in t["album"]:
        out.append('<figure><img src="%sassets/%s" alt="%s" width="1280" height="720" loading="lazy"><figcaption>%s</figcaption></figure>' % (up, img, e(cap), e(cap)))
    out.append("</div></section>")
    vid = FILM_FILE[lang]
    if os.path.exists(os.path.join(ROOT, "assets", "video", vid + ".mp4")):
        h, p = FILM_T[lang]
        out.append('<section class="film" id="film"><div class="wrap"><h2>%s</h2><p>%s</p>'
                   '<video controls preload="none" playsinline poster="%sassets/video/%s.jpg" width="1280" height="720">'
                   '<source src="%sassets/video/%s.mp4" type="video/mp4"></video></div></section>' % (e(h), e(p), up, vid, up, vid))
    out.append('<section class="rest"><div class="wrap"><h2>%s</h2><ul>%s</ul></div></section>' % (e(t["rest_h"]), "".join("<li>%s</li>" % e(x) for x in t["rest"])))
    out.append("</main>")
    out.append(foot(t, lang, depth, "index.html"))
    out.append("""<script>
(function () {
  var strip = document.querySelector('.strip');
  if (!strip) return;
  function turn(by) {
    var step = strip.querySelector('figure').getBoundingClientRect().width + 18;
    strip.scrollBy({ left: by * step, behavior: 'smooth' });
  }
  document.querySelectorAll('[data-turn]').forEach(function (b) {
    b.addEventListener('click', function () { turn(Number(b.dataset.turn)); });
  });
  strip.addEventListener('keydown', function (ev) {
    if (ev.key === 'ArrowRight') { turn(1); ev.preventDefault(); }
    if (ev.key === 'ArrowLeft') { turn(-1); ev.preventDefault(); }
  });
})();
</script>""")
    out.append(NEWS_SCRIPT % 3)
    out.append("</body>\n</html>\n")
    return "\n".join(out)


def plain(lang, page, title, dated, sections, as_questions):
    t = T[lang]
    depth = depth_of(lang)
    out = [head(t, lang, "%s | %s" % (title, t["home"]) if west(lang) else "%s｜%s" % (title, t["home"]), sections[0][1][0][:150] if not as_questions else title, depth, page),
           '<body class="page">', bar(t, lang, depth, page), '<main><div class="wrap"><h1>%s</h1>' % e(title)]
    if dated:
        out.append('<p class="dated">%s%s</p>' % (e(dated), e(UPDATED[lang])))
    for h, paras in sections:
        out.append("<h2>%s</h2>" % e(h))
        for p in paras:
            out.append("<p>%s</p>" % (p if "<a " in p else e(p)))
    out.append("</div></main>")
    out.append(foot(t, lang, depth, page))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


# ---------------------------------------------------------------- the classes page (data: tools_classes.py)

CLS_T = {
    "zh": {"title": "職業與技能", "desc": "星芽の物語的 8 種職業：定位、導師、轉職試煉，以及每個職業的 16 個技能。",
           "lede": "8 種職業，各有一位導師、三段轉職試煉和 16 個技能。一開始會 2 個技能，Lv.5 通過轉職試煉再學會 2 個；Lv.30、Lv.60 通過導師的試煉，再各開放 8 個和 4 個；Lv.100 的試煉頒給你「精通」稱號。同一招用得越多越熟練，每 50 次威力 +5%，最多 +25%。下面的數字直接取自遊戲。",
           "pick": "選一個職業看看", "weapon": "武器", "growth": "成長最快", "mentor": "導師", "path": "轉職",
           "catch": "捕捉率 +%d 個百分點", "cols": ["開放", "技能", "MP", "對象", "效果"],
           "start": "在晨露村選定職業", "trial": "試煉：%s",
           "gloss_h": "狀態效果", "gloss_lede": "物理傷害看攻擊對防禦，魔法傷害看魔攻對魔防，技能的百分比乘在上面；回復量和護盾強度看施放者的魔攻。括號裡的百分比是附加狀態的機率，沒寫就是一定附加；「先手」的技能會比平常更早出手。",
           "gloss_cols": ["狀態", "效果"], "top": "回到職業列表"},
    "en": {"title": "Classes and Skills", "desc": "The 8 classes of Starbud Chronicles: their roles, mentors, class trials, and all 16 skills of each class.",
           "lede": "Eight classes, each with a mentor, three class trials and 16 skills. You start with 2 skills and learn 2 more by passing the class trial at Lv.5; passing your mentor's trials at Lv.30 and Lv.60 opens 8 and then 4 more, and the Lv.100 trial makes you a Master. The more you use a skill, the better you get: every 50 uses add 5% power, up to 25%. The numbers below come straight from the game.",
           "pick": "Pick a class", "weapon": "Weapon", "growth": "Grows fastest", "mentor": "Mentor", "path": "Class path",
           "catch": "+%d percentage points to catch rate", "cols": ["Opens", "Skill", "MP", "Target", "Effect"],
           "start": "Choose your class in Morningdew Village", "trial": "Trial: %s",
           "gloss_h": "Status effects", "gloss_lede": "Physical damage weighs Attack against Defence, magic damage weighs Magic against Magic Defence, and the skill's percentage multiplies it. Healing and shield strength come from the caster's Magic. A percentage in brackets is the chance to add the status; none means it always lands. Skills that go first act earlier than usual.",
           "gloss_cols": ["Status", "Effect"], "top": "Back to the classes"},
}
GLOSS = [
    ("中毒／燃燒", "每回合扣最大 HP 的 4%／3%", "Poison / Burn", "Lose 4% / 3% of max HP each turn"),
    ("再生", "每回合回復最大 HP 的 5%", "Regen", "Recover 5% of max HP each turn"),
    ("冰凍、暈眩、睡眠", "不能行動", "Freeze, Stun, Sleep", "Cannot act"),
    ("沉默", "不能用魔法類技能，物理技能照用", "Silence", "No magic skills; physical skills still work"),
    ("緩速／加速", "速度 ×0.75／×1.25", "Slow / Haste", "Speed ×0.75 / ×1.25"),
    ("攻擊提升／弱化", "攻擊和魔攻 ×1.25／×0.75", "Attack Up / Weaken", "Attack and Magic ×1.25 / ×0.75"),
    ("防禦提升", "防禦和魔防 ×1.25", "Defence Up", "Defence and Magic Defence ×1.25"),
    ("破甲", "物理防禦 ×0.75", "Armor Break", "Physical Defence ×0.75"),
    ("護盾", "先替你吸收傷害", "Shield", "Absorbs damage before HP"),
    ("嘲諷", "敵人的單體攻擊優先打他", "Taunt", "Foes aim their single attacks at this unit"),
    ("免疫", "不會被附加狀態", "Immune", "Cannot be given a status"),
    ("安撫、束縛", "捕捉率提高（×1.25；馴獸師的安撫最多 ×2）", "Soothe, Bind", "Easier to catch (×1.25; a Beast Tamer's Soothe up to ×2)"),
    ("解除異常", "清掉中毒、燃燒、冰凍、暈眩、沉默、緩速、破甲、睡眠、弱化、束縛", "Cures ailments", "Removes Poison, Burn, Freeze, Stun, Silence, Slow, Armor Break, Sleep, Weaken and Bind"),
]


def classes_page(lang):
    import json as _json
    t, k = T[lang], CLS_T[lang]
    li = LI[lang]
    depth = depth_of(lang)
    up = "../" * depth
    with open(os.path.join(ROOT, "classes_data.json"), encoding="utf-8") as f:
        data = load_data(f)
    title = ("%s | %s" if west(lang) else "%s｜%s") % (k["title"], t["home"])
    out = [head(t, lang, title, k["desc"], depth, "classes.html"), '<body class="page classes">', bar(t, lang, depth, "classes.html"),
           '<main><div class="wrap"><h1 id="list">%s</h1><p class="lede">%s</p>' % (e(k["title"]), e(k["lede"]))]
    out.append('<nav class="picker" aria-label="%s">' % e(k["pick"]))
    for c in data:
        out.append('<a href="#%s"><img src="%sassets/classes/%s.png" alt="" width="96" height="96" loading="lazy"><b>%s</b><span>%s</span></a>' % (
            c["id"], up, c["id"], e(c["name"][li]), e(c["role"][li])))
    out.append("</nav>")
    for c in data:
        name = c["name"][li]
        out.append('<section class="cls" id="%s"><header><img src="%sassets/classes/%s.png" alt="" width="168" height="168" loading="lazy">'
                   '<div><h2>%s</h2><p class="role">%s</p><p>%s</p></div></header>' % (c["id"], up, c["id"], e(name), e(c["role"][li]), e(c["blurb"][li])))
        m = c["mentor"]
        mentor = ("%s, %s (%s)" if west(lang) else ("%s（%s、%s）" if lang == "ja" else "%s（%s，%s）")) % (m["name"][li], m["title"][li], m["place"][li])
        growth = (" > " if west(lang) else "＞").join(c["growth"][li])
        if c["catch_bonus"]:
            growth += ("; " if west(lang) else "；") + k["catch"] % c["catch_bonus"]
        out.append('<dl class="facts"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl>' % (
            e(k["weapon"]), e(c["weapon"][li]), e(k["growth"]), e(growth), e(k["mentor"]), e(mentor)))
        if m["line"][li]:
            out.append('<blockquote>%s</blockquote>' % e(("“%s”" if west(lang) else "「%s」") % m["line"][li]))
        steps = ['<li><b>Lv.5</b>%s</li>' % e(k["start"])]
        for r in c["ranks"]:
            ttl = r["title"][li]
            if lang == "en" and ttl in ("Specialist", "Master"):
                ttl = "%s %s" % (ttl, name)
            steps.append('<li><b>Lv.%d</b>%s<small>%s</small></li>' % (r["lv"], e(ttl), e(k["trial"] % r["trial"][li])))
        out.append('<ol class="path" aria-label="%s">%s</ol>' % (e(k["path"]), "".join(steps)))
        out.append('<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>' % "".join("<th>%s</th>" % e(h) for h in k["cols"]))
        for s in c["skills"]:
            out.append('<tr class="t%d"><td>%s</td><th scope="row">%s</th><td class="num">%d</td><td>%s</td><td>%s</td></tr>' % (
                s["tier"], e(s["stage"][li]), e(s["name"][li]), s["mp"], e(s["target"][li]), e(s["effect"][li])))
        out.append('</tbody></table></div><p class="back"><a href="#list">%s</a></p></section>' % e(k["top"]))
    out.append('<section class="gloss" id="status"><h2>%s</h2><p>%s</p><div class="scroll"><table><thead><tr>%s</tr></thead><tbody>' % (
        e(k["gloss_h"]), e(k["gloss_lede"]), "".join("<th>%s</th>" % e(h) for h in k["gloss_cols"])))
    for g0, g1 in GLOSS_L[lang]:
        out.append('<tr><th scope="row">%s</th><td>%s</td></tr>' % (e(g0), e(g1)))
    out.append("</tbody></table></div></section></div></main>")
    out.append(foot(t, lang, depth, "classes.html"))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


def stamp(text):
    """Every assets/ file gets ?v=<first bytes of its hash>, so a changed picture is fetched again at once
    instead of the browser showing the one it kept (GitHub Pages lets browsers keep files for 10 minutes)."""
    import hashlib, re
    def fix(m):
        path = os.path.join(ROOT, "assets", m.group(2))
        if not os.path.exists(path) or path.endswith(".woff2"):   # the font is named in site.css too: keep one URL
            return m.group(0)
        h = hashlib.md5(open(path, "rb").read()).hexdigest()[:8]
        return "%sassets/%s?v=%s" % (m.group(1), m.group(2), h)
    return re.sub(r'((?:\.\./)?)assets/([\w.-]+)(?=["\s])', fix, text)


# ---------------------------------------------------------------- the Book of Tales (story_zh.md / story_en.md)

STORY_T = {
    "zh": {"file": "story_zh.md", "title": "物語之書", "desc": "書靈伊索唸給你聽的童話：一個人帶著一隻小小的星靈，一座島一座島地把四季找回來。星芽の物語的完整故事，附插圖。",
           "kicker": "星芽の物語的童話", "lede": "書靈伊索唸給你聽的故事。如果聽累了，就把書闔上；伊索會在這一頁等你。",
           "toc": "目錄", "end_cta": "想親自走一遍這個故事嗎？", "back": "回到首頁", "top": "回到目錄",
           "cover_alt": "打開的古書發出柔光，書頁上浮出五座四季的島和雲上的古城，白色的小星靈噗星坐在書頁邊緣",
           "alts": ["主角坐在花樹下，和會說話的書伊索一起眺望雲海上的古城", "夜晚的森林，主角抱起倒木旁發光的白色小星靈", "春島的溪邊，主角和米露輕聲引導躲在樹根裡的幼獸",
                    "夏島的火山洞口，主角和凱伊看向被機器困住的赤焰龍王", "秋島的豐收祭，鐘樓前一片停在空中的楓葉", "極光流進冰晶洞，冰鏡裡映出朦朧的花路",
                    "主角推開古城圖書館的大門，發光的書在裡面等著", "主角、諾克斯和噗星望著停在海平線上的太陽", "望月鎮茶屋的窗前，滿月、熱茶和一封空白的信"],
           "end_alt": "伊索闔成一本紫金色的古書，噗星蜷在書上睡著"},
    "en": {"file": "story_en.md", "title": "The Book of Tales", "desc": "The fairy tale Aesop the book spirit reads to you: someone sets out with a small, small spirit and brings the four seasons back, one isle at a time. The whole story of Starbud Chronicles, illustrated.",
           "kicker": "A Starbud Chronicles fairy tale", "lede": "The story Aesop the book spirit reads to you. If you grow tired of listening, just close the book; Aesop will wait for you on this page.",
           "toc": "Contents", "end_cta": "Would you like to walk this story yourself?", "back": "Back to the home page", "top": "Back to the contents",
           "cover_alt": "An open old book glows softly; five season isles and a city above the clouds float up from its pages, and Pop, the little white spirit, sits on its edge",
           "alts": ["The hero sits under a flowering tree with Aesop, the talking book, looking out at a city above the clouds", "A forest at night: the hero lifts a glowing little white spirit beside a fallen tree", "By a stream on the Spring Isle, the hero and Miru gently coax cubs out from tree roots",
                    "At the mouth of the volcano on the Summer Isle, the hero and Kai look at the Crimson Dragon King bound by a machine", "The Harvest Festival on the Autumn Isle: a maple leaf hangs still in the air before the clock tower", "The aurora pours into the Crystal Cave; an ice mirror shows a misty path of flowers",
                    "The hero pushes open the doors of the old city's library, where a glowing book is waiting", "The hero, Nox and Pop watch the sun standing still on the horizon", "By the window of a tea house in Moonview Town: a full moon, hot tea and a blank letter"],
           "end_alt": "Aesop closed into a purple-and-gold book, with Pop curled up asleep on top"},
}
STORY_TONE = ["dusk", "sprout", "spring", "summer", "autumn", "winter", "dusk", "sunrise", "moon"]


def _story_parts(path):
    """[(title, [blocks])]: a block is ("p", text) / ("q", [lines]) / ("hr", "")."""
    parts, cur, quote = [], None, None
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        lines = f.read().split("\n")
    for raw in lines:
        line = raw.rstrip()
        if line.startswith("# "):
            continue
        if line.startswith("## "):
            cur = (line[3:].strip(), [])
            parts.append(cur)
            quote = None
            continue
        if cur is None:
            continue
        if line.startswith(">"):
            body = line[1:].strip()
            if quote is None:
                quote = []
                cur[1].append(("q", quote))
            if body:
                quote.append(body)
            continue
        quote = None
        if line == "---":
            cur[1].append(("hr", ""))
        elif line:
            cur[1].append(("p", line))
    return parts


def _inline(text):
    import re as _re
    return _re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(text))


def story_page(lang):
    t, k = T[lang], STORY_T[lang]
    depth = depth_of(lang)
    up = "../" * depth
    parts = _story_parts(k["file"])
    if lang == "zh-cn":
        parts = [(CN(ttl), [(kind, [CN(x) for x in v] if isinstance(v, list) else CN(v)) for kind, v in bl]) for ttl, bl in parts]
    title = ("%s | %s" if west(lang) else "%s｜%s") % (k["title"], t["home"])
    out = [head(t, lang, title, k["desc"], depth, "story.html").replace('assets/og.jpg">', 'assets/book/cover.jpg">'), '<body class="page story">', bar(t, lang, depth, "story.html")]
    out.append('<header class="cover"><picture><source media="(max-width: 820px)" srcset="%sassets/book/cover-960.jpg"><img src="%sassets/book/cover.jpg" alt="%s" width="1600" height="900"></picture>'
               '<div class="cover-text"><p class="kicker">%s</p><h1>%s</h1><p>%s</p></div></header>' % (up, up, e(k["cover_alt"]), e(k["kicker"]), e(k["title"]), e(k["lede"])))
    out.append('<main><nav class="toc wrap" id="contents" aria-label="%s"><h2>%s</h2><ol>' % (e(k["toc"]), e(k["toc"])))
    for i, (ttl, _b) in enumerate(parts):
        out.append('<li><a href="#part%d">%s</a></li>' % (i, e(ttl)))
    out.append("</ol></nav>")
    sep = ": " if west(lang) else "　"
    for i, (ttl, blocks) in enumerate(parts):
        label, _, name = ttl.partition(sep)
        if not name:
            label, name = "", ttl
        tone = STORY_TONE[i] if i < len(STORY_TONE) else "dusk"
        out.append('<section class="chapter %s" id="part%d"><figure class="plate"><picture><source media="(max-width: 820px)" srcset="%sassets/book/p%d-960.jpg">'
                   '<img src="%sassets/book/p%d.jpg" alt="%s" width="1600" height="900" loading="lazy"></picture></figure><div class="wrap">' % (
                       tone, i, up, i, up, i, e(k["alts"][i] if i < len(k["alts"]) else "")))
        out.append('<h2>%s<span>%s</span></h2>' % (('<small>%s</small>' % e(label)) if label else "", e(name)))
        for kind, val in blocks:
            if kind == "p":
                out.append("<p>%s</p>" % _inline(val))
            elif kind == "q":
                out.append("<blockquote>%s</blockquote>" % "".join("<p>%s</p>" % _inline(x) for x in val))
            else:
                out.append('<hr>')
        out.append('<p class="back"><a href="#contents">%s</a></p></div></section>' % e(k["top"]))
    out.append('<section class="fin wrap"><img src="%sassets/book/end.jpg" alt="%s" width="320" height="320" loading="lazy"><p>%s</p><div class="cta">%s<a class="btn quiet" href="index.html">%s</a></div></section>' % (
        up, e(k["end_alt"]), e(k["end_cta"]), fb_button(t), e(k["back"])))
    out.append("</main>")
    out.append(foot(t, lang, depth, "story.html"))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


# ---------------------------------------------------------------- the items page (data: tools_items.py)

ITM_T = {
    "zh": {"title": "道具說明", "desc": "星芽の物語的道具：回復藥、星靈球、零食、料理、技能書、心得書、卷軸、裝備與生活道具，數字直接取自遊戲。",
           "lede": "冒險中會用到的道具都在這裡。藥水、星靈球、零食和料理在各島的商店都買得到，很多也能自己做；技能書和心得書在星光王城的書商費南、浮空古城的歐米那裡，兩人賣的書不一樣，下面「哪裡拿」寫了是誰賣。下面的數字直接取自遊戲。",
           "toc": "這一頁有", "price": "價格", "from": "哪裡拿", "region": "地區",
           "potions": ("回復道具", "戰鬥中和地圖上都能用。HP、MP 的數字是固定回復量；寫著「特產」的是各島的特色飲料，同時回復又治狀態。夥伴倒下時，用復甦類道具讓牠站起來。星光王城的道具店一開始賣基本的回復藥、魔力水和大魔力水；之後每開通一座島，就多賣那座島的藥，價錢和島上一樣——春島：醒神鈴、復甦花；秋島：特效回復藥、特效魔力水、清喉糖、鬆綁油；冬島：星露回復藥、星露魔力水、暖暖薑茶；遺忘島：萬靈藥、復甦星露。各島的特產飲料還是只在自己的島上賣。", ["道具", "效果", "價格", "哪裡拿"]),
           "special": "特產",
           "balls": ("星靈球", "戰鬥中對野生星靈丟出。捕捉率會乘上球的倍率；野生星靈的 HP 越低、身上有睡眠或束縛之類的狀態，越好抓。", ["球", "捕捉率", "價格", "哪裡拿"]),
           "snacks": ("星靈零食", "在選單的星靈頁「餵食」。增加親密度；親密度高的星靈戰鬥時表現更好、心情也比較好。每種零食都有最愛它的星靈系列，餵給牠們效果更好。", ["零食", "親密度", "最愛的星靈", "價格", "哪裡拿"]),
           "dishes": ("料理", "吃下去之後的幾場戰鬥裡效果都在（同時只能有一種料理效果）。在食堂買，或在料理台用素材自己做；各島有各島的菜。", ["料理", "效果", "持續", "價格", "哪裡拿"]),
           "battles": "%d 場戰鬥",
           "books": ("技能書", "教星靈學會一招新技能。星靈最多會 4 招（Lv.60 第二形態可以 6 招），學新招會換掉最後一招；被換掉的招式之後可以在星靈頁重新想起來。", ["技能", "屬性", "MP", "效果", "價格"]),
           "insights": ("心得書", "主角讀了之後永久得到一項加成，每一本只能學一次。", ["心得", "效果", "價格", "哪裡拿"]),
           "scrolls": ("卷軸", "在道具店買，在地圖上使用。", ["卷軸", "效果", "價格"]),
           "gear": ("裝備", None, None),
           "gear_p": ["武器 %d 種、防具 %d 種（頭、身體、手、腳）、飾品 %d 種。每件裝備都有需要的等級，武器和防具也有限定的職業。",
                      "打倒野生星靈和頭目掉下來的裝備，可能比商店賣的更好：普通、精良（能力 ×1.08）、稀有（×1.15）、史詩（×1.25），Lv.90 的八把武器是傳說。",
                      "同一系列穿 3 件、5 件、6 件，所有能力再加 5%、10%、15%。",
                      "強化：在背包點選裝備，按「強化」，用星芽碎片和金幣讓它變強。每強化一級（+1），這件裝備的所有能力多 3%，最高可以強化到 +10。強化到 +5 之前一定成功；從 +6 開始可能失敗，失敗時這次的碎片和金幣會用掉，但已經強化的等級不會掉。強化過的裝備也能和朋友交易，會帶著強化等級。用不到的裝備可以按「分解」，換成星芽碎片。",
                      "選單的裝備頁有「一鍵換上最強」。"],
           "life": ("生活道具", None, None),
           "life_p": ["素材 %d 種：藥草、掉落物、礦石、木材、魚貝和稀有素材，用來製作藥水、料理、裝備和家具。地圖上的採集點、釣魚和戰鬥都拿得到。",
                      "星靈用品 %d 種：項圈、護符和小飾品，裝在星靈身上加能力，有的還帶屬性。",
                      "家具 %d 種，擺在自己的牧場；時裝 %d 種（帽子、背飾、披風、坐騎外觀），只改變外觀。",
                      "收藏品 %d 件：記憶碎片、風景、歌和照片，收齊一組就能在收集冊領獎勵。",
                      "重要道具 %d 種：任務的信件、通行證和鑰匙，不能賣也不能丟。"],
           "top": "回到目錄"},
    "en": {"title": "Items", "desc": "The items of Starbud Chronicles: potions, spirit balls, snacks, dishes, skill books, insight books, scrolls, equipment and life items, with numbers straight from the game.",
           "lede": "Everything you will use on the road. Potions, spirit balls, snacks and dishes are sold in the shops of every isle, and many can be made yourself; skill books and insight books are sold by Fernan the bookseller in Starlight Capital and by Omi in The Sky Ruins, each a different set (Where to get it, below, says who). The numbers below come straight from the game.",
           "toc": "On this page", "price": "Price", "from": "Where to get it", "region": "Isle",
           "potions": ("Restoratives", "Usable in battle and on the map. HP and MP figures are fixed amounts. The ones marked Specialty are each isle's own drinks, which restore and cure at once. Use a revival item to get a fallen partner back on its feet. The item shop in the Starlight Capital starts with the basic potions, ethers and Large Ether; each isle you open adds that isle's potions, at the same price as on the isle — Spring Isle: Waking Bell, Revive Flower; Autumn Isle: Super Potion, Super Ether, Throat Drop, Loosening Oil; Winter Isle: Stardew Potion, Stardew Ether, Warm Ginger Tea; Forgotten Isle: Panacea, Revive Stardew. Each isle's specialty drinks are still sold only on their own isle.", ["Item", "Effect", "Price", "Where to get it"]),
           "special": "Specialty",
           "balls": ("Spirit balls", "Thrown at a wild spirit in battle. The catch rate is multiplied by the ball's rate; the lower the wild spirit's HP, and with a status such as Sleep or Bind on it, the easier it is.", ["Ball", "Catch rate", "Price", "Where to get it"]),
           "snacks": ("Spirit snacks", "Fed from the Spirits page of the menu. They raise bond; a spirit with a high bond does better in battle and stays in a better mood. Each snack has a spirit line that loves it, and works better on them.", ["Snack", "Bond", "Loved by", "Price", "Where to get it"]),
           "dishes": ("Dishes", "Their effect lasts for the next few battles (one dish at a time). Buy them at a diner or cook them yourself from materials; every isle has its own food.", ["Dish", "Effect", "Lasts", "Price", "Where to get it"]),
           "battles": "%d battles",
           "books": ("Skill books", "Teach a spirit a new move. A spirit knows up to 4 moves (6 in its Lv.60 second form); a new move replaces the last one, and a replaced move can be remembered again from the Spirits page.", ["Skill", "Element", "MP", "Effect", "Price"]),
           "insights": ("Insight books", "The hero reads one and keeps its bonus for good. Each can be learned once.", ["Insight", "Effect", "Price", "Where to get it"]),
           "scrolls": ("Scrolls", "Sold at item shops and used on the map.", ["Scroll", "Effect", "Price"]),
           "gear": ("Equipment", None, None),
           "gear_p": ["%d weapons, %d pieces of armour (head, body, hands, feet) and %d accessories. Every piece has a level to wear it, and weapons and armour are for certain classes.",
                      "Pieces dropped by wild spirits and bosses can be better than the shop's: Common, Fine (stats ×1.08), Rare (×1.15) and Epic (×1.25). The eight Lv.90 weapons are Legendary.",
                      "Wear 3, 5 or 6 pieces of one series for another 5%, 10% or 15% on every stat.",
                      "Strengthening: pick a piece in the Bag and press Strengthen to spend Starbud shards and gold on it. Each step (+1) adds 3% to every stat of that piece, up to +10. Up to +5 it always works; from +6 it can fail, which uses up that attempt's shards and gold but never lowers the level already reached. Strengthened pieces can be traded with friends and keep their level. Pieces you no longer need can be taken apart into Starbud shards.",
                      "The Gear page of the menu has a one-tap Equip best."],
           "life": ("Life items", None, None),
           "life_p": ["%d materials: herbs, drops, ores, wood, fish and rare finds, for making potions, dishes, gear and furniture. Gathering spots on the map, fishing and battles all give them.",
                      "%d spirit items: collars, charms and trinkets worn by spirits for extra stats, some with an element.",
                      "%d pieces of furniture for your ranch, and %d outfits (hats, back pieces, capes and mount looks) that change only how you look.",
                      "%d keepsakes: memory fragments, views, songs and photos. Complete a set for a reward from the collection book.",
                      "%d key items: letters, passes and keys for quests. They cannot be sold or thrown away."],
           "top": "Back to the contents"},
}


def items_page(lang):
    import json as _json
    t, k = T[lang], ITM_T[lang]
    li = LI[lang]
    depth = depth_of(lang)
    with open(os.path.join(ROOT, "items_data.json"), encoding="utf-8") as f:
        d = load_data(f)
    c = d["counts"]
    title = ("%s | %s" if west(lang) else "%s｜%s") % (k["title"], t["home"])
    secs = ["potions", "balls", "snacks", "dishes", "books", "insights", "scrolls", "gear", "life"]
    out = [head(t, lang, title, k["desc"], depth, "items.html"), '<body class="page classes items">', bar(t, lang, depth, "items.html"),
           '<main><div class="wrap"><h1 id="list">%s</h1><p class="lede">%s</p>' % (e(k["title"]), e(k["lede"]))]
    out.append('<nav class="toc" aria-label="%s"><ul>%s</ul></nav>' % (e(k["toc"]), "".join('<li><a href="#%s">%s</a></li>' % (s, e(k[s][0])) for s in secs)))

    def table(cols, rows):
        h = '<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>' % "".join("<th>%s</th>" % e(x) for x in cols)
        body = []
        for r in rows:
            nm = r[0]
            if isinstance(nm, tuple):                      # (icon id, name): the game's own picture before the name
                pic = '<img src="%sassets/items/%s.webp" alt="" width="40" height="40" loading="lazy">' % ("../" * depth, nm[0]) if nm[0] else ""
                cells = ['<th scope="row"><span class="it">%s%s</span></th>' % (pic, e(nm[1]))]
            else:
                cells = ['<th scope="row">%s</th>' % e(nm)]
            for v in r[1:]:
                if isinstance(v, tuple):                   # (element id, element name): a tag in the element's colour
                    cells.append('<td><span class="eltag el %s">%s</span></td>' % (v[0], e(v[1])))
                    continue
                cells.append('<td class="num">%s</td>' % e(str(v)) if isinstance(v, int) else "<td>%s</td>" % e(v))
            body.append("<tr>%s</tr>" % "".join(cells))
        return h + "".join(body) + "</tbody></table></div>"

    def section(key, rows, extra=""):
        h, p, cols = k[key]
        out.append('<section class="cls" id="%s"><h2>%s</h2><p>%s</p>%s%s<p class="back"><a href="#list">%s</a></p></section>' % (
            key, e(h), e(p), table(cols, rows), extra, e(k["top"])))

    section("potions", [[(r["icon"], r["name"][li] + ("（%s）" % k["special"] if r["special"] and not west(lang) else (" (%s)" % k["special"] if r["special"] else ""))),
                         r["effect"][li], r["price"], r["from"][li]] for r in d["potions"]])
    section("balls", [[(r["icon"], r["name"][li]), r["rate"], r["price"], r["from"][li]] for r in d["balls"]])
    section("snacks", [[(r["icon"], r["name"][li]), "+%d" % r["bond"], r["fav"][li], r["price"], r["from"][li]] for r in d["snacks"]])
    h, p, cols = k["dishes"]
    parts = []
    for g in d["dishes"]:
        parts.append('<details><summary>%s（%d）</summary>%s</details>' % (e(g["region"][li]), len(g["rows"]), table(cols, [
            [(r["icon"], r["name"][li]), r["effect"][li], k["battles"] % r["battles"], r["price"], r["from"][li]] for r in g["rows"]])) if not west(lang) else
            '<details><summary>%s (%d)</summary>%s</details>' % (e(g["region"][li]), len(g["rows"]), table(cols, [
            [(r["icon"], r["name"][li]), r["effect"][li], k["battles"] % r["battles"], r["price"], r["from"][li]] for r in g["rows"]])))
    out.append('<section class="cls" id="dishes"><h2>%s</h2><p>%s</p>%s<p class="back"><a href="#list">%s</a></p></section>' % (e(h), e(p), "".join(parts), e(k["top"])))
    section("books", [[(r["icon"], r["name"][li]), (r.get("el", "none"), r["element"][li]), r["mp"], r["effect"][li], r["price"]] for r in d["books"]])
    section("insights", [[(r["icon"], r["name"][li]), r["effect"][li], r["price"], r["from"][li]] for r in d["insights"]])
    section("scrolls", [[(r["icon"], r["name"][li]), r["desc"][li], r["price"]] for r in d["scrolls"]])
    gp = k["gear_p"]
    paras = [gp[0] % (c["weapon"], c["armor"], c["accessory"])] + gp[1:]
    def strip(pics):
        return '<ul class="pics">%s</ul>' % "".join('<li><img src="%sassets/items/%s.webp" alt="" width="64" height="64" loading="lazy"><span>%s</span></li>' % (
            "../" * depth, p["icon"], e(p["name"][li])) for p in pics if p["icon"])
    out.append('<section class="cls" id="gear"><h2>%s</h2>%s%s<p class="back"><a href="#list">%s</a></p></section>' % (
        e(k["gear"][0]), strip(d["gear_pics"]), "".join("<p>%s</p>" % e(x) for x in paras), e(k["top"])))
    lp = k["life_p"]
    paras = [lp[0] % c["material"], lp[1] % c["pet_gear"], lp[2] % (c["furniture"], c["cosmetic"]), lp[3] % c["collectible"], lp[4] % c["key"]]
    out.append('<section class="cls" id="life"><h2>%s</h2>%s%s<p class="back"><a href="#list">%s</a></p></section>' % (
        e(k["life"][0]), strip(d["life_pics"]), "".join("<p>%s</p>" % e(x) for x in paras), e(k["top"])))
    out.append("</div></main>")
    out.append(foot(t, lang, depth, "items.html"))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


QST_T = {
    "zh": {"title": "任務攻略", "desc": "星芽の物語全部的分支委託與轉職試煉：誰會給、在哪裡、要做什麼、拿到什麼，附遊戲裡的人物和地點圖片。",
           "lede": "分支委託是村子和城鎮裡的人拜託你的事，跟主線分開，可以照自己的步調完成。這裡依照島嶼和地點，列出全部 %d 個委託（另有 %d 個二周目才有的委託），以及 8 個職業各 3 階的轉職試煉。找到委託人、跟他說話就能接。",
           "toc": "依島嶼", "giver": "委託人", "turn_in": "完成後回報給 %s", "lv": "Lv.%d 以上", "after": "先完成「%s」", "again": "二周目",
           "goals": "要做的事", "rewards": "報酬", "gold": "%d 金幣", "xp": "經驗 %d", "top": "回到上面", "at": "%s的委託",
           "trials": "轉職試煉", "trials_lede": "Lv.30、60、100 時，可以找自己職業的導師接受試煉，通過後職業升階，能力和技能都會變強。每個職業只會看到自己的試煉。",
           "mentor": "導師在%s", "n": "%d 個委託"},
    "en": {"title": "Quest guide", "desc": "Every side request and class trial in Starbud Chronicles: who gives it, where, what to do and what you get, with pictures from the game.",
           "lede": "Side requests are favours the people of the villages and towns ask of you, apart from the main story, to finish at your own pace. Here are all %d of them by isle and place (plus %d that appear only on a second journey), and the three class trials of each of the 8 classes. Find the person and talk to them to take a request.",
           "toc": "By isle", "giver": "Given by", "turn_in": "Report to %s when done", "lv": "Lv.%d and up", "after": "After “%s”", "again": "Second journey",
           "goals": "To do", "rewards": "Rewards", "gold": "%d gold", "xp": "%d EXP", "top": "Back to the top", "at": "Requests in %s",
           "trials": "Class trials", "trials_lede": "At Lv.30, 60 and 100, your class's mentor offers a trial. Pass it and your class moves up a rank, with stronger stats and skills. Each class sees only its own trials.",
           "mentor": "Mentor in %s", "n": "%d requests"},
    "ja": {"title": "クエスト攻略", "desc": "星芽の物語のサブ依頼と転職試験をすべて紹介。依頼人、場所、内容、報酬を、ゲームの人物と場所の画像つきで。",
           "lede": "サブ依頼は、村や町の人たちからのお願いごと。メインストーリーとは別に、自分のペースで進められます。ここでは島と場所ごとに全%d件の依頼（2周目だけの依頼が別に%d件）と、8つの職業それぞれ3段階の転職試験をまとめました。依頼人を見つけて話しかけると受けられます。",
           "toc": "島ごと", "giver": "依頼人", "turn_in": "完了したら%sに報告", "lv": "Lv.%d以上", "after": "「%s」のあと", "again": "2周目",
           "goals": "やること", "rewards": "報酬", "gold": "%dゴールド", "xp": "経験値 %d", "top": "上へ戻る", "at": "%sの依頼",
           "trials": "転職試験", "trials_lede": "Lv.30・60・100になると、自分の職業の師匠から試験を受けられます。合格すると職業のランクが上がり、能力とスキルが強くなります。試験は自分の職業のものだけが表示されます。",
           "mentor": "師匠は%sに", "n": "依頼 %d件"},
    "ko": {"title": "퀘스트 공략", "desc": "별싹 이야기의 모든 서브 의뢰와 전직 시험. 누가 주는지, 어디서, 무엇을 하고 무엇을 받는지 게임 속 인물과 장소 이미지와 함께 정리했습니다.",
           "lede": "서브 의뢰는 마을과 도시 사람들이 부탁하는 일입니다. 메인 스토리와 별개로 자기 페이스대로 진행할 수 있습니다. 여기서는 섬과 장소별로 의뢰 %d개 전부(2회차에만 나오는 의뢰 %d개 별도)와, 8개 직업의 3단계 전직 시험을 정리했습니다. 의뢰인을 찾아 말을 걸면 받을 수 있습니다.",
           "toc": "섬별", "giver": "의뢰인", "turn_in": "완료 후 %s에게 보고", "lv": "Lv.%d 이상", "after": "「%s」 완료 후", "again": "2회차",
           "goals": "할 일", "rewards": "보상", "gold": "%d 골드", "xp": "경험치 %d", "top": "위로", "at": "%s의 의뢰",
           "trials": "전직 시험", "trials_lede": "Lv.30, 60, 100이 되면 자기 직업의 스승에게 시험을 받을 수 있습니다. 합격하면 직업 등급이 오르고 능력치와 스킬이 강해집니다. 시험은 자기 직업의 것만 보입니다.",
           "mentor": "스승: %s", "n": "의뢰 %d개"},
}


def quests_page(lang):
    t, k = T[lang], QST_T[lang]
    li = LI[lang]
    depth = depth_of(lang)
    up = "../" * depth
    with open(os.path.join(ROOT, "quests_data.json"), encoding="utf-8") as f:
        d = load_data(f)
    obj = (lambda o: CN(o["zh"])) if lang == "zh-cn" else (lambda o: o[lang])
    q_ = ("“%s”" if west(lang) else "「%s」")
    title = ("%s | %s" if west(lang) else "%s｜%s") % (k["title"], t["home"])
    c = d["counts"]
    out = [head(t, lang, title, k["desc"], depth, "quests.html"), '<body class="page classes quests">', bar(t, lang, depth, "quests.html"),
           '<main><div class="wrap"><h1 id="list">%s</h1><p class="lede">%s</p>' % (e(k["title"]), e(k["lede"] % (c["side"], c["again"])))]
    toc = ['<li><a href="#%s">%s</a></li>' % (r["id"], e(r["name"][li])) for r in d["regions"]] + ['<li><a href="#trials">%s</a></li>' % e(k["trials"])]
    out.append('<nav class="toc" aria-label="%s"><ul>%s</ul></nav>' % (e(k["toc"]), "".join(toc)))

    def card(q, trial=False):
        meta = ['<span>%s</span>' % e(k["lv"] % q["level"])]
        if q["after"] and not trial:
            meta.append('<span>%s</span>' % e(k["after"] % q["after"][li]))
        if q["again"]:
            meta.append('<span class="again">%s</span>' % e(k["again"]))
        pic = '<img src="%sassets/quests/%s" alt="" width="80" height="120" loading="lazy">' % (up, q["giver"]["pic"]) if q["giver"]["pic"] else ""
        goals = "".join("<li>%s</li>" % e(obj(o)) for o in q["objectives"])
        if q.get("turn_in"):
            goals += '<li class="report">%s</li>' % e(k["turn_in"] % q["turn_in"][li])
        rw = []
        if q["gold"]:
            rw.append('<li>%s</li>' % e(k["gold"] % q["gold"]))
        if q["xp"]:
            rw.append('<li>%s</li>' % e(k["xp"] % q["xp"]))
        for it in q["items"]:
            ic = '<img src="%sassets/items/%s.webp" alt="" width="32" height="32" loading="lazy">' % (up, it["icon"]) if it["icon"] else ""
            rw.append('<li class="it">%s%s%s</li>' % (ic, e(it["name"][li]), " ×%d" % it["qty"] if it["qty"] > 1 else ""))
        intro = '<p class="say">%s</p>' % e(q_ % q["intro"][li]) if q["intro"][li] else ""
        return ('<article class="quest" id="%s"><div class="who">%s<span>%s<b>%s</b></span></div><div class="body"><h4>%s</h4><p class="meta">%s</p>%s'
                '<div class="cols"><div><h5>%s</h5><ul class="goals">%s</ul></div><div><h5>%s</h5><ul class="rw">%s</ul></div></div></div></article>') % (
            q["id"], pic, e(k["giver"]), e(q["giver"]["name"][li]), e(q["name"][li]), "".join(meta), intro, e(k["goals"]), goals, e(k["rewards"]), "".join(rw))

    for r in d["regions"]:
        out.append('<section class="cls isle" id="%s"><h2>%s</h2>' % (r["id"], e(r["name"][li])))
        for g in r["groups"]:
            fig = '<img src="%sassets/quests/%s" alt="" width="720" height="405" loading="lazy">' % (up, g["pic"]) if g["pic"] else ""
            out.append('<div class="place"><figure>%s<figcaption><b>%s</b><span>%s</span></figcaption></figure>' % (
                fig, e(k["at"] % g["name"][li]), e(k["n"] % len(g["quests"]))))
            out.append('<div class="quests-list">%s</div></div>' % "".join(card(q) for q in g["quests"]))
        out.append('<p class="back"><a href="#list">%s</a></p></section>' % e(k["top"]))
    out.append('<section class="cls isle" id="trials"><h2>%s</h2><p class="lede2">%s</p>' % (e(k["trials"]), e(k["trials_lede"])))
    for tc in d["trials"]:
        out.append('<div class="place trial"><h3><img src="%sassets/classes/%s.png" alt="" width="56" height="56" loading="lazy">%s<small>%s</small></h3>' % (
            up, tc["class"], e(tc["name"][li]), e(k["mentor"] % tc["where"][li])))
        out.append('<div class="quests-list">%s</div></div>' % "".join(card(q, True) for q in tc["quests"]))
    out.append('<p class="back"><a href="#list">%s</a></p></section>' % e(k["top"]))
    out.append("</div></main>")
    out.append(foot(t, lang, depth, "quests.html"))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


from link_guide import LINK_T


def link_page(lang):
    t, k = T[lang], LINK_T[lang]
    depth = depth_of(lang)
    up = "../" * depth
    title = ("%s | %s" if west(lang) else "%s｜%s") % (k["title"], t["home"])
    out = [head(t, lang, title, k["desc"], depth, "multiplayer.html"), '<body class="page guide">', bar(t, lang, depth, "multiplayer.html"),
           '<main><div class="wrap"><h1 id="list">%s</h1><p class="lede">%s</p>' % (e(k["title"]), e(k["lede"]))]
    out.append('<nav class="toc" aria-label="%s"><ul>%s</ul></nav>' % (e(k["title"]), "".join('<li><a href="#%s">%s</a></li>' % (sid, e(h)) for sid, h, *_ in k["sections"])))
    out.append('<section class="ways"><h2>%s</h2><div class="way-list">%s</div></section>' % (e(k["ways_h"]), "".join(
        '<div class="way"><h3>%s</h3><p class="for">%s</p><p>%s</p></div>' % (e(n), e(f), e(d)) for n, f, d in k["ways"])))
    for sid, h, intro, steps, pics in k["sections"]:
        out.append('<section class="step-sec" id="%s"><h2>%s</h2>' % (sid, e(h)))
        if intro:
            out.append('<p class="lede2">%s</p>' % e(intro))
        out.append('<ol class="steps">%s</ol>' % "".join("<li>%s</li>" % e(x) for x in steps))
        if pics:
            out.append('<div class="shots n%d">%s</div>' % (len(pics), "".join(
                '<figure><img src="%sassets/link/%s/%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (up, lang, f, e(c), e(c)) for f, c in pics)))
        out.append('<p class="back"><a href="#list">%s</a></p></section>' % e(k["top"]))
    out.append("</div></main>")
    out.append(foot(t, lang, depth, "multiplayer.html"))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


from crew_guide import CREW_T


def crew_page(lang):
    """星靈打工: the gathering crew, step by step with the game's own screens (same layout as the link guide)."""
    t, k = T[lang], CREW_T[lang]
    depth = depth_of(lang)
    up = "../" * depth
    title = ("%s | %s" if west(lang) else "%s｜%s") % (k["title"], t["home"])
    out = [head(t, lang, title, k["desc"], depth, "crew.html"), '<body class="page guide">', bar(t, lang, depth, "crew.html"),
           '<main><div class="wrap"><h1 id="list">%s</h1><p class="lede">%s</p>' % (e(k["title"]), e(k["lede"]))]
    out.append('<nav class="toc" aria-label="%s"><ul>%s</ul></nav>' % (e(k["title"]), "".join('<li><a href="#%s">%s</a></li>' % (sid, e(h)) for sid, h, *_ in k["sections"])))
    out.append('<section class="ways"><h2>%s</h2><div class="way-list">%s</div></section>' % (e(k["ways_h"]), "".join(
        '<div class="way"><h3>%s</h3><p class="for">%s</p><p>%s</p></div>' % (e(n), e(f), e(d)) for n, f, d in k["ways"])))
    for sid, h, intro, steps, pics in k["sections"]:
        out.append('<section class="step-sec" id="%s"><h2>%s</h2>' % (sid, e(h)))
        if intro:
            out.append('<p class="lede2">%s</p>' % e(intro))
        out.append('<ol class="steps">%s</ol>' % "".join("<li>%s</li>" % e(x) for x in steps))
        if pics:
            out.append('<div class="shots n%d">%s</div>' % (len(pics), "".join(
                '<figure><img src="%sassets/crew/%s/%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (up, lang, f, e(c), e(c)) for f, c in pics)))
        out.append('<p class="back"><a href="#list">%s</a></p></section>' % e(k["top"]))
    out.append("</div></main>")
    out.append(foot(t, lang, depth, "crew.html"))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


# ---------------------------------------------------------------- guide pages (December 2026: guides.py)

from guides import DEX_T, WORLD_T, RAISE_T, LIFE_T, FAQ_MORE, NAV_MORE

ISLE_IDS = ["central", "spring", "summer", "autumn", "winter", "lost", "sun", "moon"]
EL_IDS = ["fire", "water", "wood", "earth", "metal", "light", "dark"]


def _title(t, k, lang):
    return ("%s | %s" if west(lang) else "%s｜%s") % (k["title"], t["home"])


def spirits_page(lang):
    t, k = T[lang], DEX_T[lang]
    li = LI[lang]
    depth = depth_of(lang)
    up = "../" * depth
    with open(os.path.join(ROOT, "spirits_data.json"), encoding="utf-8") as f:
        d = load_data(f)
    with open(os.path.join(ROOT, "world_data.json"), encoding="utf-8") as f:
        w = load_data(f)
    isle_name = {i["id"]: i["name"][li] for i in w["isles"]}
    c = d["counts"]
    out = [head(t, lang, _title(t, k, lang), k["desc"], depth, "spirits.html"), '<body class="page classes dex">', bar(t, lang, depth, "spirits.html"),
           '<main><div class="wrap"><h1 id="list">%s</h1><p class="lede">%s</p>' % (e(k["title"]), e(k["lede"] % (c["guide"], c["rare"], c["hidden"])))]
    el_name = {}
    for sp in d["spirits"]:
        el_name[sp["el"]] = sp["element"][li]
    btn = lambda f, label, on="": '<button type="button" data-f="%s"%s>%s</button>' % (f, ' aria-pressed="true"' if on else ' aria-pressed="false"', e(label))
    out.append('<div class="filters" role="group"><div><b>%s</b>%s%s</div><div><b>%s</b>%s%s</div><p class="count" aria-live="polite" data-tpl="%s"></p></div>' % (
        e(k["isle"]), btn("all", k["all"], 1), "".join(btn("isle:" + i, isle_name[i]) for i in ISLE_IDS),
        e(k["element"]), btn("el:all", k["all"], 1) + btn("el:rare", k["rare"]) + btn("el:ride", k["ride"]), "".join(btn("el:" + x, el_name.get(x, x)) for x in EL_IDS), e(k["count"])))
    cards = []
    sep = " · " if west(lang) else "・"

    def skill_box(sp):
        """The moves: names on the closed line, what each does (the game's own words) when opened."""
        ln = {"zh": "zh_TW", "zh-cn": "zh_TW"}.get(lang, lang)
        say = lambda s: CN(s["line"][ln]) if lang == "zh-cn" else s["line"][ln]
        rows = "".join("<li><b>%s</b> <i>MP %d</i><br>%s</li>" % (e(s["name"][li]), s["mp"], e(say(s))) for s in sp["skills"])
        return '<details class="sk"><summary>%s</summary><ul>%s</ul></details>' % (
            e((k["skills"] + (": " if west(lang) else "：")) + (", " if west(lang) else "、").join(s["name"][li] for s in sp["skills"])), rows)

    def evo_line(v):
        extra = [k["bond"] % v["bond"]] if v["bond"] else []
        if v["item"]:
            extra.append(k["item"] % v["item"][li])
        return k["evo"].format(lv=v["lv"], to=v["to"][li]) + (("（%s）" if not west(lang) else " (%s)") % ("、".join(extra) if not west(lang) else ", ".join(extra)) if extra else "")

    def plain_card(sp, line):
        tags = ['<span class="el %s">%s</span>' % (sp["el"], e(sp["element"][li])), '<span>%s</span>' % e(k["roles"][sp["role"]])]
        if sp.get("ride"):
            tags.append('<span class="ride">%s</span>' % e(k["ride"]))
        pic = '<img src="%sassets/spirits/%s.webp" alt="" width="96" height="96" loading="lazy">' % (up, sp["id"]) if sp["pic"] else ""
        return '<article class="sp" id="%s">%s<div><h3>%s</h3><p class="tags">%s</p>%s%s</div></article>' % (
            sp["id"], pic, e(sp["name"][li]), "".join(tags), '<p class="evo">%s</p>' % e(line) if line else "", skill_box(sp))

    for sp in d["spirits"]:
        isles = list(sp["isles"]) + [a[1] for a in sp["ambush"]]
        tags = ['<span class="el %s">%s</span>' % (sp["el"], e(sp["element"][li])), '<span>%s</span>' % e(k["roles"][sp["role"]])]
        if sp["rare"]:
            tags.append('<span class="rare">%s</span>' % e(k["rare"]))
        if sp["ride"]:
            tags.append('<span class="ride">%s</span>' % e(k["ride"]))
        lines = []
        for pl in sp["places"]:
            lines.append("<li>%s%s%s　%s</li>" % (e(pl["isle"][li]), sep, e(pl["map"][li]), e(k["wild"] % pl["lv"])))
        for kind, _rg, nm in sp["ambush"]:
            lines.append("<li>%s</li>" % e(k[kind] % nm[li]))
        if sp["starter"]:
            lines.append("<li>%s</li>" % e(k["starter"]))
        if sp.get("fresh"):
            lines.append("<li>%s</li>" % e(k["fresh"] % sp["fresh"][li]))
        if not lines:
            lines.append("<li>%s</li>" % e(k["from"] % sp["from"][li] if sp["from"] else k["evolve_only"]))
        elif sp["from"]:
            lines.append("<li>%s</li>" % e(k["from"] % sp["from"][li]))
        evo = ""
        if sp["evo"]:
            evo = evo_line(sp["evo"])
        elif sp["prime"]:
            evo = k["prime"].format(lv=sp["prime"]["lv"], to=sp["prime"]["name"][li])
        pic = '<img src="%sassets/spirits/%s.webp" alt="" width="96" height="96" loading="lazy">' % (up, sp["id"]) if sp["pic"] else ""
        cards.append('<article class="sp" id="%s" data-isle="%s" data-el="%s%s">%s<div><p class="no">No.%03d</p><h3>%s</h3><p class="tags">%s</p><ul class="where">%s</ul>%s%s</div></article>' % (
            sp["id"], " ".join(sorted(set(isles))), sp["el"], (" rare" if sp["rare"] else "") + (" ride" if sp["ride"] else ""), pic, sp["no"], e(sp["name"][li]), "".join(tags), "".join(lines),
            '<p class="evo">%s</p>' % e(evo) if evo else "", skill_box(sp)))
    out.append('<div class="sp-grid">%s</div>' % "".join(cards))
    out.append('<section class="cls" id="hidden"><h2>%s</h2><p>%s</p><div class="sp-grid small">%s</div></section>' % (
        e(k["hidden_h"]), e(k["hidden_p"] % c["hidden"]), "".join('<article class="sp q"><span>？</span><div><h3>？？？</h3></div></article>' for _ in range(c["hidden"]))))
    out.append('<section class="cls" id="pages"><h2>%s</h2><p>%s</p><div class="sp-grid">%s</div></section>' % (
        e(k["pages_h"]), e(k["pages_p"]), "".join(plain_card(h, k["pages_at"] % h["isle"][li]) for h in d["pages"])))
    out.append('<section class="cls" id="house"><h2>%s</h2><p>%s</p><div class="sp-grid">%s</div></section>' % (
        e(k["house_h"]), e(k["house_p"] % c["house"]), "".join(plain_card(h, evo_line(h["evo"]) if h["evo"] else "") for h in d["house"])))
    out.append("""<script>
(function(){var g=document.querySelector('.sp-grid'),cards=[].slice.call(g.querySelectorAll('.sp')),c=document.querySelector('.filters .count'),isle='all',el='all';
function show(){var n=0;cards.forEach(function(a){var ok=(isle==='all'||(' '+a.dataset.isle+' ').indexOf(' '+isle+' ')>=0)&&(el==='all'||(' '+a.dataset.el+' ').indexOf(' '+el+' ')>=0);a.hidden=!ok;if(ok)n++;});c.textContent=c.dataset.tpl.replace('%s',n);}
[].forEach.call(document.querySelectorAll('.filters button'),function(b){b.addEventListener('click',function(){var f=b.dataset.f,grp=b.parentNode;
if(f.indexOf('el:')===0){el=f.slice(3);}else{isle=f==='all'?'all':f.slice(5);}
[].forEach.call(grp.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});show();});});show();})();
</script>""")
    out.append("</div></main>")
    out.append(foot(t, lang, depth, "spirits.html"))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


def world_page(lang):
    t, k = T[lang], WORLD_T[lang]
    li = LI[lang]
    depth = depth_of(lang)
    up = "../" * depth
    with open(os.path.join(ROOT, "world_data.json"), encoding="utf-8") as f:
        d = load_data(f)
    out = [head(t, lang, _title(t, k, lang), k["desc"], depth, "world.html"), '<body class="page classes world">', bar(t, lang, depth, "world.html"),
           '<main><div class="wrap"><h1 id="list">%s</h1><p class="lede">%s</p>' % (e(k["title"]), e(k["lede"]))]
    pic = "%sassets/world/world_%s.webp" % (up, lang)
    out.append('<figure class="chart"><a href="%s"><img src="%s" alt="%s" width="1600" height="900"></a><figcaption><a href="%s">%s</a></figcaption></figure>' % (
        pic, pic, e(k["title"]), pic, e(k["big"])))
    out.append('<nav class="toc" aria-label="%s"><ul>%s</ul></nav>' % (e(k["title"]), "".join('<li><a href="#%s">%s</a></li>' % (i["id"], e(i["name"][li])) for i in d["isles"])))
    for isle in d["isles"]:
        rows = []
        for pl in isle["places"]:
            boss = k["boss"] % (pl["boss"][li], pl["boss_lv"]) if pl["boss"] else ""
            rooms = ('<small>%s</small>' % e(k["rooms"] % ("、" if not west(lang) else ", ").join(r[li] for r in pl["rooms"]))) if pl["rooms"] else ""
            rows.append('<tr><th scope="row">%s%s</th><td>%s</td><td>%s</td><td>%s</td></tr>' % (
                e(pl["name"][li]), rooms, e(k["kinds"][pl["kind"]]), e(("Lv." + pl["lv"]) if pl["lv"] else "—"), e(boss or "—")))
        later = '<p class="note">%s</p>' % e(k["later"]) if isle["id"] in ("sun", "moon") else ""
        out.append('<section class="cls" id="%s"><h2>%s</h2>%s<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div><p class="back"><a href="#list">%s</a></p></section>' % (
            isle["id"], e(isle["name"][li]), later, "".join("<th>%s</th>" % e(x) for x in k["cols"]), "".join(rows), e(k["top"])))
    out.append("</div></main>")
    out.append(foot(t, lang, depth, "world.html"))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


def text_page(lang, page, k):
    """A guide written as sections of paragraphs (raising spirits, life and crafting)."""
    t = T[lang]
    depth = depth_of(lang)
    out = [head(t, lang, _title(t, k, lang), k["desc"], depth, page), '<body class="page classes guide-text">', bar(t, lang, depth, page),
           '<main><div class="wrap"><h1 id="list">%s</h1><p class="lede">%s</p>' % (e(k["title"]), e(k["lede"]))]
    out.append('<nav class="toc" aria-label="%s"><ul>%s</ul></nav>' % (e(k["title"]), "".join('<li><a href="#%s">%s</a></li>' % (sid, e(h)) for sid, h, _ in k["sections"])))
    for sid, h, paras in k["sections"]:
        out.append('<section class="cls" id="%s"><h2>%s</h2>%s<p class="back"><a href="#list">%s</a></p></section>' % (
            sid, e(h), "".join("<p>%s</p>" % e(x) for x in paras), e(k["top"])))
    out.append("</div></main>")
    out.append(foot(t, lang, depth, page))
    out.append("</body>\n</html>\n")
    return "\n".join(out)


def news_items(lang, up, level):
    """Every entry; the ones whose day has not come are hidden (news.SCRIPT shows them in time)."""
    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)).date().isoformat()
    where = {"fb": FB_URL, "store": STORE_URL, "play": PLAY_URL}
    out = []
    for n in NEWS:
        h, paras = n[lang]
        link = ""
        if n.get("link"):
            to, word = n["link"]
            link = '<p class="go"><a href="%s">%s</a></p>' % (where.get(to, to), e(word[lang]))
        ans = '<details><summary>%s</summary><p>%s</p></details>' % (e(NEWS_W[lang]["answer"]), e(n["answer"][lang])) if n.get("answer") else ""
        out.append('<article class="news" id="%s" data-from="%s"%s><img src="%sassets/%s" alt="" width="800" height="%d" loading="lazy"><div><time datetime="%s">%s</time><h%d>%s</h%d>%s%s%s</div></article>' % (
            n["id"], n["from"], " hidden" if n["from"] > today else "", up, n["pic"], 800 if n["pic"].startswith("news/") else 450,
            n["from"], n["from"].replace("-", "/"), level, e(h), level, "".join("<p>%s</p>" % e(x) for x in paras), ans, link))
    return "".join(out)


def news_page(lang):
    t, k, depth = T[lang], NEWS_W[lang], depth_of(lang)
    return "\n".join([head(t, lang, _title(t, k, lang), k["desc"], depth, "news.html"), '<body class="page news-page">', bar(t, lang, depth, "news.html"),
                      '<main><div class="wrap"><h1>%s</h1><p class="lede">%s</p>%s</div></main>' % (e(k["title"]), e(k["lede"]), news_items(lang, "../" * depth, 2)),
                      foot(t, lang, depth, "news.html"), NEWS_SCRIPT % 999, "</body>\n</html>\n"])


# ---------------------------------------------------------------- the other languages

CN = Table("zh-cn")
_SITE = {"ja": Site("ja"), "ko": Site("ko")}
_DATA = {}


def _conv(o):
    if isinstance(o, str):
        return CN(o)
    if isinstance(o, tuple):
        return tuple(_conv(x) for x in o)
    if isinstance(o, list):
        return [_conv(x) for x in o]
    if isinstance(o, dict):
        return {k: _conv(v) for k, v in o.items()}
    return o


def load_data(f):
    """The class or item data with every [zh, en] pair made [zh, en, ja, ko, zh-cn]."""
    name = f.name
    if name not in _DATA:
        _DATA[name] = walk(json.load(f), [_SITE["ja"], _SITE["ko"], lambda zh, en: CN(zh)])
    return _DATA[name]


T["zh"]["site"], T["zh"]["footer"] = "網站", "頁尾"
T["en"]["site"], T["en"]["footer"] = "Site", "Footer"
for _l in ("zh", "en"):
    FAQ[_l][1].extend(FAQ_MORE[_l])
for _d in (T, SUPPORT, FAQ, PRIVACY, CLS_T, STORY_T, ITM_T, QST_T, LINK_T, CREW_T, DEX_T, WORLD_T, RAISE_T, LIFE_T, NAV_MORE):
    _d["zh-cn"] = _conv(_d["zh"])
T["zh-cn"]["lang"] = "zh-Hans"
T["zh-cn"]["logo"] = "../assets/logo_zh.png"
STORY_T["zh-cn"]["file"] = "story_zh.md"
UPDATED["zh-cn"] = UPDATED["zh"]
for _src, _dst in ((JK.T, T), (JK.SUPPORT, SUPPORT), (JK.FAQ, FAQ), (JK.PRIVACY, PRIVACY), (JK.CLS_T, CLS_T), (JK.STORY_T, STORY_T), (JK.ITM_T, ITM_T), (JK.UPDATED, UPDATED)):
    _dst.update(_src)
for _l in ("ja", "ko"):
    FAQ[_l] = (FAQ[_l][0], list(FAQ[_l][1]) + FAQ_MORE[_l])
for _l in LANGS:                                   # the guide pages go into the menu: world, spirits, raising after the story; life after items
    _nav = T[_l]["nav"]
    _m = dict(NAV_MORE[_l])
    _at = [h for h, _ in _nav].index("story.html") + 1
    _nav[_at:_at] = [(h, _m[h]) for h in ("world.html", "spirits.html", "raising.html")]
    _at = [h for h, _ in _nav].index("items.html") + 1
    _nav[_at:_at] = [("life.html", _m["life.html"])]
GLOSS_L = {"zh": [(g[0], g[1]) for g in GLOSS], "en": [(g[2], g[3]) for g in GLOSS], "ja": JK.GLOSS["ja"], "ko": JK.GLOSS["ko"]}
GLOSS_L["zh-cn"] = _conv(GLOSS_L["zh"])


NEWS_W["zh-cn"] = _conv(NEWS_W["zh"])
for _n in NEWS:
    _n["zh-cn"] = _conv(_n["zh"])
    if _n.get("link"):
        _n["link"][1]["zh-cn"] = _conv(_n["link"][1]["zh"])
    if _n.get("answer"):
        _n["answer"]["zh-cn"] = _conv(_n["answer"]["zh"])
for _l in LANGS:
    T[_l]["nav"].insert(0, ("news.html", NEWS_W[_l]["title"]))
FILM_FILE = {"zh": "intro_zh-Hant", "zh-cn": "intro_zh-Hans", "en": "intro_en", "ja": "intro_ja", "ko": "intro_ko"}
FILM_T = {
    "zh": ("一分鐘看遊戲", "騎著星靈走過四季、回合制戰鬥、家寵和稀有的蓬蓬雲，都是遊戲裡實際錄下來的畫面。"),
    "en": ("The game in a minute", "Riding through the seasons, turn-based battles, house pets and the rare Puffcloud, all recorded from real play."),
    "ja": ("1分でわかる星芽の物語", "星霊に乗って四季をめぐる旅、ターン制バトル、家ペット、レア星霊モコモコグモ。すべて実際のプレイ画面です。"),
    "ko": ("1분 만에 보는 별싹 이야기", "성령을 타고 사계를 여행하고, 턴제 전투, 반려동물, 희귀 성령 몽실구름까지. 모두 실제 플레이 화면입니다."),
}
FILM_T["zh-cn"] = _conv(FILM_T["zh"])
for _l, _w in (("zh", "影片"), ("zh-cn", "视频"), ("en", "Video"), ("ja", "動画"), ("ko", "영상")):
    if os.path.exists(os.path.join(ROOT, "assets", "video", FILM_FILE[_l] + ".mp4")):
        T[_l]["nav"].insert(3, ("#film", _w))


def main():
    for lang in LANGS:
        base = os.path.join(ROOT, LANG_DIR[lang])
        os.makedirs(base, exist_ok=True)
        pages = {
            "index.html": index(lang),
            "classes.html": classes_page(lang),
            "items.html": items_page(lang),
            "quests.html": quests_page(lang),
            "multiplayer.html": link_page(lang),
            "crew.html": crew_page(lang),
            "spirits.html": spirits_page(lang),
            "world.html": world_page(lang),
            "raising.html": text_page(lang, "raising.html", RAISE_T[lang]),
            "life.html": text_page(lang, "life.html", LIFE_T[lang]),
            "story.html": story_page(lang),
            "support.html": plain(lang, "support.html", SUPPORT[lang][0], "", SUPPORT[lang][1], True),
            "faq.html": plain(lang, "faq.html", FAQ[lang][0], "", FAQ[lang][1], True),
            "privacy.html": plain(lang, "privacy.html", PRIVACY[lang][0], PRIVACY[lang][1], PRIVACY[lang][2], False),
            "search.html": search_page(lang),
            "news.html": news_page(lang),
        }
        for name, text in pages.items():
            with open(os.path.join(base, name), "w", encoding="utf-8") as f:
                f.write(stamp(text))
    import site_search
    site_search.build(ROOT, {l: LANG_DIR[l] for l in LANGS})   # ids on rows and headings, then <lang>/search.json
    print("site written")


if __name__ == "__main__":
    main()
