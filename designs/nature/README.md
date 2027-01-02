# Outdoors

A palm in the sun, a moonrise with a wolf under it, and a flock that never
quite settles.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/boids.gif" width="330" alt="A flock that never quite settles, each bird trailing"><br><code>boids</code><br>A flock that never quite settles, each bird trailing</td>
<td width="50%" align="center"><img src="../../previews/moon.gif" width="330" alt="A moonrise over the floor, a wolf howling while it is high"><br><code>moon</code><br>A moonrise over the floor, a wolf howling while it is high</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/palm.gif" width="330" alt="Sun over a swaying palm, a bird crossing, a coconut dropping"><br><code>palm</code><br>Sun over a swaying palm, a bird crossing, a coconut dropping</td>
<td width="50%"></td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `boids.gif` | `boids.png` | 120 | A flock that never quite settles, each bird trailing |
| `moon.gif` | `moon.png` | 120 | A moonrise over the floor, a wolf howling while it is high |
| `palm.gif` | `palm.png` | 120 | Sun over a swaying palm, a bird crossing, a coconut dropping, worn on its end |

`palm` is drawn for a badge worn on its end. The frames are already the
way the badge wants them, so upload them like any other.

## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/nature/boids.gif:
```

**Parameters:**
- `-m 5` - Mode 5 (animation, shows one frame after the other)
- `-s 8` - Speed 8 (1 is slowest, 8 is fastest)
- `-w 48` - Frame spacing for the original firmware. Leave it out for the
  open-source [badgemagic-firmware](https://github.com/fossasia/badgemagic-firmware),
  which uses 44

Each badge-ready PNG is 5280×11. At 120 frames these play whole on
badgemagic-firmware; the original firmware gets through 88 frames on an older
build and 42 on a newer one, where the loop jumps back early — see
[which file for which badge](../../README.md#which-file-for-which-badge).

## How It Was Created

Drawn by the effect engine in
[badgemagic-animations](https://github.com/Lartsch/badgemagic-animations),
which writes the strip at the original firmware's 48-pixel frame spacing.
`tools/fromstrip.py` re-tiled that to the 44 this repository keeps and wrote
the GIF beside it.

## Author

Created by [@Lartsch](https://github.com/Lartsch), and used here under the MIT
licence — the text is in [`../LICENSE-lartsch.txt`](../LICENSE-lartsch.txt).
