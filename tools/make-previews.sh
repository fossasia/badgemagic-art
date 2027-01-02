#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
#
# Redraw the pictures in DESIGNS.md. Each one is the design's own badge-ready
# PNG, drawn as the LEDs show it, so a preview cannot drift from the file the
# badge is sent.
#
# One picture per design rather than per file: the length variants of a design
# are the same animation over a longer loop, and DESIGNS.md lists them all.
#
# Needs python3 and Pillow.
set -e
cd "$(dirname "$0")/.."
PREVIEW="python3 tools/preview.py"
mkdir -p previews

# design PNG                                      frames a second
set -- \
	"designs/nyan-cat/nyan-cat.png                10" \
	"designs/nyan-cat/nyan-cat-rainbow.png         5" \
	"designs/rain/digital-rain.png                 5" \
	"designs/eyes/eyes.png                         4" \
	"designs/jellyfish/jellyfish.png               4" \
	"designs/jellyfish/jellyfish-vertical.png      4" \
	"designs/game-of-life/life-gliders.png         5" \
	"designs/game-of-life/life-spaceships.png      5" \
	"designs/game-of-life/life-glider-gun.png      5"

for entry in "$@"; do
	# shellcheck disable=SC2086
	set -- $entry
	name=$(basename "$1" .png)
	# A long loop is cut short: the point is to show what it looks like.
	$PREVIEW "$1" --out "previews/$name.gif" --fps "$2" --max-frames 48
done

# The imported collection: one picture each, smaller, because they are shown
# sixty-two to a page in designs/lartsch-effects/README.md.
mkdir -p previews/lartsch
for strip in designs/lartsch-effects/*.png; do
	name=$(basename "$strip" .png)
	$PREVIEW "$strip" --out "previews/lartsch/$name.gif" --fps 10 --max-frames 36 --cell 8
done
