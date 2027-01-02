# Jellyfish Animation

Jellyfish drifting across the display, pulsing as they swim.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/jellyfish.gif" width="330" alt="Jellyfish swimming upright, drifting sideways"><br><code>jellyfish</code><br>Jellyfish swimming upright, drifting sideways</td>
<td width="50%" align="center"><img src="../../previews/jellyfish-vertical.gif" width="330" alt="The same, for a badge worn rotated by 90 degrees"><br><code>jellyfish-vertical</code><br>The same, for a badge worn rotated by 90 degrees</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/jellyfish-drifting.gif" width="330" alt="One jellyfish on a current, wrapping both panel edges"><br><code>jellyfish-drifting</code><br>One jellyfish on a current, wrapping both panel edges</td>
<td width="50%"></td>
</tr>
</table>

## Files

Each animation comes as a source GIF (44×11 pixels) and as a badge-ready PNG
with all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `jellyfish.gif` | `jellyfish.png` (3872×11) | 88 | Jellyfish swimming upright, drifting sideways |
| `jellyfish-vertical.gif` | `jellyfish-vertical.png` (3872×11) | 88 | Jellyfish lying on their side, for a badge worn rotated by 90 degrees |
| `jellyfish-vertical-6.gif` | `jellyfish-vertical-6.png` (264×11) | 6 | Short loop of the rotated jellyfish |
| `jellyfish-drifting.gif` | `jellyfish-drifting.png` (5280×11) | 120 | One jellyfish on a current, wrapping both panel edges |

## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 3 -w 48 :designs/jellyfish/jellyfish-vertical-6.gif:
```

**Parameters:**
- `-m 5` - Mode 5 (animation, shows one frame after the other)
- `-s 3` - Speed 3 (1 is slowest, 8 is fastest)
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

Drawn as 44×11 pixel frames, white on black, and saved as GIF. The `-vertical`
versions are drawn sideways, so the jellyfish swim upwards when the badge hangs
rotated by 90 degrees.

The PNG files were made from the GIFs by placing the frames next to each other.

## Author

Created by [@marcoag](https://github.com/marcoag)

`jellyfish-drifting` was created by [@Lartsch](https://github.com/Lartsch) with the effect
engine in [badgemagic-animations](https://github.com/Lartsch/badgemagic-animations),
and is used here under the MIT licence — the text is in
[`../LICENSE-lartsch.txt`](../LICENSE-lartsch.txt).
