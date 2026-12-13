繁體中文 · [简体中文](README.zh-CN.md)

<img src="docs/img/hero.jpg" alt="臺灣的弧度片尾：一杯熱茶的瓷杯緣，上方寫著「臺灣的弧度」和「來，呷茶。」" width="100%">

# 一條弧線，剪出一支城市短片

把這句話貼給你的 AI 助理，把【地點】換成你想拍的城市或國家：

```
請安裝並使用這個 skill：https://github.com/davidxai/curve-promo ，幫我做一支 20 秒的【地點】旅遊短片。先研究範例、規劃分鏡，再生圖。
```

這是影片「臺灣的弧度」背後的 skill。畫面下半部永遠有一條同樣位置的弧線：杯緣、岩石、浪頭、紙傘、車頭、山丘。弧線不動，弧線上的世界每一拍換一次，最後回到第一個畫面。你只要貼一句話給 AI 助理，它會一步一步帶你做：研究範例、選鏡頭、寫提示詞、生圖、對拍剪接、輸出 MP4。

> **給 AI 助理：** 先 clone 這個 repo（資料夾見下面的「自己手動安裝」），再讀 `SKILL.md`，從「Start with the request」那一段開始照做。使用者說「先規劃」時，停在分鏡表。

**步驟：** [01 你會得到什麼](#01-你會得到什麼) · [02 先準備這些](#02-先準備這些) · [03 貼一句話](#03-貼一句話給你的助理) · [04 範例](#04-先看臺灣範例) · [05 弧線](#05-把弧線擺對) · [06 選鏡頭](#06-一段一段選鏡頭) · [07 生圖和剪接](#07-生圖對拍輸出) · [08 出問題時](#08-出問題時)

## 01 你會得到什麼

一支 20 秒、1920×1080、30 fps 的 MP4。每個鏡頭的弧線都在同一個位置，切換點對準音樂的重拍，最後一格回到第一格的那杯茶。

<table>
<tr>
<td align="center"><img src="docs/img/s-tea.jpg" alt="珍珠奶茶" width="120"><br>珍珠奶茶</td>
<td align="center"><img src="docs/img/s-wave.jpg" alt="太平洋" width="120"><br>太平洋</td>
<td align="center"><img src="docs/img/s-parasol.jpg" alt="美濃紙傘" width="120"><br>美濃紙傘</td>
<td align="center"><img src="docs/img/s-hsr.jpg" alt="台灣高鐵" width="120"><br>台灣高鐵</td>
<td align="center"><img src="docs/img/s-101.jpg" alt="臺北101" width="120"><br>臺北101</td>
<td align="center"><img src="docs/img/s-ice.jpg" alt="紅豆剉冰" width="120"><br>紅豆剉冰</td>
</tr>
</table>

除了成片，你還會拿到做出它的每一樣東西：分鏡表（CSV）、每個鏡頭的提示詞、不含字幕的乾淨畫面。之後要換鏡頭、換字、換音樂，改表格重新輸出就好。

<img src="docs/img/bookend.jpg" alt="左：第一格，珍珠奶茶的杯緣；右：最後一格，奉茶的瓷杯，寫著臺灣的弧度、來，呷茶。" width="100%">

左邊是第一格，右邊是最後一格。開頭是街上買的珍奶，結尾是主人倒給你的一杯茶，配上「來，呷茶。」。同樣是茶，意思變了，結尾才有理由回到開頭。

## 02 先準備這些

| | 需要什麼 | 說明 |
|---|---|---|
| AI 助理 | Claude Code、Codex 或其他助理 | 能在你的電腦上執行指令就行 |
| Python | 3.9 以上 | 還要 Pillow 和 NumPy，助理會幫你裝 |
| FFmpeg | 含 libx264 和 ffprobe | 用來輸出和檢查 MP4 |
| 生圖工具 | 任何一個都可以 | 臺灣範例的圖是用 ChatGPT 生的。Gemini、Codex 也行 |
| 字型 | 涵蓋你字幕的字型 | 臺灣範例用宋體（Songti TC Bold） |
| 音樂（可不用） | 一首你有權使用的配樂，至少 20 秒 | 沒有也能輸出無聲版。repo 裡不附音樂 |

Windows、macOS、Linux 都能用。缺了哪個，助理會告訴你怎麼裝。

規劃大約 **10 到 20 分鐘**。生圖的時間看你做幾個鏡頭：臺灣範例有 44 個，第一次可以先做 10 個試試。

## 03 貼一句話給你的助理

打開任何 AI 助理，貼上這一句：

```
請安裝並使用這個 skill：https://github.com/davidxai/curve-promo ，幫我做一支 20 秒的【地點】旅遊短片。先研究範例、規劃分鏡，再生圖。
```

助理會自己把 skill 抓下來，照這個順序做：

1. **研究範例**：臺灣版 44 個鏡頭各自從第幾格開始、字幕在哪、弧線在哪、哪些鏡頭會動。
2. **想故事**：找一樣東西當開頭和結尾，結尾要給它一個新的意思。
3. **排分鏡**：每個鏡頭寫出弧線是什麼東西、地標、動作、字幕和音樂點。
4. **先試三種鏡頭**：開頭、最難的地標、一組成對鏡頭。看過沒問題再做全部。
5. **生圖、剪接、檢查**：輸出 MP4，逐格看每一刀。

只想先看分鏡，就說「先規劃，不要生圖」。

## 04 先看臺灣範例

<img src="docs/img/study.jpg" alt="Study.html：左邊播放臺灣的弧度，右邊是鏡頭說明，下方是 44 個鏡頭的縮圖" width="100%">

用瀏覽器打開 repo 裡的 `Study.html`，不用網路、不用安裝：

1. 按 **Play** 播放無聲版，或點下面的縮圖跳到任何一個鏡頭。
2. 打開 **Curve guide** 看弧線輔助線，每個鏡頭的邊緣都貼著它。
3. **Open clean shot** 看不含字幕的原圖，**Image prompts** 下載依順序排好的提示詞。

想自己輸出一次（要 Python 和 FFmpeg）：

```bash
python3 scripts/render.py Taiwan-review.mp4
```

輸出的是 600 格、30 fps 的無聲版。會跑代表安裝成功。

## 05 把弧線擺對

<img src="docs/img/curve.jpg" alt="珍珠奶茶的杯緣貼著藍色輔助弧線，粉紅虛線是字幕的位置" width="100%">

以 1920×1080 來說：

- **最高點**在畫面正中間，大約 (960, 535)。
- **兩邊肩膀**在 y=750 到 790，弧線從左右兩邊跑出畫面。
- **字幕**在 y=334 附近（粉紅虛線），那一塊要留安靜。

弧線一定要是**真的東西**：杯緣、石頭、浪、傘面、車頭、樹梢，不是畫上去的線。浪花、手指、蒸氣可以越過弧線。直的建築和鐵軌要保持直的。

<table>
<tr>
<td align="center" width="40%"><img src="docs/img/good.jpg" alt="好的鏡頭：杯緣貼著弧線，字幕在安靜的暗處" width="220"><br><b>好的鏡頭</b></td>
<td>

- 弧線從左右兩邊跑出畫面
- 最高點在正中間
- 字幕那一塊是安靜的
- 不含任何文字或浮水印

</td>
</tr>
</table>

<table>
<tr>
<td align="center"><img src="docs/img/bad-low.jpg" alt="不行：弧線太低" width="150"><br>✕ 弧線太低</td>
<td align="center"><img src="docs/img/bad-busy.jpg" alt="不行：地標壓在字幕上，又沒有弧線" width="150"><br>✕ 沒有弧線、字被擋住</td>
<td align="center"><img src="docs/img/bad-tilt.jpg" alt="不行：弧線歪一邊、大樓歪了" width="150"><br>✕ 弧線歪一邊</td>
</tr>
</table>

三張 ✕ 是把臺灣範例的鏡頭故意移動做成的示意圖。

## 06 一段一段選鏡頭

skill 不會幫你決定拍什麼，它給的是規則。臺灣版分成七段，每一段有自己的任務。換一個地方，就找當地能做同一件事的東西。

| 時間 | 這一段的任務 | 臺灣版 |
|---|---|---|
| 0–3.4 秒 | 第一格就在動，一路接下去 | 珍奶的奶油捲進十分瀑布，再碎成太平洋的浪 |
| 3.4–6.7 秒 | 換尺度：從一顆石頭到整片山 | 日月潭、太魯閣、阿里山、池上稻浪 |
| 6.7–8.7 秒 | 圓形的手工藝，看得到手 | 米粉、藍染、客家花布、紙傘、拉坯、木雕 |
| 8.7–11.4 秒 | 拱門、隧道、車頭、科技、天際線 | 府城磚拱、高鐵、晶圓（停 27 格）、臺北101 |
| 11.4–13.5 秒 | 換材質帶著眼睛走 | 棒球縫線、鼓、媽祖遶境、布袋戲、天燈 |
| 13.5–16 秒 | 一熱一冷，後面越切越快 | 鹽酥雞 → 剉冰，再閃過水果、飯、茶 |
| 16–20 秒 | 靜下來，回到開頭 | 茶壺 → 茶杯、臺灣的弧度、來，呷茶。 |

每個候選鏡頭要過四關：

1. **它本身就是弧形嗎？** 圓頂、杯緣、浪頭、山丘可以。整顆圓形浮在畫面中間通常不行。
2. **跟前一個鏡頭接得上嗎？** 顏色、尺度或質感要帶過去：奶油 → 白色瀑布 → 浪花；磚拱 → 隧道 → 車頭。
3. **當地人一看就認得嗎？** 而且要分散在風景、工作、歷史、科技、聚會、食物。
4. **能拿真的照片對照嗎？** 地標的比例、車型、季節都要對，拿相近角度的照片比。

<img src="docs/img/pair.jpg" alt="左：鹽酥雞；右：紅豆剉冰。兩張的鏡頭、攤位燈泡和弧線位置完全一樣" width="100%">

**成對鏡頭**：先生剉冰，再拿剉冰當參考圖生鹽酥雞，叫它「只換食物，鏡頭、燈泡、裁切都不准動」。切過去的瞬間，背景沒動，只有熱的變成冰的。

## 07 生圖、對拍、輸出

**生圖**：每個提示詞都用同一段開頭，規定弧線的位置、字幕那一塊留空、不准有文字和浮水印，後面再接這個鏡頭的描述。完整的開頭和範例在 [`references/direction.md`](references/direction.md) 的「One batch for a manual image session」。

<img src="docs/img/type.jpg" alt="左：不含字幕的原圖；右：剪接時排上「臺灣棒球」" width="100%">

字幕**不要**畫在圖上。左邊是生出來的原圖，右邊是剪接時才排上去的字。

**對拍**：用你自己的音樂找重拍：

```bash
python3 scripts/accents.py my-music.m4a --edit assets/edit.csv
```

拍子在 t 秒，剪接點就放在 `round(30 × t)` 格。正數代表畫面比拍子晚。每一段要分開聽、分開對，不要整支一起平移。

**輸出**：複製 `assets/edit.csv` 改成你自己的鏡頭和字，再輸出：

```bash
python3 scripts/render.py my-film.mp4 --edit my-cut.csv --font /path/to/font.ttc --audio my-music.m4a
```

| 欄位 | 意思 |
|---|---|
| frame | 這個鏡頭從第幾格開始（0 到 599） |
| file | 圖片或影片的路徑 |
| caption | 字幕。最後一列是大標題 |
| subline | 最後一列下面那一行小字 |
| ink | 字的顏色：K 黑字、W 白字、WS 白字加陰影 |
| brief、action | 給你和助理看的畫面描述與動作 |

## 08 出問題時

- **切換時弧線上下跳：** 這張要往上或往下重新裁切。只有兩邊在跳的話，換遠一點或近一點的鏡頭。
- **字看不清楚：** 把 ink 換成 `K`、`W` 或 `WS`。字底下太花，就換一張字幕那一塊比較安靜的圖。
- **字缺字或變成方塊：** `--font` 換成涵蓋那些字的字型。`.ttc` 要用 `--font-index` 選對字重。
- **畫面跟拍子對不上：** 用 `accents.py` 一段一段對，不要整支一起移。
- **出現「No module named PIL」：** 先 `python3 -m pip install "Pillow>=9.1" "numpy>=1.20"`。
- **動態鏡頭長度不夠：** `render.py` 會告訴你缺幾格。換更長的影片，或把下一刀往前移。
- **地標看起來不太對：** 拿相近角度的真實照片比，重生或換一個比較廣的字幕。

---

## 補充說明

### 會動的鏡頭

臺灣範例有 12 個會動的鏡頭（奶茶、瀑布、浪、日月潭、晶圓、奉茶……），其他是靜止的。動作只動一小塊：奶油在流、水在落、反光在掃過，杯緣和背景完全不動。做法有三種：用你自己拍的影片、用圖生影片工具、或用遮罩只合成會動的那一塊。詳見 [`references/direction.md`](references/direction.md) 的「Movement tests」。

### 換成你的城市

保留臺灣版的 600 格和剪接點，就能直接沿用它的節奏；換音樂的話，用 `accents.py` 重新找重拍。開頭和結尾最好是同一樣東西，在結尾換一個意思，例如從街上買的一杯，變成主人倒給你的一杯。

### 音樂

repo 不附音樂。原片的配樂屬於原權利人，發布時請用你有權使用的音樂。`render.py` 會從第 0 秒開始用你給的音軌，至少要 20 秒。

### 自己手動安裝

把 repo clone 到你的助理讀取 skills 的資料夾：

```bash
git clone https://github.com/davidxai/curve-promo "$HOME/.claude/skills/curve-promo"
```

- `~/.claude/skills/curve-promo`：Claude Code，用 `/curve-promo` 呼叫。
- `~/.agents/skills/curve-promo`：Codex 和很多助理共用的資料夾，Codex 用 `$curve-promo` 呼叫。
- 不會讀 skills 資料夾的助理：clone 到任何位置，跟它說「讀 curve-promo/SKILL.md 並照著做」。

各作業系統要裝的東西：

| | macOS | Linux | Windows |
|---|---|---|---|
| Python 3.9+ | python.org 或 `brew install python` | 發行版套件 | python.org 或 `winget install Python.Python.3.12` |
| FFmpeg | `brew install ffmpeg` | 發行版套件 | `winget install Gyan.FFmpeg` |
| Pillow、NumPy | `python3 -m pip install "Pillow>=9.1" "numpy>=1.20"` | 同左 | 同左（用 `py` 代替 `python3`） |

### PDF 版

想離線看：[下載 PDF 版教學](docs/guide.pdf)。

### 致謝與授權

- 節奏與構圖參考自原始影片（[YouTube](https://www.youtube.com/watch?v=1f13Bl1sYkw)）。原片和配樂屬於原權利人，本 repo 不包含。
- 臺灣範例的畫面是用 ChatGPT 生成的詮釋，不是紀實照片，動作是逐鏡頭寫程式做的。已知的不準確處寫在 `references/direction.md` 的「Local credibility」。
- Skill、腳本與教學：David（@davidx.ai），MIT 授權，見 [LICENSE](LICENSE)。其他說明見 [NOTICE.md](NOTICE.md)。
- 本專案與任何觀光機關、交通公司或 AI 公司無關。

做出你自己城市的弧度，記得標記我 @davidx.ai。卡在哪一步，也可以開 issue 告訴我。
