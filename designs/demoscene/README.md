# Demoscene

Effects in the demo-scene tradition: plasma fields, wormholes, starfields
and rotating bars, the sort of thing that filled an Amiga screen between
floppy swaps.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/cylon.gif" width="330" alt="A scanner eye sweeping back and forth"><br><code>cylon</code><br>A scanner eye sweeping back and forth</td>
<td width="50%" align="center"><img src="../../previews/dna.gif" width="330" alt="A double helix turning, rungs and all"><br><code>dna</code><br>A double helix turning, rungs and all</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/flythrough.gif" width="330" alt="Rings sweeping out past you, eating the corridor behind them"><br><code>flythrough</code><br>Rings sweeping out past you, eating the corridor behind them</td>
<td width="50%" align="center"><img src="../../previews/flythrough-gate.gif" width="330" alt="Depth rings marching out of a portal, one hairline at a time"><br><code>flythrough-gate</code><br>Depth rings marching out of a portal, one hairline at a time</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lissajous.gif" width="330" alt="A Lissajous knot drawing itself, with a phosphor trail"><br><code>lissajous</code><br>A Lissajous knot drawing itself, with a phosphor trail</td>
<td width="50%" align="center"><img src="../../previews/metaballs.gif" width="330" alt="Blobs merging and parting like liquid"><br><code>metaballs</code><br>Blobs merging and parting like liquid</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/plasma.gif" width="330" alt="Interfering sine waves, the demo-scene staple"><br><code>plasma</code><br>Interfering sine waves, the demo-scene staple</td>
<td width="50%" align="center"><img src="../../previews/rasterbars.gif" width="330" alt="Copper raster bars sliding over one another"><br><code>rasterbars</code><br>Copper raster bars sliding over one another</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/raypulse.gif" width="330" alt="Dashes streaming outward along eight converging rays"><br><code>raypulse</code><br>Dashes streaming outward along eight converging rays</td>
<td width="50%" align="center"><img src="../../previews/starfield.gif" width="330" alt="Stars emerging from one pixel at the centre, widening towards the rim"><br><code>starfield</code><br>Stars emerging from one pixel at the centre, widening towards the rim</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/starfield-rays.gif" width="330" alt="The same flight, drawn as rays off a single emitter"><br><code>starfield-rays</code><br>The same flight, drawn as rays off a single emitter</td>
<td width="50%" align="center"><img src="../../previews/tunnel.gif" width="330" alt="An XOR checkerboard wormhole"><br><code>tunnel</code><br>An XOR checkerboard wormhole</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/twister.gif" width="330" alt="A bar rotating in three dimensions, Amiga style"><br><code>twister</code><br>A bar rotating in three dimensions, Amiga style</td>
<td width="50%" align="center"><img src="../../previews/warp.gif" width="330" alt="Speed lines streaking from a vanishing point"><br><code>warp</code><br>Speed lines streaking from a vanishing point</td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `cylon.gif` | `cylon.png` | 120 | A scanner eye sweeping back and forth |
| `dna.gif` | `dna.png` | 120 | A double helix turning, rungs and all |
| `flythrough.gif` | `flythrough.png` | 120 | Rings sweeping out past you, eating the corridor behind them |
| `flythrough-gate.gif` | `flythrough-gate.png` | 120 | Depth rings marching out of a portal, one hairline at a time |
| `lissajous.gif` | `lissajous.png` | 120 | A Lissajous knot drawing itself, with a phosphor trail |
| `metaballs.gif` | `metaballs.png` | 120 | Blobs merging and parting like liquid |
| `plasma.gif` | `plasma.png` | 120 | Interfering sine waves, the demo-scene staple |
| `rasterbars.gif` | `rasterbars.png` | 120 | Copper raster bars sliding over one another |
| `raypulse.gif` | `raypulse.png` | 120 | Dashes streaming outward along eight converging rays |
| `starfield.gif` | `starfield.png` | 120 | Stars emerging from one pixel at the centre, widening towards the rim |
| `starfield-rays.gif` | `starfield-rays.png` | 120 | The same flight, drawn as rays off a single emitter |
| `tunnel.gif` | `tunnel.png` | 120 | An XOR checkerboard wormhole |
| `twister.gif` | `twister.png` | 120 | A bar rotating in three dimensions, Amiga style |
| `warp.gif` | `warp.png` | 120 | Speed lines streaking from a vanishing point |


## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/demoscene/cylon.gif:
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
