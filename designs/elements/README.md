# Fire and water

Flame, rain and surf: the slow, shapeless things, which suit a panel this
small better than detail does.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/fire.gif" width="330" alt="Flame tongues licking upward, sparks rising off them"><br><code>fire</code><br>Flame tongues licking upward, sparks rising off them</td>
<td width="50%" align="center"><img src="../../previews/raindrops.gif" width="330" alt="Sparse concentric ripples, spreading and fading"><br><code>raindrops</code><br>Sparse concentric ripples, spreading and fading</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/storm.gif" width="330" alt="A storm seen side on: drop curtains, cloud, splashes, lightning"><br><code>storm</code><br>A storm seen side on: drop curtains, cloud, splashes, lightning</td>
<td width="50%" align="center"><img src="../../previews/wave.gif" width="330" alt="Swells rolling out and breaking into fizz"><br><code>wave</code><br>Swells rolling out and breaking into fizz</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/wave-curl.gif" width="330" alt="A swell rises, curls over and splashes the shore"><br><code>wave-curl</code><br>A swell rises, curls over and splashes the shore</td>
<td width="50%"></td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `fire.gif` | `fire.png` | 120 | Flame tongues licking upward, sparks rising off them |
| `raindrops.gif` | `raindrops.png` | 120 | Sparse concentric ripples, spreading and fading |
| `storm.gif` | `storm.png` | 120 | A storm seen side on: drop curtains, cloud, splashes, lightning |
| `wave.gif` | `wave.png` | 120 | Swells rolling out and breaking into fizz |
| `wave-curl.gif` | `wave-curl.png` | 120 | A swell rises, curls over and splashes the shore |


## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/elements/fire.gif:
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
