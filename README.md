# 星芽の物語 官網 / Starbud Chronicles website

靜態網站，放在 GitHub Pages。繁體中文在根目錄，英文在 `en/`。

- 改文字：改 `build.py`（指南頁在 `guides.py`）裡的字，然後 `STARBUD_GAME=/path/to/starbud python3 build.py`（遊戲資料夾，翻譯表從那裡讀）。
- 星靈圖鑑、世界地圖的資料和圖：`python3 tools_spirits.py /path/to/starbud`、`python3 tools_world.py /path/to/starbud`，再 build。
- 粉絲頁網址：`build.py` 的 `FB_URL`；App Store 網址：`STORE_URL`。空著的時候網站會寫「準備中／即將推出」。
- 標題用的字型是 jf open 粉圓（SIL OFL，授權見 `assets/LICENSE-jf-openhuninn.txt`），只留網站用到的字：
  `python3 tools_subset.py <jf-openhuninn-2.1.ttf>`（改過文字後要重跑）。
