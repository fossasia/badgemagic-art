# Rain Animation

Falling rain in the style of a "digital rain" screen: 22 columns of drops running down the display, looping without a visible jump.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/digital-rain.gif" width="330" alt="Two speeds of falling columns"><br><code>digital-rain</code><br>Two speeds of falling columns</td>
<td width="50%" align="center"><img src="../../previews/digital-rain-shimmer.gif" width="330" alt="A second take: drops with shimmering trails"><br><code>digital-rain-shimmer</code><br>A second take: drops with shimmering trails</td>
</tr>
</table>

## Files

Each animation comes as a source GIF (44×11 pixels) and as a badge-ready PNG
with all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `digital-rain.gif` | `digital-rain.png` (1936×11) | 44 | Two speeds of columns |
| `digital-rain-long.gif` | `digital-rain-long.png` (3872×11) | 88 | Longer loop, all columns at the same speed |
| `digital-rain-42.gif` | `digital-rain-42.png` (1848×11) | 42 | Three speeds of columns, sized for the newer original firmware |
| `digital-rain-6.gif` | `digital-rain-6.png` (264×11) | 6 | Shortest loop, columns at one, two or three pixels per frame |
| `digital-rain-shimmer.gif` | `digital-rain-shimmer.png` (5280×11) | 120 | A second take: drops with shimmering trails |

## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 5 -w 48 :designs/rain/digital-rain-42.gif:
```

**Parameters:**
- `-m 5` - Mode 5 (animation, shows one frame after the other)
- `-s 5` - Speed 5 (1 is slowest, 8 is fastest)
- `-w 48` - Frame spacing for the original firmware. Leave it out for the
  open-source [badgemagic-firmware](https://github.com/fossasia/badgemagic-firmware),
  which uses 44

Uploading a GIF directly needs a recent
[led-name-badge-ls32](https://github.com/fossasia/led-name-badge-ls32). The PNG
files have their frames 44 pixels apart.

## Which file for which badge

The original firmware on some badges only plays the first part of a long
animation. During our testing:

| Firmware on the badge | Longest animation it played completely |
|---|---|
| Original firmware, older build | 88 frames |
| Original firmware, newer build | 42 frames |

On the newer build a longer animation restarts early, so the loop jumps. Use a
file with 42 frames or fewer there.

## How It Was Created

Generated with a script. Every second pixel column gets its own strip of drops
and gaps. The strip is exactly as long as the distance that column falls during
one loop, so when the animation restarts every drop is back where it began and
the last frame flows into the first.

The PNG files were made from the GIFs by placing the frames next to each other.

## Author

Created by [@marcoag](https://github.com/marcoag)

`digital-rain-shimmer` was created by [@Lartsch](https://github.com/Lartsch) with the effect
engine in [badgemagic-animations](https://github.com/Lartsch/badgemagic-animations),
and is used here under the MIT licence — the text is in
[`../LICENSE-lartsch.txt`](../LICENSE-lartsch.txt).
