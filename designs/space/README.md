# Space

Liftoffs, saucers and things that explode overhead. Three of them are drawn
for a badge worn on its end, where there is sky to climb into.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/beam.gif" width="330" alt="A saucer hovers, beams up a figure and pockets it"><br><code>beam</code><br>A saucer hovers, beams up a figure and pockets it</td>
<td width="50%" align="center"><img src="../../previews/fireworks.gif" width="330" alt="Rockets launching in turn and bursting overhead"><br><code>fireworks</code><br>Rockets launching in turn and bursting overhead</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/fireworks-vertical.gif" width="330" alt="Rockets climbing a tall sky and blooming over a skyline"><br><code>fireworks-vertical</code><br>Rockets climbing a tall sky and blooming over a skyline</td>
<td width="50%" align="center"><img src="../../previews/rocket.gif" width="330" alt="A ship ignites on the pad and climbs out of frame"><br><code>rocket</code><br>A ship ignites on the pad and climbs out of frame</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/satellite.gif" width="330" alt="A satellite gliding down past a swirl of shooting stars"><br><code>satellite</code><br>A satellite gliding down past a swirl of shooting stars</td>
<td width="50%" align="center"><img src="../../previews/ufo.gif" width="330" alt="A saucer slides in, beams up a cow and leaves"><br><code>ufo</code><br>A saucer slides in, beams up a cow and leaves</td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `beam.gif` | `beam.png` | 120 | A saucer hovers, beams up a figure and pockets it, worn on its end |
| `fireworks.gif` | `fireworks.png` | 120 | Rockets launching in turn and bursting overhead |
| `fireworks-vertical.gif` | `fireworks-vertical.png` | 120 | Rockets climbing a tall sky and blooming over a skyline, worn on its end |
| `rocket.gif` | `rocket.png` | 120 | A ship ignites on the pad and climbs out of frame, worn on its end |
| `satellite.gif` | `satellite.png` | 120 | A satellite gliding down past a swirl of shooting stars, worn on its end |
| `ufo.gif` | `ufo.png` | 120 | A saucer slides in, beams up a cow and leaves |

`beam`, `fireworks-vertical`, `rocket`, `satellite` are drawn for a badge worn on its end. The frames are already the
way the badge wants them, so upload them like any other.

## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/space/beam.gif:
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
