#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
Turn an animation into the badge-ready strip this repository stores.

A design is kept twice: as a GIF of 44 by 11 pixels, which is the animation
itself, and as a PNG with every frame side by side, which is what the upload
tool sends. This writes the second from the first, and says what it made, so
a design can be checked rather than trusted.

    python3 tools/strip.py designs/rain/digital-rain-6.gif

    python3 tools/strip.py cat.gif --out designs/cat/cat.png --invert

Lit pixels are white in both files. A source drawn the other way round -
dark art on a white background, which is what most pixel-art editors
export - needs --invert.

The frames are written 44 pixels apart, which is what the open-source
badgemagic-firmware plays. The original firmware steps 48 columns per frame
and wants --pitch 48, though for it the GIF can be uploaded directly with
the upload tool's -w 48.

Needs Pillow.
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageSequence

WIDTH, HEIGHT = 44, 11
# The original firmware stores 8 messages of 10 frames; the open-source one
# is not limited this way. Longer animations are allowed, with a word about it.
ORIGINAL_MAX_FRAMES = 80


def lit_frames(path, invert):
    """Every frame of the source as a set of lit pixels."""
    image = Image.open(path)
    frames = []
    for frame in ImageSequence.Iterator(image):
        grey = frame.convert("L")
        if grey.size != (WIDTH, HEIGHT):
            sys.exit("strip: %s is %dx%d, expected %dx%d"
                     % (path, grey.size[0], grey.size[1], WIDTH, HEIGHT))
        frames.append({(x, y)
                       for x in range(WIDTH) for y in range(HEIGHT)
                       if (grey.getpixel((x, y)) > 127) != invert})
    return frames


def strip_image(frames, pitch):
    """The frames side by side, lit pixels white, as the upload tool reads them."""
    strip = Image.new("RGB", (len(frames) * pitch, HEIGHT), (0, 0, 0))
    for number, lit in enumerate(frames):
        for x, y in lit:
            strip.putpixel((number * pitch + x, y), (255, 255, 255))
    return strip


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", help="the animation, as a 44x11 GIF")
    ap.add_argument("--out", help="the PNG to write (default: the source, with .png)")
    ap.add_argument("--invert", action="store_true",
                    help="the source is dark art on a light background")
    ap.add_argument("--pitch", type=int, default=WIDTH,
                    help="pixels between frames: 44, or 48 for the original firmware")
    args = ap.parse_args()

    out = Path(args.out) if args.out else Path(args.source).with_suffix(".png")
    frames = lit_frames(args.source, args.invert)
    if not frames:
        sys.exit("strip: %s holds no frames" % args.source)
    lit = sum(len(f) for f in frames) / len(frames)
    if lit > WIDTH * HEIGHT / 2:
        print("strip: note, more than half of every frame is lit on average. "
              "If the design is meant to be bright art on a dark badge, it "
              "wants --invert%s." % (" taken off" if args.invert else ""),
              file=sys.stderr)

    image = strip_image(frames, args.pitch)
    image.save(out)
    print("%s: %d frames, %dx%d, %.0f%% lit" %
          (out, len(frames), image.width, image.height, 100 * lit / (WIDTH * HEIGHT)))
    if len(frames) > ORIGINAL_MAX_FRAMES:
        print("%s: %d frames is more than the original firmware plays; see the "
              "README on which badge plays how much" % (out, len(frames)), file=sys.stderr)


if __name__ == "__main__":
    main()
