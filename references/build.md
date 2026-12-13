# Rebuild and adapt the film

## Start with a working render

Both ZIPs contain one folder named curve-promo. Choose one edition and keep the folder intact. The compact edition has 640 × 360 study media. The full edition has 1920 × 1080 source media. Both render at 1080p, so use full-resolution originals for delivery.

| Environment | How to use the folder |
|---|---|
| Claude Code | Place it in `~/.claude/skills/` or the project's `.claude/skills/`. Invoke `/curve-promo`. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Claude web | Upload the compact ZIP using the custom skill upload option in Plugins or Customize. [Claude upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Codex | Place it in `~/.agents/skills/` or the project's `.agents/skills/`. Invoke `$curve-promo`. [Codex skills](https://developers.openai.com/codex/skills/) |
| Other Agent Skills hosts | Put the folder in the host's skills directory. [Agent Skills format](https://agentskills.io/specification) |
| Plain Markdown agent | Attach SKILL.md or point the agent to the unpacked file. Give it access to the folder for scripts, examples and media. |

Try “Use Curve Promo to plan a 20-second film about Kyoto. Follow a lacquer bowl into rooftops, crafts and food, then return to the bowl. Give me the shot map and one batch of image prompts first.”

Open [Study.html](../Study.html) for a silent browser preview. You can also import the numbered [clean shots](../assets/plates/) into a video editor. The 31 stills and 13 silent motion clips come from the Taiwan project. The motion is baked into the clips. Original artwork was generated in ChatGPT and motion was programmed for the individual shots.

For the command line, use Python 3.9 or newer, FFmpeg with libx264, and ffprobe. Install Pillow for rendering and NumPy for the accent tool. Run from the directory containing SKILL.md. On Windows use your Python launcher in place of python3.

```sh
python3 -m pip install "Pillow>=9.1" "numpy>=1.20"
python3 scripts/render.py Taiwan-review.mp4
python3 scripts/render.py Taiwan-music.mp4 --audio score.m4a
```

Choose a fresh filename for each run. Both outputs have 600 video frames at 30 fps. The first is silent. To reproduce the music timing, supply the local 20-second score from the [reference](https://www.youtube.com/watch?v=1f13Bl1sYkw), or a Taiwan G MP4 as the audio source. The package excludes the recording. The original production did not establish promotional music rights. Supply a track cleared for the intended release.

The renderer uses the first audio stream from time zero. A 19.99–20.10 s AAC stream is copied and checked by packet hash and timestamps. The Taiwan source is 864 packets and runs 20.062 s. A matching hash confirms the recorded audio content. Other tracks are encoded to AAC using the first 20 seconds. For a later cue, prepare an excerpt with the desired start first. Supply at least 20 seconds.

## Change one shot

Copy [edit.csv](../assets/edit.csv) to assets/my-cut.csv. Keep edit.csv as the example. As a first experiment, put your own photograph in assets/plates/new.jpg and change the file at frame 342 to plates/new.jpg. Edit that row's caption or remove it. Render from your copy.

```sh
python3 scripts/render.py custom.mp4 --edit assets/my-cut.csv --font /path/to/font.ttf
```

For a new destination, copy edit.csv into its own project folder with a plates directory. Update each file relative to that CSV. Keep the frame column to reuse G timing, or change the starts for another soundtrack. The renderer always builds a 20-second, 30 fps timeline. The separate 25 fps study is a reference for editing in another timeline.

| Column | Meaning |
|---|---|
| frame | First included frame, starting at 0. Strictly increasing integers through 599. Each shot ends just before the next start. The final row ends at 600. |
| file | Path relative to the CSV. Use 16:9 JPG, PNG or WebP stills, or local video. The renderer fills the frame with a centered crop. Prepare off-center crops beforehand. |
| caption | UTF-8 text. Leave empty to remove the label. The last row uses the larger title style. |
| subline | Optional invitation on the last row. Leave empty on ordinary shots. |
| ink | K for near-black, W for warm white, WS for warm white with a tighter shadow. |
| brief, action | Creative instructions used for planning. The media file supplies the pixels and movement. |

Video starts at its first frame and is sampled at 30 fps. Extra frames are trimmed. To lengthen a motion shot, provide a longer clip. The renderer reports any shortage. Stills can hold for any duration. Recheck the moving shot before a shifted cut.

Without --font the renderer uses the supplied transparent Taiwan lettering for matching text and ink. For new text, pass a local font covering all characters. The font option redraws the full set with Pillow. For a font collection use --font-index. On the Mac used for this study the Songti TC Bold face was index 2 in /System/Library/Fonts/Supplemental/Songti.ttc. Verify the face on your system. Inspect a test render for missing glyphs, clipping, contrast and overlaps.

## Find the cuts in the music

```sh
python3 scripts/accents.py score.m4a
python3 scripts/accents.py score.m4a --edit assets/edit.csv
python3 scripts/accents.py score.m4a --band high --edit assets/edit.csv
```

The tool prints CSV to the terminal. It measures increases in spectral energy over 8 ms with a 2 ms sampling step in the first 20 seconds. The default band emphasizes pitches from 300 to 2250 Hz. Use high for sharper percussion and wide for a broader picture. Peaks at least 90 ms apart are candidates. Listen for phrasing, repeated motifs and rests. A longer hero shot may deliberately span several peaks.

In comparison mode a positive offset means the picture arrived late. A blank means the selected band found no nearby peak within 160 ms. Nearby cuts can share a candidate. Listen before moving either. For an intended accent at time t, start with round(30 × t). At 30 fps, one frame is 33.3 ms. Use the audio in the actual master, since encoder padding differs across sources.

| Subject | Earlier frame F | G | Selected attack in this score |
|---|---:|---:|---:|
| 臺灣棒球 | 342 | 342 | 11.396 s |
| 廟會鼓陣 | 359 | 356 | 11.884 s |
| 媽祖遶境 | 370 | 367 | 12.232 s |
| 布袋戲 | 382 | 378 | 12.612 s |
| 鹽酥雞 | 410 | 406 | 13.542 s |
| 紅豆剉冰 | 426 | 423 | 14.104 s |
| 奉茶 | 481 | 480 | 16.014 s, high band |

A single global offset would have moved baseball off its cue. Check each phrase independently. G keeps the 27-frame wafer and uses several short accents during the food montage.

## Review the export

The script decodes the result, checks video timing, verifies copied audio when present, and reports unusually small changes at cuts or large changes within shots. Those thresholds are review prompts. They cannot tell whether a cut feels right.

Play from at least one shot before the changed section, then compare the two frames at each suspect cut. Watch the hook at normal speed, confirm continuous subject movement through the third shot, check the food pair with the guide and read the final invitation on a phone. For comparisons, synchronize versions on the same audio and play only one copy of the music.
