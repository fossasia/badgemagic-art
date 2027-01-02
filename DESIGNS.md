# The designs

Every design in this repository, with a picture of what it looks like on a
badge. Each topic has its own directory under `designs/`, and its README
there has the details and the author.

The pictures are drawn from each design's badge-ready PNG — the same file the
badge is sent — by `tools/make-previews.sh`, so a picture cannot show
something the badge would not. They are not photographs of a badge. A design
that loops for longer than 48 frames is cut short here; the file is not.

| Design | Topic | Frames | Badge-ready PNG | Worn |
|---|---|---|---|---|
| [Nyan Cat](#nyan-cat) | `nyan-cat` | 13 | 572×11 | flat |
| [Nyan Cat, with a rainbow](#nyan-cat-with-a-rainbow) | `nyan-cat` | 66 | 2904×11 | flat |
| [Digital rain](#digital-rain) | `rain` | 6, 42, 44, 88 | up to 3872×11 | flat |
| [Eyes](#eyes) | `eyes` | 21 | 924×11 | flat |
| [Jellyfish](#jellyfish) | `jellyfish` | 88 | 3872×11 | flat |
| [Jellyfish, rotated](#jellyfish-rotated) | `jellyfish` | 6, 88 | up to 3872×11 | sideways |
| [Gliders](#gliders) | `game-of-life` | 44, 88 | up to 3872×11 | flat |
| [Spaceships](#spaceships) | `game-of-life` | 44, 88 | up to 3872×11 | flat |
| [Glider gun](#glider-gun) | `game-of-life` | 30, 120 | up to 5280×11 | flat |

Sixteen files in all: nine designs, some of them in more than one loop length.
Which length to use depends on the firmware — see
[Which file for which badge](#which-file-for-which-badge).

On top of those there is a whole collection of sixty-two procedural effects,
contributed from another project and listed on its own page — see
[Procedural effects](#procedural-effects) below.

## Nyan Cat

![Nyan Cat](previews/nyan-cat.gif)

The cat, bobbing. The first design in the repository, and the one the main
README walks through.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/nyan-cat/nyan-cat.gif` | 13 | `nyan-cat.png`, 572×11 |

```bash
./led-badge-11x44.py -m 4 -s 8 :designs/nyan-cat/nyan-cat.png:
```

## Nyan Cat, with a rainbow

![Nyan Cat with a rainbow trail](previews/nyan-cat-rainbow.gif)

The cat flying, with a rainbow trail behind it and stars going past.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/nyan-cat/nyan-cat-rainbow.gif` | 66 | `nyan-cat-rainbow.png`, 2904×11 |

```bash
./led-badge-11x44.py -m 5 -s 3 -w 48 :designs/nyan-cat/nyan-cat-rainbow.gif:
```

## Digital rain

![Digital rain](previews/digital-rain.gif)

Drops running down the display in the style of a "digital rain" screen. Every
second column has its own strip of drops, as long as the distance it falls in
one loop, so the last frame runs into the first without a jump.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/rain/digital-rain-6.gif` | 6 | `digital-rain-6.png`, 264×11 |
| `designs/rain/digital-rain-42.gif` | 42 | `digital-rain-42.png`, 1848×11 |
| `designs/rain/digital-rain.gif` | 44 | `digital-rain.png`, 1936×11 |
| `designs/rain/digital-rain-long.gif` | 88 | `digital-rain-long.png`, 3872×11 |

```bash
./led-badge-11x44.py -m 5 -s 5 -w 48 :designs/rain/digital-rain-42.gif:
```

## Eyes

![Two eyes and a smile](previews/eyes.gif)

A face: two big eyes that blink, and a smile.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/eyes/eyes.gif` | 21 | `eyes.png`, 924×11 |

```bash
./led-badge-11x44.py -m 5 -s 5 -w 48 :designs/eyes/eyes.gif:
```

## Jellyfish

![Jellyfish drifting](previews/jellyfish.gif)

Jellyfish drifting across the display, pulsing as they swim.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/jellyfish/jellyfish.gif` | 88 | `jellyfish.png`, 3872×11 |

```bash
./led-badge-11x44.py -m 5 -s 3 -w 48 :designs/jellyfish/jellyfish.gif:
```

## Jellyfish, rotated

![Jellyfish for a badge worn sideways](previews/jellyfish-vertical.gif)

The same jellyfish turned on their side, for a badge worn rotated by 90
degrees: on the badge they swim upwards.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/jellyfish/jellyfish-vertical-6.gif` | 6 | `jellyfish-vertical-6.png`, 264×11 |
| `designs/jellyfish/jellyfish-vertical.gif` | 88 | `jellyfish-vertical.png`, 3872×11 |

```bash
./led-badge-11x44.py -m 5 -s 3 -w 48 :designs/jellyfish/jellyfish-vertical-6.gif:
```

## Gliders

![Four gliders crossing the display](previews/life-gliders.gif)

Four gliders from Conway's Game of Life, moving diagonally.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/game-of-life/life-gliders.gif` | 44 | `life-gliders.png`, 1936×11 |
| `designs/game-of-life/life-gliders-long.gif` | 88 | `life-gliders-long.png`, 3872×11 |

```bash
./led-badge-11x44.py -m 5 -s 5 -w 48 :designs/game-of-life/life-gliders.gif:
```

## Spaceships

![Lightweight spaceships flying sideways](previews/life-spaceships.gif)

Four lightweight spaceships, flying sideways across the display.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/game-of-life/life-spaceships.gif` | 44 | `life-spaceships.png`, 1936×11 |
| `designs/game-of-life/life-spaceships-long.gif` | 88 | `life-spaceships-long.png`, 3872×11 |

```bash
./led-badge-11x44.py -m 5 -s 5 -w 48 :designs/game-of-life/life-spaceships.gif:
```

## Glider gun

![A Gosper glider gun firing](previews/life-glider-gun.gif)

A Gosper glider gun, firing a glider every thirty frames.

| File | Frames | Badge-ready |
|---|---|---|
| `designs/game-of-life/life-glider-gun.gif` | 30 | `life-glider-gun.png`, 1320×11 |
| `designs/game-of-life/life-glider-gun-long.gif` | 120 | `life-glider-gun-long.png`, 5280×11 |

```bash
./led-badge-11x44.py -m 5 -s 5 -w 48 :designs/game-of-life/life-glider-gun.gif:
```

## Procedural effects

![Plasma](previews/lartsch/plasma.gif)
![Pac-Man](previews/lartsch/pacman.gif)
![A diver holding depth](previews/lartsch/diver.gif)

Sixty-two more animations, by [Lartsch](https://github.com/Lartsch) and drawn
by the effect engine in
[Lartsch/badgemagic-animations](https://github.com/Lartsch/badgemagic-animations):
demoscene plasma and tunnels, Pac-Man, Pong and Conway, meters and scopes,
cartoon gags, and ten upright pieces for a badge worn on its end. They are
MIT-licensed, and the licence sits with them.

They live in one directory rather than by topic, so that their provenance and
their licence stay together. **Every one of the sixty-two, with a picture:
[designs/lartsch-effects/README.md](designs/lartsch-effects/README.md).**

| | |
|---|---|
| Designs | 62, each 120 frames, 5280×11 |
| Worn | 52 flat, 10 on end |
| Licence | MIT, [`designs/lartsch-effects/LICENSE.txt`](designs/lartsch-effects/LICENSE.txt) |

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/lartsch-effects/plasma.gif:
```

## Which file for which badge

Several designs come in more than one length because not every badge plays a
long one. During our testing:

| Firmware on the badge | Longest animation it played completely |
|---|---|
| Original firmware, older build | 88 frames |
| Original firmware, newer build | 42 frames |
| [badgemagic-firmware](https://github.com/fossasia/badgemagic-firmware) | the longest we tried |

On the newer original build a longer animation restarts early, so the loop
jumps. Pick a file of 42 frames or fewer there.

`-w 48` is the frame spacing of the original firmware. Leave it out for
badgemagic-firmware, which steps 44.

## Adding one

`tools/strip.py` writes the badge-ready PNG from a 44×11 GIF, which is the
one step a design cannot be without:

```bash
python3 tools/strip.py designs/your-topic/your-design.gif
```

Then `tools/make-previews.sh` draws the picture for this page — add the
design to the list at the top of that script first. See
[Contributing](README.md#contributing) for the rest.
