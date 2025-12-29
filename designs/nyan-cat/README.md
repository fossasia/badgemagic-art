# Nyan Cat Animation

An animated cat pixel art for LED badges.

## Files

- `nyan-cat.gif` - Source animation (44×11 pixels, 13 frames)
- `nyan-cat.png` - Badge-ready format (572×11 pixels)

## Upload to Badge

```bash
./led-badge-11x44.py -m 4 -s 8 :designs/nyan-cat/nyan-cat.png:
```

**Parameters:**
- `-m 4` - Mode 4 (still-centered, cycles through frames in place)
- `-s 8` - Speed 8 (fastest animation speed)

## How It Was Created

1. Started with a cat GIF
2. Cropped to remove excess white space (kept middle 30% of height)
3. Resized to exactly 44×11 pixels to match badge dimensions
4. Edited in Piskel to refine the animation
5. Converted with ffmpeg:
   ```bash
   ffmpeg -i nyan-cat.gif -filter:v "negate,tile=13x1" -frames:v 1 -y nyan-cat.png
   ```

The `negate` filter inverts colors so the cat appears bright on the dark LED background.

## Author

Created by [@marcoag](https://github.com/marcoag)
