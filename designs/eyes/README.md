# Eyes Animation

A face for the badge: two big eyes that blink, and a smile.

## Designs

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/eyes.gif" width="330" alt="Two eyes that blink, and a smile"><br><code>eyes</code><br>Two eyes that blink, and a smile</td>
<td width="50%"></td>
</tr>
</table>

## Files

- `eyes.gif` - Source animation (44×11 pixels, 21 frames)
- `eyes.png` - Badge-ready format (924×11 pixels)

## Upload to Badge

```bash
./led-badge-11x44.py -m 5 -s 5 -w 48 :designs/eyes/eyes.gif:
```

**Parameters:**
- `-m 5` - Mode 5 (animation, shows one frame after the other)
- `-s 5` - Speed 5 (1 is slowest, 8 is fastest)
- `-w 48` - Frame spacing for the original firmware. Leave it out for the
  open-source [badgemagic-firmware](https://github.com/fossasia/badgemagic-firmware),
  which uses 44

Uploading a GIF directly needs a recent
[led-name-badge-ls32](https://github.com/fossasia/led-name-badge-ls32). The PNG
file has its frames 44 pixels apart.

With 21 frames it plays completely on every firmware we tested.

## How It Was Created

Drawn as 44×11 pixel frames, white on black, and saved as GIF. The PNG file was
made from the GIF by placing the frames next to each other.

## Author

Created by [@marcoag](https://github.com/marcoag)
