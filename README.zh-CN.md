[繁體中文](README.md) · 简体中文

<img src="docs/img/hero.jpg" alt="台湾的弧度片尾：一杯热茶的瓷杯缘，上方写着「台湾的弧度」和「来，呷茶。」" width="100%">

# 一条弧线，剪出一支城市短片

把这句话贴给你的 AI 助手，把【地点】换成你想拍的城市或国家：

```
请安装并使用这个 skill：https://github.com/davidxai/curve-promo ，帮我做一支 20 秒的【地点】旅游短片。先研究示例、规划分镜，再生图。
```

这是视频「台湾的弧度」背后的 skill。画面下半部永远有一条同样位置的弧线：杯缘、岩石、浪头、纸伞、车头、山丘。弧线不动，弧线上的世界每一拍换一次，最后回到第一个画面。你只要贴一句话给 AI 助手，它会一步一步带你做：研究范例、选镜头、写提示词、生图、对拍剪接、输出 MP4。

> **给 AI 助手：** 先 clone 这个 repo（文件夹见下面的「自己手动安装」），再读 `SKILL.md`，从「Start with the request」那一段开始照做。用户说「先规划」时，停在分镜表。

**步骤：** [01 你会得到什么](#01-你会得到什么) · [02 先准备这些](#02-先准备这些) · [03 贴一句话](#03-贴一句话给你的助手) · [04 范例](#04-先看台湾范例) · [05 弧线](#05-把弧线摆对) · [06 选镜头](#06-一段一段选镜头) · [07 生图和剪接](#07-生图对拍输出) · [08 出问题时](#08-出问题时)

## 01 你会得到什么

一支 20 秒、1920×1080、30 fps 的 MP4。每个镜头的弧线都在同一个位置，切换点对准音乐的重拍，最后一格回到第一格的那杯茶。

<table>
<tr>
<td align="center"><img src="docs/img/s-tea.jpg" alt="珍珠奶茶" width="120"><br>珍珠奶茶</td>
<td align="center"><img src="docs/img/s-wave.jpg" alt="太平洋" width="120"><br>太平洋</td>
<td align="center"><img src="docs/img/s-parasol.jpg" alt="美浓纸伞" width="120"><br>美浓纸伞</td>
<td align="center"><img src="docs/img/s-hsr.jpg" alt="台湾高铁" width="120"><br>台湾高铁</td>
<td align="center"><img src="docs/img/s-101.jpg" alt="台北101" width="120"><br>台北101</td>
<td align="center"><img src="docs/img/s-ice.jpg" alt="红豆剉冰" width="120"><br>红豆剉冰</td>
</tr>
</table>

除了成片，你还会拿到做出它的每一样东西：分镜表（CSV）、每个镜头的提示词、不含字幕的干净画面。之后要换镜头、换字、换音乐，改表格重新输出就好。

<img src="docs/img/bookend.jpg" alt="左：第一格，珍珠奶茶的杯缘；右：最后一格，奉茶的瓷杯，写着台湾的弧度、来，呷茶。" width="100%">

左边是第一格，右边是最后一格。开头是街上买的珍奶，结尾是主人倒给你的一杯茶，配上「来，呷茶。」。同样是茶，意思变了，结尾才有理由回到开头。

## 02 先准备这些

| | 需要什么 | 说明 |
|---|---|---|
| AI 助手 | Claude Code、Codex 或其他助手 | 能在你的电脑上运行指令就行 |
| Python | 3.9 以上 | 还要 Pillow 和 NumPy，助手会帮你装 |
| FFmpeg | 含 libx264 和 ffprobe | 用来输出和检查 MP4 |
| 生图工具 | 任何一个都可以 | 台湾范例的图是用 ChatGPT 生的。Gemini、Codex 也行 |
| 字体 | 涵盖你字幕的字体 | 台湾范例用宋体（Songti TC Bold） |
| 音乐（可不用） | 一首你有权使用的配乐，至少 20 秒 | 没有也能输出无声版。repo 里不附音乐 |

Windows、macOS、Linux 都能用。缺了哪个，助手会告诉你怎么装。

规划大约 **10 到 20 分钟**。生图的时间看你做几个镜头：台湾范例有 44 个，第一次可以先做 10 个试试。

## 03 贴一句话给你的助手

打开任何 AI 助手，粘贴这一句：

```
请安装并使用这个 skill：https://github.com/davidxai/curve-promo ，帮我做一支 20 秒的【地点】旅游短片。先研究示例、规划分镜，再生图。
```

助手会自己把 skill 抓下来，照这个顺序做：

1. **研究范例**：台湾版 44 个镜头各自从第几格开始、字幕在哪、弧线在哪、哪些镜头会动。
2. **想故事**：找一样东西当开头和结尾，结尾要给它一个新的意思。
3. **排分镜**：每个镜头写出弧线是什么东西、地标、动作、字幕和音乐点。
4. **先试三种镜头**：开头、最难的地标、一组成对镜头。看过没问题再做全部。
5. **生图、剪接、检查**：输出 MP4，逐格看每一刀。

只想先看分镜，就说「先规划，不要生图」。

## 04 先看台湾范例

<img src="docs/img/study.jpg" alt="Study.html：左边播放台湾的弧度，右边是镜头说明，下方是 44 个镜头的缩略图" width="100%">

用浏览器打开 repo 里的 `Study.html`，不用网络、不用安装：

1. 按 **Play** 播放无声版，或点下面的缩略图跳到任何一个镜头。
2. 打开 **Curve guide** 看弧线辅助线，每个镜头的边缘都贴着它。
3. **Open clean shot** 看不含字幕的原图，**Image prompts** 下载依顺序排好的提示词。

想自己输出一次（要 Python 和 FFmpeg）：

```bash
python3 scripts/render.py Taiwan-review.mp4
```

输出的是 600 格、30 fps 的无声版。会跑代表安装成功。

## 05 把弧线摆对

<img src="docs/img/curve.jpg" alt="珍珠奶茶的杯缘贴着蓝色辅助弧线，粉红虚线是字幕的位置" width="100%">

以 1920×1080 来说：

- **最高点**在画面正中间，大约 (960, 535)。
- **两边肩膀**在 y=750 到 790，弧线从左右两边跑出画面。
- **字幕**在 y=334 附近（粉红虚线），那一块要留安静。

弧线一定要是**真的东西**：杯缘、石头、浪、伞面、车头、树梢，不是画上去的线。浪花、手指、蒸气可以越过弧线。直的建筑和铁轨要保持直的。

<table>
<tr>
<td align="center" width="40%"><img src="docs/img/good.jpg" alt="好的镜头：杯缘贴着弧线，字幕在安静的暗处" width="220"><br><b>好的镜头</b></td>
<td>

- 弧线从左右两边跑出画面
- 最高点在正中间
- 字幕那一块是安静的
- 不含任何文字或水印

</td>
</tr>
</table>

<table>
<tr>
<td align="center"><img src="docs/img/bad-low.jpg" alt="不行：弧线太低" width="150"><br>✕ 弧线太低</td>
<td align="center"><img src="docs/img/bad-busy.jpg" alt="不行：地标压在字幕上，又没有弧线" width="150"><br>✕ 没有弧线、字被挡住</td>
<td align="center"><img src="docs/img/bad-tilt.jpg" alt="不行：弧线歪一边、大楼歪了" width="150"><br>✕ 弧线歪一边</td>
</tr>
</table>

三张 ✕ 是把台湾范例的镜头故意移动做成的示意图。

## 06 一段一段选镜头

skill 不会帮你决定拍什么，它给的是规则。台湾版分成七段，每一段有自己的任务。换一个地方，就找当地能做同一件事的东西。

| 时间 | 这一段的任务 | 台湾版 |
|---|---|---|
| 0–3.4 秒 | 第一格就在动，一路接下去 | 珍奶的奶油卷进十分瀑布，再碎成太平洋的浪 |
| 3.4–6.7 秒 | 换尺度：从一颗石头到整片山 | 日月潭、太鲁阁、阿里山、池上稻浪 |
| 6.7–8.7 秒 | 圆形的手工艺，看得到手 | 米粉、蓝染、客家花布、纸伞、拉坯、木雕 |
| 8.7–11.4 秒 | 拱门、隧道、车头、科技、天际线 | 府城砖拱、高铁、晶圆（停 27 格）、台北101 |
| 11.4–13.5 秒 | 换材质带着眼睛走 | 棒球缝线、鼓、妈祖遶境、布袋戏、天灯 |
| 13.5–16 秒 | 一热一冷，后面越切越快 | 盐酥鸡 → 剉冰，再闪过水果、饭、茶 |
| 16–20 秒 | 静下来，回到开头 | 茶壶 → 茶杯、台湾的弧度、来，呷茶。 |

每个候选镜头要过四关：

1. **它本身就是弧形吗？** 圆顶、杯缘、浪头、山丘可以。整颗圆形浮在画面中间通常不行。
2. **跟前一个镜头接得上吗？** 颜色、尺度或质感要带过去：奶油 → 白色瀑布 → 浪花；砖拱 → 隧道 → 车头。
3. **当地人一看就认得吗？** 而且要分散在风景、工作、历史、科技、聚会、食物。
4. **能拿真的照片对照吗？** 地标的比例、车型、季节都要对，拿相近角度的照片比。

<img src="docs/img/pair.jpg" alt="左：盐酥鸡；右：红豆剉冰。两张的镜头、摊位灯泡和弧线位置完全一样" width="100%">

**成对镜头**：先生剉冰，再拿剉冰当参考图生盐酥鸡，叫它「只换食物，镜头、灯泡、裁切都不准动」。切过去的瞬间，背景没动，只有热的变成冰的。

## 07 生图、对拍、输出

**生图**：每个提示词都用同一段开头，规定弧线的位置、字幕那一块留空、不准有文字和水印，后面再接这个镜头的描述。完整的开头和范例在 [`references/direction.md`](references/direction.md) 的「One batch for a manual image session」。

<img src="docs/img/type.jpg" alt="左：不含字幕的原图；右：剪接时排上「台湾棒球」" width="100%">

字幕**不要**画在图上。左边是生出来的原图，右边是剪接时才排上去的字。

**对拍**：用你自己的音乐找重拍：

```bash
python3 scripts/accents.py my-music.m4a --edit assets/edit.csv
```

拍子在 t 秒，剪接点就放在 `round(30 × t)` 格。正数代表画面比拍子晚。每一段要分开听、分开对，不要整支一起平移。

**输出**：拷贝 `assets/edit.csv` 改成你自己的镜头和字，再输出：

```bash
python3 scripts/render.py my-film.mp4 --edit my-cut.csv --font /path/to/font.ttc --audio my-music.m4a
```

| 字段 | 意思 |
|---|---|
| frame | 这个镜头从第几格开始（0 到 599） |
| file | 图片或视频的路径 |
| caption | 字幕。最后一列是大标题 |
| subline | 最后一列下面那一行小字 |
| ink | 字的颜色：K 黑字、W 白字、WS 白字加阴影 |
| brief、action | 给你和助手看的画面描述与动作 |

## 08 出问题时

- **切换时弧线上下跳：** 这张要往上或往下重新裁切。只有两边在跳的话，换远一点或近一点的镜头。
- **字看不清楚：** 把 ink 换成 `K`、`W` 或 `WS`。字底下太花，就换一张字幕那一块比较安静的图。
- **字缺字或变成方块：** `--font` 换成涵盖那些字的字体。`.ttc` 要用 `--font-index` 选对字重。
- **画面跟拍子对不上：** 用 `accents.py` 一段一段对，不要整支一起移。
- **出现「No module named PIL」：** 先 `python3 -m pip install "Pillow>=9.1" "numpy>=1.20"`。
- **动态镜头长度不够：** `render.py` 会告诉你缺几格。换更长的视频，或把下一刀往前移。
- **地标看起来不太对：** 拿相近角度的真实照片比，重生或换一个比较广的字幕。

---

## 补充说明

### 会动的镜头

台湾范例有 12 个会动的镜头（奶茶、瀑布、浪、日月潭、晶圆、奉茶……），其他是静止的。动作只动一小块：奶油在流、水在落、反光在扫过，杯缘和背景完全不动。做法有三种：用你自己拍的视频、用图生视频工具、或用遮罩只合成会动的那一块。详见 [`references/direction.md`](references/direction.md) 的「Movement tests」。

### 换成你的城市

保留台湾版的 600 格和剪接点，就能直接沿用它的节奏；换音乐的话，用 `accents.py` 重新找重拍。开头和结尾最好是同一样东西，在结尾换一个意思，例如从街上买的一杯，变成主人倒给你的一杯。

### 音乐

repo 不附音乐。原片的配乐属于原权利人，发布时请用你有权使用的音乐。`render.py` 会从第 0 秒开始用你给的音轨，至少要 20 秒。

### 自己手动安装

把 repo clone 到你的助手读取 skills 的文件夹：

```bash
git clone https://github.com/davidxai/curve-promo "$HOME/.claude/skills/curve-promo"
```

- `~/.claude/skills/curve-promo`：Claude Code，用 `/curve-promo` 调用。
- `~/.agents/skills/curve-promo`：Codex 和很多助手共用的文件夹，Codex 用 `$curve-promo` 调用。
- 不会读 skills 文件夹的助手：clone 到任何位置，跟它说「读 curve-promo/SKILL.md 并照着做」。

各操作系统要装的东西：

| | macOS | Linux | Windows |
|---|---|---|---|
| Python 3.9+ | python.org 或 `brew install python` | 发行版套件 | python.org 或 `winget install Python.Python.3.12` |
| FFmpeg | `brew install ffmpeg` | 发行版套件 | `winget install Gyan.FFmpeg` |
| Pillow、NumPy | `python3 -m pip install "Pillow>=9.1" "numpy>=1.20"` | 同左 | 同左（用 `py` 代替 `python3`） |

### PDF 版

想脱机看：[下载 PDF 版教程](docs/guide.pdf)。

### 致谢与授权

- 节奏与构图参考自原始视频（[YouTube](https://www.youtube.com/watch?v=1f13Bl1sYkw)）。原片和配乐属于原权利人，本 repo 不包含。
- 台湾范例的画面是用 ChatGPT 生成的诠释，不是纪实照片，动作是逐镜头写程序做的。已知的不准确处写在 `references/direction.md` 的「Local credibility」。
- Skill、脚本与教学：David（@davidx.ai），MIT 授权，见 [LICENSE](LICENSE)。其他说明见 [NOTICE.md](NOTICE.md)。
- 本项目与任何观光机关、交通公司或 AI 公司无关。

做出你自己城市的弧度，记得标记我 @davidx.ai。卡在哪一步，也可以开 issue 告诉我。
