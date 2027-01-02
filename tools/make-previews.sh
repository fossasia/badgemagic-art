#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
#
# Redraw every picture in the README and in the topic pages. Each one is the
# design's own badge-ready PNG, drawn as the LEDs show it, so a preview cannot
# drift from the file the badge is sent.
#
# One picture per design rather than per file: the length variants of a design
# are the same animation over a longer loop, and the topic page lists them all.
#
# Needs python3 and Pillow.
set -e
cd "$(dirname "$0")/.."
mkdir -p previews

for strip in designs/*/*.png; do
	name=$(basename "$strip" .png)
	case "$name" in
		# Length variants of a design drawn above.
		*-long | *-42 | *-6) continue ;;
	esac

	# How fast to play the picture. The badge's own speed is set when
	# uploading; this is only what looks right on the page.
	case "$name" in
		eyes | jellyfish | jellyfish-vertical) fps=4 ;;
		nyan-cat-rainbow | digital-rain | life-gliders | life-spaceships | life-glider-gun) fps=5 ;;
		*) fps=10 ;;
	esac

	# A long loop is cut short: the point is to show what it looks like.
	python3 tools/preview.py "$strip" --out "previews/$name.gif" --fps "$fps" --max-frames 48
done
