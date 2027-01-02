# Underwater

Below the surface, all drawn for a badge worn on its end: the panel becomes a
water column, with the surface at the top.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/diver.gif" width="330" alt="A diver holding depth while bubbles race to the surface"><br><code>diver</code><br>A diver holding depth while bubbles race to the surface</td>
<td width="50%" align="center"><img src="../../previews/fishing.gif" width="330" alt="The line drops, a fish nibbles exactly once, then leaves"><br><code>fishing</code><br>The line drops, a fish nibbles exactly once, then leaves</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/periscope.gif" width="330" alt="A submarine scope rises, scans and retracts"><br><code>periscope</code><br>A submarine scope rises, scans and retracts</td>
<td width="50%"></td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `diver.gif` | `diver.png` | 120 | A diver holding depth while bubbles race to the surface, worn on its end |
| `fishing.gif` | `fishing.png` | 120 | The line drops, a fish nibbles exactly once, then leaves, worn on its end |
| `periscope.gif` | `periscope.png` | 120 | A submarine scope rises, scans and retracts, worn on its end |

`diver`, `fishing`, `periscope` are drawn for a badge worn on its end. The frames are already the
way the badge wants them, so upload them like any other.

## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/underwater/diver.gif:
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
