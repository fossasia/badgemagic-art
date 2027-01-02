# Nyan Cat Animation

An animated cat pixel art for LED badges.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/nyan-cat.gif" width="330" alt="The cat, bobbing"><br><code>nyan-cat</code><br>The cat, bobbing</td>
<td width="50%" align="center"><img src="../../previews/nyan-cat-rainbow.gif" width="330" alt="Flying with a rainbow trail and passing stars"><br><code>nyan-cat-rainbow</code><br>Flying with a rainbow trail and passing stars</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/nyan-cat-bobbing.gif" width="330" alt="A second take: the cat on a wiggling trail"><br><code>nyan-cat-bobbing</code><br>A second take: the cat on a wiggling trail</td>
<td width="50%"></td>
</tr>
</table>

## Files

- `nyan-cat.gif` - Source animation (44×11 pixels, 13 frames)
- `nyan-cat.png` - Badge-ready format (572×11 pixels)
- `nyan-cat-rainbow.gif` - Cat flying with a rainbow trail and passing stars (44×11 pixels, 66 frames)
- `nyan-cat-rainbow.png` - Badge-ready format (2904×11 pixels)
- `nyan-cat-bobbing.gif` - A second take: the cat bobbing on a wiggling trail (44×11 pixels, 120 frames)
- `nyan-cat-bobbing.png` - Badge-ready format (5280×11 pixels)

## Upload to Badge

```bash
./led-badge-11x44.py -m 4 -s 8 :designs/nyan-cat/nyan-cat.png:
```

**Parameters:**
- `-m 4` - Mode 4 (still-centered, cycles through frames in place)
- `-s 8` - Speed 8 (fastest animation speed)

The rainbow version:

```bash
./led-badge-11x44.py -m 5 -s 3 -w 48 :designs/nyan-cat/nyan-cat-rainbow.gif:
```

- `-m 5` - Mode 5 (animation, shows one frame after the other)
- `-w 48` - Frame spacing for the original firmware. Leave it out for the
  open-source [badgemagic-firmware](https://github.com/fossasia/badgemagic-firmware),
  which uses 44

With 66 frames it is longer than the 42 frames the newer original firmware
plays completely; during our testing that build restarted long animations
early. The older build and the open-source firmware play longer ones.

## How It Was Created

1. Started with a cat GIF
2. Cropped to remove excess white space (kept middle 30% of height)
3. Resized to exactly 44×11 pixels to match badge dimensions
4. Edited in Piskel to refine the animation
5. Converted with ffmpeg:
   ```bash
   ffmpeg -i nyan-cat.gif -filter:v "negate,tile=13x1" -frames:v 1 -y nyan-cat.png
   ```

The `negate` filter inverts colors so the cat appears bright on the dark LED background.

## Author

Created by [@marcoag](https://github.com/marcoag)

`nyan-cat-bobbing` was created by [@Lartsch](https://github.com/Lartsch) with the effect
engine in [badgemagic-animations](https://github.com/Lartsch/badgemagic-animations),
and is used here under the MIT licence — the text is in
[`../LICENSE-lartsch.txt`](../LICENSE-lartsch.txt).
