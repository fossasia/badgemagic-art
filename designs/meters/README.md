# Meters and scopes

The badge as an instrument: waveforms, a spectrum meter, a sonar sweep and a
pendulum that keeps its own time.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/equalizer.gif" width="330" alt="A 22-band spectrum meter with the ballistics of a real one"><br><code>equalizer</code><br>A 22-band spectrum meter with the ballistics of a real one</td>
<td width="50%" align="center"><img src="../../previews/newton.gif" width="330" alt="A five-ball Newton's cradle, clicking back and forth"><br><code>newton</code><br>A five-ball Newton's cradle, clicking back and forth</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/oscilloscope.gif" width="330" alt="A waveform and its harmonics, as a scope would draw them"><br><code>oscilloscope</code><br>A waveform and its harmonics, as a scope would draw them</td>
<td width="50%" align="center"><img src="../../previews/radar.gif" width="330" alt="A sonar sweep lighting up blips as it passes"><br><code>radar</code><br>A sonar sweep lighting up blips as it passes</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/signal.gif" width="330" alt="A radio mast throwing out expanding arcs"><br><code>signal</code><br>A radio mast throwing out expanding arcs</td>
<td width="50%" align="center"><img src="../../previews/subwoofer.gif" width="330" alt="A field of dots where every kick bursts a wave out from the centre"><br><code>subwoofer</code><br>A field of dots where every kick bursts a wave out from the centre</td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `equalizer.gif` | `equalizer.png` | 120 | A 22-band spectrum meter with the ballistics of a real one |
| `newton.gif` | `newton.png` | 120 | A five-ball Newton's cradle, clicking back and forth |
| `oscilloscope.gif` | `oscilloscope.png` | 120 | A waveform and its harmonics, as a scope would draw them |
| `radar.gif` | `radar.png` | 120 | A sonar sweep lighting up blips as it passes |
| `signal.gif` | `signal.png` | 120 | A radio mast throwing out expanding arcs |
| `subwoofer.gif` | `subwoofer.png` | 120 | A field of dots where every kick bursts a wave out from the centre |


## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/meters/equalizer.gif:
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
