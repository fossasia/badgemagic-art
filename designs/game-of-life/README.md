# Game of Life Animations

Patterns from Conway's Game of Life running on the 44×11 display.

## Files

Each animation comes as a source GIF (44×11 pixels) and as a badge-ready PNG
with all frames side by side.

| Source | Badge-ready | Frames | Content |
|---|---|---|---|
| `life-gliders.gif` | `life-gliders.png` (1936×11) | 44 | Four gliders moving diagonally |
| `life-gliders-long.gif` | `life-gliders-long.png` (3872×11) | 88 | The gliders, longer run |
| `life-spaceships.gif` | `life-spaceships.png` (1936×11) | 44 | Four lightweight spaceships flying sideways |
| `life-spaceships-long.gif` | `life-spaceships-long.png` (3872×11) | 88 | The spaceships, longer run |
| `life-glider-gun.gif` | `life-glider-gun.png` (1320×11) | 30 | A Gosper glider gun firing gliders |
| `life-glider-gun-long.gif` | `life-glider-gun-long.png` (5280×11) | 120 | The glider gun, longer run |

## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 5 -w 48 :designs/game-of-life/life-glider-gun.gif:
```

**Parameters:**
- `-m 5` - Mode 5 (animation, shows one frame after the other)
- `-s 5` - Speed 5 (1 is slowest, 8 is fastest)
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

Each frame is one generation of Conway's Game of Life on a 44×11 grid, drawn
white on black and saved as GIF.

The PNG files were made from the GIFs by placing the frames next to each other.

## Author

Created by [@marcoag](https://github.com/marcoag)
