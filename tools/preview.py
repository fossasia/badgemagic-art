#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
Draw a design the way the badge shows it.

A design is 44 by 11 pixels, which is postage-stamp sized in a browser and
gives no idea of what it looks like on a badge. This reads a badge-ready
PNG - every frame side by side, 44 pixels apart, lit pixels white - and
writes an animated GIF of round LEDs on a dark board, big enough to see.

    python3 tools/preview.py designs/rain/digital-rain-6.png \
        --out previews/digital-rain-6.gif --fps 5

The unlit LEDs stay faintly visible, because on a real badge they are: the
board is dark red plastic with the lamps behind it.

Needs Pillow.
"""
import argparse
import sys

from PIL import Image

WIDTH, HEIGHT = 44, 11
BOARD = (12, 10, 12)
OFF = (26, 6, 4)                 # an unlit LED, seen through the lens
ON = (255, 42, 0)                # a lit one
SS = 4                           # supersampling, for round dots without jaggies


def frames_of(image, width=WIDTH, height=HEIGHT):
    """The frames of a badge-ready strip, each as a set of lit pixels."""
    if image.height != height:
        sys.exit("preview: %d pixels high, expected %d" % (image.height, height))
    if image.width % width:
        sys.exit("preview: %d pixels wide, not a whole number of %d-pixel frames"
                 % (image.width, width))
    grey = image.convert("L")
    return [
        {(x, y)
         for x in range(width) for y in range(height)
         if grey.getpixel((start + x, y)) > 127}
        for start in range(0, image.width, width)
    ]


def render(frame, cell, margin):
    """One frame as an image of LEDs."""
    big = Image.new("RGB", ((WIDTH * cell + 2 * margin) * SS,
                            (HEIGHT * cell + 2 * margin) * SS), BOARD)
    from PIL import ImageDraw
    draw = ImageDraw.Draw(big)
    dot = cell * SS
    pad = dot // 8               # the gap between neighbours, as on the panel
    for y in range(HEIGHT):
        for x in range(WIDTH):
            left = (margin + x * cell) * SS + pad
            top = (margin + y * cell) * SS + pad
            draw.ellipse([left, top, left + dot - 2 * pad, top + dot - 2 * pad],
                         fill=ON if (x, y) in frame else OFF)
    return big.resize((big.width // SS, big.height // SS), Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("strip", help="a badge-ready PNG, frames side by side")
    ap.add_argument("--out", required=True, help="the .gif or .png to write")
    ap.add_argument("--fps", type=float, default=5,
                    help="frames a second, as the badge plays it")
    ap.add_argument("--cell", type=int, default=11, help="pixels per LED")
    ap.add_argument("--margin", type=int, default=8, help="board around the LEDs")
    ap.add_argument("--frame", type=int, help="one frame, for a still")
    ap.add_argument("--max-frames", type=int,
                    help="stop after this many, to keep a long loop's preview small")
    args = ap.parse_args()

    frames = frames_of(Image.open(args.strip))
    if args.max_frames:
        frames = frames[:args.max_frames]
    if args.frame is not None:
        frames = [frames[args.frame]]
    if args.out.endswith(".png"):
        frames = frames[:1]

    images = [render(f, args.cell, args.margin) for f in frames]
    if len(images) == 1:
        images[0].save(args.out)
    else:
        # Two colours and their edges, so a small palette loses nothing; the
        # same one for every frame, or a frame cannot be stored as the
        # difference from the one before it.
        #
        # The palette is chosen from the colours the frames use, one pixel of
        # each, rather than from the frames themselves. A panel is mostly
        # dark, so picking by how often a colour appears spends the palette on
        # the dark and leaves the lit dots to the nearest thing left over: a
        # sparse design came out with no bright dot in it at all.
        seen = set()
        for image in images:
            seen.update(colour for _, colour in image.getcolors(maxcolors=1 << 20))
        swatch = Image.new("RGB", (len(seen), 1))
        swatch.putdata(sorted(seen))
        master = swatch.convert("P", palette=Image.ADAPTIVE, colors=16)
        flat = [im.quantize(palette=master, dither=Image.Dither.NONE) for im in images]
        flat[0].save(args.out, save_all=True, append_images=flat[1:],
                     duration=round(1000 / args.fps), loop=0, optimize=True)
    print("%s: %d frame%s, %dx%d" % (args.out, len(images), "" if len(images) == 1 else "s",
                                     images[0].width, images[0].height))


if __name__ == "__main__":
    main()
