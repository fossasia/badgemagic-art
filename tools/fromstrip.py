#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
Take a badge-ready strip from somewhere else and store it the way this
repository does: a 44x11 GIF, and a PNG with the frames 44 pixels apart.

Other badge projects write the strip the original firmware wants, which
steps 48 columns per frame and leaves the last four dark. This reads a strip
at any pitch, checks that nothing lives in the padding it is about to drop,
and writes the pair.

    python3 tools/fromstrip.py their/fire.png --pitch 48 \
        --out designs/topic/fire

Lit pixels are white in everything it reads and writes. Add --invert for a
source that is the other way round.

Needs Pillow.
"""
import argparse
import sys
from pathlib import Path

from PIL import GifImagePlugin, Image

WIDTH, HEIGHT = 44, 11


def frames_of(image, pitch, invert):
    """The frames of the strip, each as a set of lit pixels in 44x11."""
    if image.height != HEIGHT:
        sys.exit("fromstrip: %d pixels high, expected %d" % (image.height, HEIGHT))
    if image.width % pitch:
        sys.exit("fromstrip: %d pixels wide is not a whole number of %d-pixel frames"
                 % (image.width, pitch))
    grey = image.convert("L")
    lit = lambda x, y: (grey.getpixel((x, y)) > 127) != invert
    frames, dropped = [], 0
    for start in range(0, image.width, pitch):
        frames.append({(x, y)
                       for x in range(WIDTH) for y in range(HEIGHT)
                       if lit(start + x, y)})
        dropped += sum(1 for x in range(WIDTH, pitch) for y in range(HEIGHT)
                       if lit(start + x, y))
    if dropped:
        sys.exit("fromstrip: %d lit pixels sit in the columns beyond %d that this "
                 "would drop; the pitch is wrong, or the design is not 44 wide"
                 % (dropped, WIDTH))
    return frames


def write_gif(frames, path, fps):
    """The animation itself, one 44x11 frame at a time.

    Written block by block rather than with Image.save(save_all=True),
    because that drops a frame identical to the one before it and adds its
    time to that one instead. A GIF player cannot tell the difference; the
    badge can, since it gives every frame the same time and a held pose is
    held by repeating it. An animation that pauses would come back from
    such a file faster than it went in, and shorter.
    """
    pictures = []
    for lit in frames:
        picture = Image.new("P", (WIDTH, HEIGHT), 0)
        picture.putpalette([0, 0, 0, 255, 255, 255] + [0] * 762)
        for x, y in lit:
            picture.putpixel((x, y), 1)
        pictures.append(picture)

    delay = max(1, round(100 / fps))          # hundredths of a second
    with open(path, "wb") as gif:
        for block in GifImagePlugin.getheader(pictures[0], pictures[0].getpalette())[0]:
            gif.write(block)
        gif.write(b"!\xff\x0bNETSCAPE2.0\x03\x01\x00\x00\x00")   # loop for ever
        for picture in pictures:
            gif.write(b"!\xf9\x04\x04" + delay.to_bytes(2, "little") + b"\x00\x00")
            for block in GifImagePlugin.getdata(picture):
                gif.write(block)
        gif.write(b";")


def write_png(frames, path):
    """The frames side by side, as this repository's designs are stored."""
    strip = Image.new("RGB", (len(frames) * WIDTH, HEIGHT), (0, 0, 0))
    for number, lit in enumerate(frames):
        for x, y in lit:
            strip.putpixel((number * WIDTH + x, y), (255, 255, 255))
    strip.save(path)
    return strip


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("strip", help="the strip to read")
    ap.add_argument("--out", required=True,
                    help="where to write, without a suffix: .gif and .png are added")
    ap.add_argument("--pitch", type=int, default=48,
                    help="pixels between frames in the source (default 48)")
    ap.add_argument("--fps", type=float, default=7,
                    help="how fast the GIF plays; the badge's own speed is set when uploading")
    ap.add_argument("--frames", type=int, help="keep only this many frames")
    ap.add_argument("--invert", action="store_true",
                    help="the source is dark art on a light background")
    args = ap.parse_args()

    frames = frames_of(Image.open(args.strip), args.pitch, args.invert)
    if args.frames:
        frames = frames[:args.frames]
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    write_gif(frames, out.with_suffix(".gif"), args.fps)
    png = write_png(frames, out.with_suffix(".png"))
    print("%s: %d frames, gif 44x11, png %dx%d" %
          (out.name, len(frames), png.width, png.height))


if __name__ == "__main__":
    main()
