# BadgeMagic Art

A collection of pixel art designs for LED name badges (11x44 pixel displays).

**[Browse the designs](DESIGNS.md)** — every design with a picture of what it
looks like on a badge.

## Hardware Compatibility

This repository contains designs for LED badges with:
- **11x44 pixels** (most common)
- **12x48 pixels**

These badges typically identify as:
```
idVendor=0416, idProduct=5020
LSicroelectronics LS32 Custm HID
```

## Quick Start

### Prerequisites

Install the LED badge python tool from [led-badge-ls32](https://github.com/fossasia/led-name-badge-ls32):

```bash
# Install dependencies (Debian/Ubuntu)
sudo apt install python3-usb python3-pil

# Install udev rules for non-root access
sudo cp 99-led-badge-44x11.rules /etc/udev/rules.d/
sudo udevadm control --reload-rules && sudo udevadm trigger
```

### Upload Designs

```bash
# Upload an animation (mode 4 = still-centered, speed 8 = fastest)
./led-badge-11x44.py -m 4 -s 8 :path/to/design.png:

# Upload text
./led-badge-11x44.py "Hello World!"

# Multiple messages
./led-badge-11x44.py -m 0,4 -s 6,8 "Scrolling text" :animation.png:
```

## Creating Animations

Some suggestions so you can create your own animations:

### Step 1: Create or Source Your GIF

Start with a GIF animation at any size. You can:
- Create pixel art in [Piskel](https://www.piskelapp.com/)
- Download existing GIFs
- Convert videos to GIF

### Step 2: Prepare in Piskel (Optional)

1. Open [Piskel](https://www.piskelapp.com/)
2. Import your GIF: **Import** → **Browse images**
3. Edit your animation:
   - Resize to roughly match 44x11 aspect ratio
   - Adjust frame count (fewer frames = faster animation)
   - Crop unnecessary areas
   - Add/remove frames
4. Export as GIF: **Export** → **GIF**

### Step 3: Convert to Badge Format

The badge requires PNGs with specific dimensions:

**For 11x44 badges:**
- Height: 11 pixels (fixed)
- Width: 44 pixels × number of frames
- Maximum: 123 frames (5,412 pixels wide)
- Format: Tiled frames horizontally

#### Conversion Command

Once the GIF is 44×11, `tools/strip.py` writes the badge-ready PNG and says
what it made, so the result can be checked rather than trusted:

```bash
python3 tools/strip.py designs/your-topic/your-design.gif
```

It needs python3 and Pillow. Add `--invert` if your GIF is dark art on a
light background, which is what most pixel-art editors export — the script
says so if more than half of the average frame comes out lit.

The same thing with ffmpeg, if you would rather:

```bash
# Basic conversion (13 frames)
ffmpeg -i your_animation.gif -filter:v "negate,tile=13x1" -frames:v 1 -y output.png

# With 123 frames (looped for smooth playback)
ffmpeg -i your_animation.gif -filter_complex "negate,loop=8:1:0,trim=end_frame=123,tile=123x1" -frames:v 1 -y output.png
```

**Filter breakdown:**
- `negate` - Inverts colors (bright animation on dark background)
- `loop=8:1:0` - Loops the animation 8 more times
- `trim=end_frame=123` - Limits to 123 frames (badge maximum)
- `tile=123x1` - Arranges frames horizontally

#### Advanced: Scaling GIFs

If your GIF isn't already 44x11:

```bash
# Scale to 44x11, then tile
ffmpeg -i your_animation.gif -filter:v "\
format=gray,\
eq=contrast=3.5:brightness=0.22,\
unsharp=9:9:3,\
scale=44:11:flags=lanczos,\
negate,\
tile=13x1" -frames:v 1 -y output.png
```

## PNG Requirements

### Critical Specifications

- **Height:** Exactly 11 pixels (or 12 for 12x48 badges)
- **Width:** 44 × N frames (where N ≤ 123)
- **Maximum frames:** 123 frames = 5,412 pixels wide
- **Format:** All frames tiled horizontally in a single row
- **Color:** Black and white would probably give you the best result.

### Example Dimensions

- 13 frames: 572 × 11 pixels
- 24 frames: 1,056 × 11 pixels
- 123 frames: 5,412 × 11 pixels (maximum)

### Display Modes

- **Mode 0:** Scroll left (default)
- **Mode 1:** Scroll right
- **Mode 2:** Scroll up
- **Mode 3:** Scroll down
- **Mode 4:** Still-centered (best for in-place animations)
- **Mode 5:** Animation mode
- **Mode 6:** Drop-down effect
- **Mode 7:** Curtain effect
- **Mode 8:** Laser effect

**For tiled frame animations, use Mode 4.**

## Examples

[DESIGNS.md](DESIGNS.md) has every design in the repository, each with a
picture of it on a badge, its frame counts and the command that uploads it.
In short:

| Design | Topic |
|---|---|
| Nyan Cat, plain and with a rainbow trail | `designs/nyan-cat/` |
| Digital rain, in four loop lengths | `designs/rain/` |
| Two eyes that blink, and a smile | `designs/eyes/` |
| Jellyfish, upright or for a badge worn sideways | `designs/jellyfish/` |
| Gliders, spaceships and a glider gun from Conway's Game of Life | `designs/game-of-life/` |
| Sixty-two procedural effects, contributed from another project | `designs/lartsch-effects/` |

Designs are grouped by topic, one directory per topic. See the `README.md` in
each directory for the files, frame counts and which badge firmware plays them.

## Contributing

We welcome your pixel art designs!

### Submission Guidelines

1. **Fork this repository**
2. **Create your design** following the PNG requirements above
3. **Add to `designs/` directory:**
   ```
   designs/your-topic/
   ├── your-design.gif (optional, source file)
   ├── your-design.png (required, badge-ready)
   └── README.md (description, upload command, author section - optional)
   ```
4. **Build the badge-ready PNG** with `python3 tools/strip.py designs/your-topic/your-design.gif`
5. **Add it to [DESIGNS.md](DESIGNS.md)**: put the design in the list at the top of `tools/make-previews.sh`, run that script to draw its picture, and write its section
6. **Add author credit** (optional): Include an Author section in your design's README with your GitHub/social links to get credit for your work
7. **Test on your badge** before submitting
8. **Open a Pull Request** with:
   - Clear title (e.g., "Add dancing robot animation")
   - Description of your design
   - Screenshot or GIF preview
   - Upload command

### Design Tips

- **High contrast** works best on LED displays
- **Bold lines** are more visible than fine details
- **12-24 frames** is a good range for smooth animations
- **Test on the actual badge** - it looks different than on screen!
- **Invert colors** if needed (negate filter)

### What We're Looking For

- Pixel art animations
- Holiday/seasonal designs
- Gaming references
- Memes and internet culture
- Abstract patterns
- Custom logos
- Text effects

## Tools & Resources

- [Piskel](https://www.piskelapp.com/) - Free online pixel art editor
- [Aseprite](https://www.aseprite.org/) - Professional pixel art tool
- [GIMP](https://www.gimp.org/) - Free image editor with animation support
- [FFmpeg](https://ffmpeg.org/) - Command-line video/image converter

### In this repository

- `tools/strip.py` - a 44×11 GIF to the badge-ready PNG
- `tools/fromstrip.py` - the other way round: a badge-ready strip from another
  project back to the GIF and PNG kept here, at any frame spacing
- `tools/preview.py` - a badge-ready PNG drawn as the LEDs show it
- `tools/make-previews.sh` - redraws every picture in [DESIGNS.md](DESIGNS.md)

## License

See [LICENSE](LICENSE) file for details.

## Credits

Built for badge magic and other supported badges.

`designs/lartsch-effects/` holds sixty-two animations by
[Lartsch](https://github.com/Lartsch), drawn by the effect engine in
[Lartsch/badgemagic-animations](https://github.com/Lartsch/badgemagic-animations)
and used here under the MIT licence, which is kept with them in
[`designs/lartsch-effects/LICENSE.txt`](designs/lartsch-effects/LICENSE.txt).
