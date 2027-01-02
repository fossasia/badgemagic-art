# Hearts

Heartbeats, and the ripples they send out. Two of these are drawn for a badge
worn on its end.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/heart-balloons.gif" width="330" alt="A heartbeat in three stages, releasing balloons upward"><br><code>heart-balloons</code><br>A heartbeat in three stages, releasing balloons upward</td>
<td width="50%" align="center"><img src="../../previews/heartbeat.gif" width="330" alt="An ECG trace with a heart beating at the end of it"><br><code>heartbeat</code><br>An ECG trace with a heart beating at the end of it</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/pulse.gif" width="330" alt="A heart at the centre sending ripples to all four edges"><br><code>pulse</code><br>A heart at the centre sending ripples to all four edges</td>
<td width="50%" align="center"><img src="../../previews/pulse-alt.gif" width="330" alt="The same ripples, with a rounder heart at the middle"><br><code>pulse-alt</code><br>The same ripples, with a rounder heart at the middle</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/pulse-vertical.gif" width="330" alt="The heart low on the panel, ripples climbing to the top"><br><code>pulse-vertical</code><br>The heart low on the panel, ripples climbing to the top</td>
<td width="50%"></td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `heart-balloons.gif` | `heart-balloons.png` | 120 | A heartbeat in three stages, releasing balloons upward, worn on its end |
| `heartbeat.gif` | `heartbeat.png` | 120 | An ECG trace with a heart beating at the end of it |
| `pulse.gif` | `pulse.png` | 120 | A heart at the centre sending ripples to all four edges |
| `pulse-alt.gif` | `pulse-alt.png` | 120 | The same ripples, with a rounder heart at the middle |
| `pulse-vertical.gif` | `pulse-vertical.png` | 120 | The heart low on the panel, ripples climbing to the top, worn on its end |

`heart-balloons`, `pulse-vertical` are drawn for a badge worn on its end. The frames are already the
way the badge wants them, so upload them like any other.

## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/hearts/heart-balloons.gif:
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
