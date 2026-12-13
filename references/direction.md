# Designing a curve that survives a cut

## Read the two references separately

The [original film](https://www.youtube.com/watch?v=1f13Bl1sYkw) supplied the music, the arc and the contrast between still exposures and moving subjects. The [early analysis](reference-25fps.csv) records 25 fps events including an action accent at 8.12 s, phrase changes starting at 8.72 s and the vertical return at 18.24 s. The last column describes ideas from the early adaptation. The Henan study suggested using a different local subject at each cut, giving the foreground a recognizable material and naming it in a short caption above the arc.

Taiwan G keeps the cup fixed through the last card. Its payoff is 「臺灣的弧度」 and 「來，呷茶。」, an invitation to tea. The same drink changes its social meaning from a bustling street purchase to a cup offered by a host. Find that relationship in the new subject before writing a slogan.

| Taiwan G | Frames at 30 fps | Connection to borrow |
|---|---|---|
| 0–3.40 s | 0–101 | Milk folds into the white waterfall, which breaks into surf. Movement is underway on frame zero. |
| 3.40–6.67 s | 102–199 | Change scale from a wet rock to an entire hillside. Trade cold stone for mist, cloth and rice. |
| 6.67–8.73 s | 200–261 | The circle of a drying screen becomes a bin, rolled fabric, parasol and pot. Show the hands behind the craft. |
| 8.73–11.40 s | 262–341 | Brick arch, tunnel, train nose, silicon, skyline. The wafer gets 27 frames so its die pattern can register as a city seen from above. |
| 11.40–13.53 s | 342–405 | Red stitches become drum tacks, embroidery, a fan and glowing paper. The change of material carries the eye. |
| 13.53–16.00 s | 406–479 | Hot chicken gives way to cold ice at 14.10 s. Keep the same stall lights and mound size. Shorten the later cuts into flashes of fruit, rice and tea. |
| 16.00–20.00 s | 480–599 | The teapot stills the rush. The title lands with the cup at frame 512, leaving 88 frames to read the invitation. |

For a place film, collect candidates across landscapes, ordinary work, history, technology, gathering places and food. Name the object that makes the curve in every row. If a subject is already covered, an additional request for it may just be a request to keep it.

## Compose the negative space

At 1920 × 1080, aim for a high point around (960,535) and shoulders near y=750–790 at both sides. A useful guide in pixels is y = 535 + 242 × ((x − 960) / 960)². Measure the **visible edge** at the center and near both sides. The guide is a starting point. Hold the crest more tightly than the shoulders. Wave spray, fingers and small steam trails can cross the line.

Lock a crop for each shot. Alternate two frames at the cut, first at thumbnail size, then at full resolution. A bouncing crest generally needs a vertical crop adjustment. If only the ends jump, change the distance or focal length. If that would bend straight rails, cut the tower or expose a second rim, replace the shot. A complete circular object floating above the lower edge seldom works.

Use the negative space around x=960, y=334 (31% down) for short labels. Taiwan G uses Songti TC Bold, about 56 px with 9 px tracking, glyph bounds optically centered. Switch between warm white and near-black against the actual scene. Use a tight shadow over a busy highlight. The last title is centered at y=262 with a 95 px face and the invitation at y=371 with a 35 px face. Three or four frames are enough for a flash of color. If every name must be read, reduce the number of shots, lengthen them or supply a companion index.

## One batch for a manual image session

Copy the block below and append the numbered briefs. For the Taiwan example, use the brief column of [edit.csv](../assets/edit.csv) as the content list. Keep action instructions for the motion pass. In a new city, rewrite the briefs and attach verified references for the named places. The examples below show how to order dependencies.

> Use the requested image generator to create one high-resolution 16:9 landscape photograph per entry. Save each completed original as its named PNG in a new plates folder. Skip finished files after checking they open. Report the last completed file and any blocked entries if interrupted. Keep the lettering for the edit.
>
> The foreground fills the lower half and runs off the left, bottom and right edges. Its physical top edge forms one shallow ∩, highest at the middle of the picture, descending to roughly 72% down both sides. Keep the middle of the upper third quiet for lettering. Use directional light, saturated local color, visible material detail, believable skin and a specific sense of place. Preserve straight architecture. Omit text, watermarks, graphic arcs, frames and collages.
>
> 01-hero.png — Look slightly down into a glass of black milk tea. A thin far rim spans the frame. Six distinct half-submerged black pearls catch long white highlights in copper tea as fresh cream curls into an S. Dark espresso air above. Crop away the front rim.
>
> 01-clean.png — Use 01-hero.png as the composition reference. Remove only the pearls, reconstructing cream and tea beneath each. Keep the exact rim, background and lighting. This is a second layer for the same shot.
>
> 23-wafer.png — Almost perpendicular extreme macro of the top edge of a silicon wafer. Straight die lanes and crisp etched detail in spectral cyan, gold and magenta. Single thin upper edge against midnight indigo. Crop out the underside, equipment, hands and logos.
>
> 24-skyline.png — Use the supplied location views to preserve the skyline order. Blue hour from Elephant Mountain. Let near treetops make the curve. Keep one upright Taipei 101 in the left third, with all its modules and clear sky above the spire.
>
> 33-ice.png — A huge rounded mound of translucent shaved ice and glossy red beans. Deep blue dusk, a few warm stall bulbs and a soft red light behind. Food extends off the bottom and both sides.
>
> 32-chicken.png — Use 33-ice.png as the precise framing reference. Replace only the mound with irregular craggy Taiwanese popcorn chicken, fried basil and white pepper. Preserve the scale, crest, shoulders, focus, position of the bulbs and crop. Keep the container below the frame.

For stills, finish with the single approved exposure. For moving shots, keep original layers and use the approved first frame as the composition target. The supplied moving plates already contain their motion. A new still needs its own motion pass.

## Movement tests

| Action | Moving detail | Protected area and failure to look for |
|---|---|---|
| Flow and reform | Cream follows a circulating current. Pearls bob at different depths. Bubbles gather, touch and merge. | Pin the glass edge. Check for doubled pearls, exposed holes and rigidly spinning texture. |
| Fall and break | Water accelerates down, disperses at the pool and sends spray back up. | Fix the rock and treeline. Avoid cycling the whole curtain at one speed. |
| Cross a frame | A train follows the track. Use a clean background behind it and a foreground occlusion layer. | Inspect the old cab position, rails, bridge and trees for ghosts and sliding. |
| Light and vapor | A reflection travels across a flat wafer. Steam thins as it rises from food. | Grid intersections, crisp batter and stall lights stay put. |
| Hold | Let the next cut supply the activity. | Compare first and last frames for accidental animation or zoom. |

A practical test is to blink the first and last frames over each other with lettering hidden. Also inspect the middle to catch a loop that returns to the starting pose. For a numerical check, use phase correlation on a textured patch outside the effect and compare successive luma changes inside it. Low texture makes the shift estimate unreliable.

## Local credibility

Compare the **final crop** with real photographs from a similar angle. Check transit models and markings, rail alignment, tower proportions, landmark order, written language and the season of natural features. Use local operators and official tourism pages to identify what needs checking. For Taiwan, the [Tourism Administration collection](https://www.taiwan.net.tw/m1.aspx?sNo=0001170) is a starting point.

Record what a local viewer would question and resolve it by reframing, retaking or using a broader caption. The Taiwan assets are generated interpretations. In shot 7 the yellow foreground differs from the gray boulders in the Beitou photos consulted during production. Recheck or replace it for documentary accuracy. A wheel with uncertain gondola geometry was left out. The wafer depicts a process, and its die pattern is illustrative.
