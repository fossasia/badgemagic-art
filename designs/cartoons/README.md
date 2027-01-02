# Cartoons

Small gags that play out over a few seconds and start again: a bubble bursts,
a fly meets a wall, a cat chases a mouse.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/boing.gif" width="330" alt="A ball slamming side to side, squashing as it lands"><br><code>boing</code><br>A ball slamming side to side, squashing as it lands</td>
<td width="50%" align="center"><img src="../../previews/cat-mouse.gif" width="330" alt="A cat bolts after a mouse, then trots back to nap"><br><code>cat-mouse</code><br>A cat bolts after a mouse, then trots back to nap</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/coffee.gif" width="330" alt="A mug steams, the drinker shakes, and settles into a sip"><br><code>coffee</code><br>A mug steams, the drinker shakes, and settles into a sip</td>
<td width="50%" align="center"><img src="../../previews/drive.gif" width="330" alt="A car cruising rolling hills past swaying street lamps"><br><code>drive</code><br>A car cruising rolling hills past swaying street lamps</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/gum.gif" width="330" alt="A face blows a bubble of gum until it bursts"><br><code>gum</code><br>A face blows a bubble of gum until it bursts</td>
<td width="50%" align="center"><img src="../../previews/live.gif" width="330" alt="A blinking record dot beside a steady LIVE"><br><code>live</code><br>A blinking record dot beside a steady LIVE</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/moody.gif" width="330" alt="A face cycling through smiles, frowns, surprise and goofing"><br><code>moody</code><br>A face cycling through smiles, frowns, surprise and goofing</td>
<td width="50%" align="center"><img src="../../previews/peekaboo.gif" width="330" alt="A robot peeks in from each edge in turn and says hello"><br><code>peekaboo</code><br>A robot peeks in from each edge in turn and says hello</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/splat.gif" width="330" alt="A fly rattles the wall, hits it, and wiggles its legs"><br><code>splat</code><br>A fly rattles the wall, hits it, and wiggles its legs</td>
<td width="50%" align="center"><img src="../../previews/tank.gif" width="330" alt="A tank hunts a man along the floor: duck, hit, rise, two shells"><br><code>tank</code><br>A tank hunts a man along the floor: duck, hit, rise, two shells</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/wipers.gif" width="330" alt="Wipers sweeping arcs across rain-dotted glass"><br><code>wipers</code><br>Wipers sweeping arcs across rain-dotted glass</td>
<td width="50%"></td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `boing.gif` | `boing.png` | 120 | A ball slamming side to side, squashing as it lands |
| `cat-mouse.gif` | `cat-mouse.png` | 120 | A cat bolts after a mouse, then trots back to nap |
| `coffee.gif` | `coffee.png` | 120 | A mug steams, the drinker shakes, and settles into a sip |
| `drive.gif` | `drive.png` | 120 | A car cruising rolling hills past swaying street lamps |
| `gum.gif` | `gum.png` | 120 | A face blows a bubble of gum until it bursts |
| `live.gif` | `live.png` | 120 | A blinking record dot beside a steady LIVE |
| `moody.gif` | `moody.png` | 120 | A face cycling through smiles, frowns, surprise and goofing |
| `peekaboo.gif` | `peekaboo.png` | 120 | A robot peeks in from each edge in turn and says hello |
| `splat.gif` | `splat.png` | 120 | A fly rattles the wall, hits it, and wiggles its legs |
| `tank.gif` | `tank.png` | 120 | A tank hunts a man along the floor: duck, hit, rise, two shells |
| `wipers.gif` | `wipers.png` | 120 | Wipers sweeping arcs across rain-dotted glass |


## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/cartoons/boing.gif:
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
