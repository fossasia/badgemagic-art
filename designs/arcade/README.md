# Arcade

Five arcade cabinets playing themselves. Nobody wins, but the ball keeps
moving.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/breakout.gif" width="330" alt="Atari Breakout playing itself, brick by brick"><br><code>breakout</code><br>Atari Breakout playing itself, brick by brick</td>
<td width="50%" align="center"><img src="../../previews/invaders.gif" width="330" alt="A formation of invaders descending on a lone laser"><br><code>invaders</code><br>A formation of invaders descending on a lone laser</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/pacman.gif" width="330" alt="Pac-Man eating his way along the row, a ghost behind him"><br><code>pacman</code><br>Pac-Man eating his way along the row, a ghost behind him</td>
<td width="50%" align="center"><img src="../../previews/pong.gif" width="330" alt="A Pong rally between two paddles that rarely miss"><br><code>pong</code><br>A Pong rally between two paddles that rarely miss</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/snake.gif" width="330" alt="A snake hunting pellets, playing itself"><br><code>snake</code><br>A snake hunting pellets, playing itself</td>
<td width="50%"></td>
</tr>
</table>

## Files

Each design comes as a source GIF (44×11 pixels) and as a badge-ready PNG with
all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `breakout.gif` | `breakout.png` | 120 | Atari Breakout playing itself, brick by brick |
| `invaders.gif` | `invaders.png` | 120 | A formation of invaders descending on a lone laser |
| `pacman.gif` | `pacman.png` | 120 | Pac-Man eating his way along the row, a ghost behind him |
| `pong.gif` | `pong.png` | 120 | A Pong rally between two paddles that rarely miss |
| `snake.gif` | `snake.png` | 120 | A snake hunting pellets, playing itself |


## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/arcade/breakout.gif:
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
