---
name: curve-promo
description: Plan, render, retime or critique music-driven promos with a continuous foreground curve, locked-camera motion and graphic match cuts. Use for Taiwan G, 臺灣的弧度 or new destinations and products.
---

# Curve Promo

Keep one physical edge in the same place as the world around it changes. Give the ending a reason to return to the first image.

## Start with the request

Use the tools available in the current environment. The creative directions below also work as a standalone brief. Resolve bundled paths relative to the directory containing this file. Work in the user's project and give new versions distinct filenames.

- **Plan first** — Give the opening action, closing invitation, timed sections and a shot map. Include a physical edge, fixed landmark, action, caption and musical cue for each shot. Stop at the plan when asked.
- **Make a film** — Use the supplied material and requested medium. Produce a shot list, create or gather the media, assemble the timeline and check the exported file. If generation is unavailable, supply ordered prompts with filenames and reference dependencies. If execution is unavailable, provide an editable timeline and precise assembly instructions.
- **Review or retime** — Inspect the actual file when possible. Cite timestamps and distinguish observed details from inferences based on notes. For a beat fix, measure the selected musical attacks before moving the corresponding cuts. For an image comparison, hold timing, type and music constant.

## Build the sequence

1. **Study the reference.** Record frame rate, start offsets, cut frames, caption centers and silhouette samples. Compare first, middle and last frames and successive changes. Label each exposure as a hold, local movement, type change or camera transition. Check audio offsets even when two edits use the same song.
2. **Compose the curve.** A physical foreground fills the lower half and runs off both sides. At 1920 × 1080 aim for a shallow ∩ peaking near (960, 535), with shoulders around y=750–790. Keep a quiet band near y=334 for short labels. Align the visible crest and both shoulders with fixed crops. Preserve straight architecture and rails.
3. **Choose shots in pairs.** Carry color, scale or texture across each cut. Match the camera and background for close pairs. Compare named landmarks against photographs from a similar angle. Test the opening, hardest landmark and one matched pair before scaling up. Keep text out of generated images and typeset it during editing.
4. **Make motion local.** Specify what moves and what stays registered. Mix genuine stills with flow, breakup, merging, travel and changing reflections. Hold the lens and background steady. For the Taiwan opening, keep action continuous through the first 3.4 seconds. Use approved footage, image-to-video or masked compositing according to the brief.
5. **Time by ear and frame.** Listen for phrase changes, repeated notes and intentional rests. Round each selected attack in seconds × output fps to a frame. Check the first quick cuts after a long hold. Three frames at 30 fps give a flash of color. Allow more time for any text the audience must read.
6. **Verify.** Play at speed with the intended track. Step through adjacent cuts, inspect fixed details for drift and check lettering on a small display. Confirm duration, shot order, audio alignment and the final invitation. State which checks ran and any unresolved issues.

## Worked example

Taiwan G runs 600 frames at 30 fps. Bubble tea swirls into a waterfall and surf at frames 0, 39 and 71. Landscapes and crafts give way to a brick arch, tunnel, train and wafer. Taipei 101 lands at 321, baseball at 342 and drums at 356. Match the chicken mound at 406 to shaved ice at 423. The teapot at 480 leads into the cup at 512 with 「臺灣的弧度」 and 「來，呷茶。」.

For another place, borrow the visual relationship. A Kyoto film might follow a lacquer bowl into a temple roof, a potter's wheel and a tea garden before returning to the bowl in a host's hands.

## Bundled resources

- [Production notes and image prompts](references/direction.md) cover art direction, motion and local accuracy.
- [Early 25 fps study](references/reference-25fps.csv) records the original reference. [Taiwan G at 30 fps](assets/edit.csv) has its own 44-shot timing, captions, briefs and actions.
- [Offline viewer](Study.html) plays the silent example. Toggle the curve guide, open clean shots or download the ordered image prompts.
- [Build instructions](references/build.md) cover dependencies, media replacement, custom lettering and audio. The [renderer](scripts/render.py) builds a 20-second MP4. The [accent tool](scripts/accents.py) finds candidate cues in a local score.

Run these examples from the skill directory, replacing the paths with actual project files. Omit --audio for a silent export. Supply --edit with the project's CSV and --font with a suitable local font when changing lettering.

```sh
python3 scripts/accents.py /path/to/score.m4a --edit assets/edit.csv
python3 scripts/render.py /path/to/review.mp4 --audio /path/to/score.m4a
```
