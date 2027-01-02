# BadgeMagic Art

Pixel art for the 44×11 LED name badges: 71 designs in 14 topics, each as a
source GIF and as a badge-ready PNG with its frames side by side.

**[Every design in one list →](DESIGNS.md)**

**[How to upload one, and how to make your own →](GUIDE.md)**

The pictures below are drawn from each design's own badge-ready PNG — the same
file the badge is sent — by `tools/make-previews.sh`, so a picture cannot show
something the badge would not. They are not photographs of a badge, and a loop
longer than 48 frames is cut short here.

## The designs

Each topic has its own directory under `designs/`, and its page there shows
every design in it with the frame counts, the upload command and the author.
For a flat list of all of them with the directory each is in, see
[DESIGNS.md](DESIGNS.md).

### Nyan Cat

[![Nyan Cat](previews/nyan-cat.gif)](designs/nyan-cat/)

The cat that started the repository, plain and with a rainbow trail.

3 designs: `nyan-cat`, `nyan-cat-bobbing`, `nyan-cat-rainbow`. → **[designs/nyan-cat/](designs/nyan-cat/)**

### Rain

[![Rain](previews/digital-rain.gif)](designs/rain/)

Digital rain: columns of drops running down the panel, looping without a jump.

2 designs: `digital-rain`, `digital-rain-shimmer`. → **[designs/rain/](designs/rain/)**

### Eyes

[![Eyes](previews/eyes.gif)](designs/eyes/)

A face for the badge: two big eyes that blink, and a smile.

1 design: `eyes`. → **[designs/eyes/](designs/eyes/)**

### Jellyfish

[![Jellyfish](previews/jellyfish.gif)](designs/jellyfish/)

Jellyfish pulsing as they swim, upright or for a badge worn sideways.

3 designs: `jellyfish`, `jellyfish-drifting`, `jellyfish-vertical`. → **[designs/jellyfish/](designs/jellyfish/)**

### Game of Life

[![Game of Life](previews/life-glider-gun.gif)](designs/game-of-life/)

Gliders, spaceships and a Gosper gun, each frame one generation of Conway's rules.

4 designs: `life-glider-gun`, `life-gliders`, `life-injected`, `life-spaceships`. → **[designs/game-of-life/](designs/game-of-life/)**

### Demoscene

[![Demoscene](previews/plasma.gif)](designs/demoscene/)

Plasma fields, wormholes, starfields and rotating bars.

14 designs: `plasma`, `cylon`, `dna`, `flythrough`, `flythrough-gate`, `lissajous`, `metaballs`, `rasterbars`, `raypulse`, `starfield`, `starfield-rays`, `tunnel`, `twister`, `warp`. → **[designs/demoscene/](designs/demoscene/)**

### Arcade

[![Arcade](previews/pacman.gif)](designs/arcade/)

Five arcade cabinets playing themselves.

5 designs: `pacman`, `breakout`, `invaders`, `pong`, `snake`. → **[designs/arcade/](designs/arcade/)**

### Cartoons

[![Cartoons](previews/cat-mouse.gif)](designs/cartoons/)

Small gags that play out over a few seconds and start again.

11 designs: `cat-mouse`, `boing`, `coffee`, `drive`, `gum`, `live`, `moody`, `peekaboo`, `splat`, `tank`, `wipers`. → **[designs/cartoons/](designs/cartoons/)**

### Meters and scopes

[![Meters and scopes](previews/equalizer.gif)](designs/meters/)

The badge as an instrument: waveforms, a spectrum meter, a sonar sweep.

6 designs: `equalizer`, `newton`, `oscilloscope`, `radar`, `signal`, `subwoofer`. → **[designs/meters/](designs/meters/)**

### Hearts

[![Hearts](previews/pulse.gif)](designs/hearts/)

Heartbeats, and the ripples they send out.

5 designs: `pulse`, `heart-balloons`, `heartbeat`, `pulse-alt`, `pulse-vertical`. → **[designs/hearts/](designs/hearts/)**

### Fire and water

[![Fire and water](previews/fire.gif)](designs/elements/)

Flame, rain and surf: the slow, shapeless things.

5 designs: `fire`, `raindrops`, `storm`, `wave`, `wave-curl`. → **[designs/elements/](designs/elements/)**

### Space

[![Space](previews/fireworks.gif)](designs/space/)

Liftoffs, saucers and things that explode overhead.

6 designs: `fireworks`, `beam`, `fireworks-vertical`, `rocket`, `satellite`, `ufo`. → **[designs/space/](designs/space/)**

### Underwater

[![Underwater](previews/diver.gif)](designs/underwater/)

A diver, a periscope and a fishing line, for a badge worn on its end.

3 designs: `diver`, `fishing`, `periscope`. → **[designs/underwater/](designs/underwater/)**

### Outdoors

[![Outdoors](previews/moon.gif)](designs/nature/)

A palm in the sun, a moonrise with a wolf, and a flock that never settles.

3 designs: `moon`, `boids`, `palm`. → **[designs/nature/](designs/nature/)**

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

Designs are welcome. [GUIDE.md](GUIDE.md) has the whole of it: the sizes, the
conversion, and what to put in the pull request. In short — draw 44×11 frames
white on black, save a GIF, run `python3 tools/strip.py` to make the
badge-ready PNG, put it in the topic it belongs to with a line in that topic's
README, and run `./tools/make-previews.sh` to draw its picture.

## License

See [LICENSE](LICENSE) file for details.

Some designs come from elsewhere and keep their own licence; the topic page
says so, and the licence sits beside them in `designs/`.

## Credits

Built for badge magic and other supported badges.
