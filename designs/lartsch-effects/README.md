# Procedural effects

Sixty-two animations by [Lartsch](https://github.com/Lartsch), drawn by the
effect engine in
[Lartsch/badgemagic-animations](https://github.com/Lartsch/badgemagic-animations)
and stored here the way this repository stores a design. Demoscene classics,
retro simulations, meters and scopes, cartoon gags, and ten upright pieces for
a badge worn on its end.

## Credit and licence

The animations and the engine that draws them are Lartsch's work, published
under the MIT licence. The licence is in [`LICENSE.txt`](LICENSE.txt) beside
these files and covers everything in this directory; the rest of the
repository is Apache-2.0.

Their project has since been folded into a fork of the BadgeMagic app, at
[Lartsch/badgemagic-app](https://github.com/Lartsch/badgemagic-app), where the
animations are improved further. Go there for the engine itself: this
directory is a snapshot of what it drew, not a copy of the tool.

## How they got here

Their engine writes the strip the original firmware wants, which steps 48
pixels per frame and leaves the last four dark. `tools/fromstrip.py` reads
that strip and writes the pair this repository keeps:

```bash
python3 tools/fromstrip.py path/to/badgemagic-animations/previews/png/plasma.png \
    --pitch 48 --out designs/lartsch-effects/plasma --fps 15
```

Nothing was redrawn. Every frame here is theirs, pixel for pixel, checked
against the strip it came from.

## The seven that are not here

Seven of their effects put *your* text on the badge — `sinescroll`, `marquee`, `typewriter`, `bounce`, `splitflap`, `sparkle`, `glitch`.
What their repository ships for those is whatever text the preview was made
with, which is no use as a design. Make your own with their tool:

```bash
venv/bin/python led_badge.py marquee --text "HELLO :rocket:" --gif --outdir out
```

Then bring the spritesheet back with `tools/fromstrip.py`, as above.

## Files

Each design is two files: `<name>.gif`, the animation at 44×11, and
`<name>.png`, the same frames side by side for the badge. Every one is **120
frames**, 5280×11 — just inside the badge's maximum of 123.

Fitting is not the same as playing whole. The original firmware gets through
88 frames on an older build and 42 on a newer one, where a longer loop jumps
back early rather than being refused; the open-source
[badgemagic-firmware](https://github.com/fossasia/badgemagic-firmware) played
the longest we tried. A piece here will therefore loop short on the original
firmware. See [Which file for which badge](../../DESIGNS.md#which-file-for-which-badge).

## Upload

```bash
./led-badge-11x44.py -m 5 -s 8 :designs/lartsch-effects/plasma.gif:
```

`-s 8` is the speed these were drawn for, and `-s 6` suits `life`. Add
`-w 48` for the original firmware. The ten upright designs are already stored
the way the badge wants them — wear the badge on its end to see them the right
way up.

## Landscape

52 designs, for a badge worn flat.

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/plasma.gif" width="330" alt="Multi-sine interference plasma"><br><code>plasma</code><br>Multi-sine interference plasma</td>
<td width="50%" align="center"><img src="../../previews/lartsch/fire.gif" width="330" alt="Licking flame tongues with rising ember sparks"><br><code>fire</code><br>Licking flame tongues with rising ember sparks</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/matrix.gif" width="330" alt="Periodic digital rain with shimmering trails"><br><code>matrix</code><br>Periodic digital rain with shimmering trails</td>
<td width="50%" align="center"><img src="../../previews/lartsch/starfield.gif" width="330" alt="Center-emergence starfield: non-touching runs radiating from one pixel, 1px wide growing to 2px at the rim"><br><code>starfield</code><br>Center-emergence starfield: non-touching runs radiating from one pixel, 1px wide growing to 2px at the rim</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/starfield2.gif" width="330" alt="ALT starfield: center-origin polar rays off one emitter pixel, ramped depth speed"><br><code>starfield2</code><br>ALT starfield: center-origin polar rays off one emitter pixel, ramped depth speed</td>
<td width="50%" align="center"><img src="../../previews/lartsch/warp.gif" width="330" alt="Hyperspace vector speed-lines from vanishing point"><br><code>warp</code><br>Hyperspace vector speed-lines from vanishing point</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/tunnel.gif" width="330" alt="90s demoscene XOR checkerboard wormhole"><br><code>tunnel</code><br>90s demoscene XOR checkerboard wormhole</td>
<td width="50%" align="center"><img src="../../previews/lartsch/raypulse.gif" width="330" alt="Warp dashes streaming outward along 8 converging rays"><br><code>raypulse</code><br>Warp dashes streaming outward along 8 converging rays</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/flythrough.gif" width="330" alt="Rings sweep outward past you, eating the corridor walls behind them"><br><code>flythrough</code><br>Rings sweep outward past you, eating the corridor walls behind them</td>
<td width="50%" align="center"><img src="../../previews/lartsch/flythrough2.gif" width="330" alt="gate-seated tunnel: hairline depth rings marching out of a portal"><br><code>flythrough2</code><br>gate-seated tunnel: hairline depth rings marching out of a portal</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/twister.gif" width="330" alt="Amiga 3D horizontal rotating twister bar"><br><code>twister</code><br>Amiga 3D horizontal rotating twister bar</td>
<td width="50%" align="center"><img src="../../previews/lartsch/dna.gif" width="330" alt="3D rotating double helix with base rungs"><br><code>dna</code><br>3D rotating double helix with base rungs</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/wave.gif" width="330" alt="Rolling surf: early-rising swells that roll out and break into fizz"><br><code>wave</code><br>Rolling surf: early-rising swells that roll out and break into fizz</td>
<td width="50%" align="center"><img src="../../previews/lartsch/wavecurl.gif" width="330" alt="Breaking swell rises, curls and splashes a static shoreline"><br><code>wavecurl</code><br>Breaking swell rises, curls and splashes a static shoreline</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/oscilloscope.gif" width="330" alt="AM/FM synthesizer waveform with harmonic overtones"><br><code>oscilloscope</code><br>AM/FM synthesizer waveform with harmonic overtones</td>
<td width="50%" align="center"><img src="../../previews/lartsch/heartbeat.gif" width="330" alt="Hospital ICU ECG cardiac monitor with pulsing heart"><br><code>heartbeat</code><br>Hospital ICU ECG cardiac monitor with pulsing heart</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/pulse.gif" width="330" alt="Pulsating centered heart sending ripples to all four edges"><br><code>pulse</code><br>Pulsating centered heart sending ripples to all four edges</td>
<td width="50%" align="center"><img src="../../previews/lartsch/pulse2.gif" width="330" alt="TEMP pulse variant: same ripple physics, improved heart seed"><br><code>pulse2</code><br>TEMP pulse variant: same ripple physics, improved heart seed</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/lissajous.gif" width="330" alt="Parametric Lissajous knot with phosphor trail"><br><code>lissajous</code><br>Parametric Lissajous knot with phosphor trail</td>
<td width="50%" align="center"><img src="../../previews/lartsch/metaballs.gif" width="330" alt="Liquid organic merging metaball blobs"><br><code>metaballs</code><br>Liquid organic merging metaball blobs</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/cylon.gif" width="330" alt="Battlestar / K.I.T.T. sweeping scanner eye"><br><code>cylon</code><br>Battlestar / K.I.T.T. sweeping scanner eye</td>
<td width="50%" align="center"><img src="../../previews/lartsch/rasterbars.gif" width="330" alt="C64/Amiga overlapping copper raster bars"><br><code>rasterbars</code><br>C64/Amiga overlapping copper raster bars</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/equalizer.gif" width="330" alt="22-band spectrum meter with song-style beat ballistics"><br><code>equalizer</code><br>22-band spectrum meter with song-style beat ballistics</td>
<td width="50%" align="center"><img src="../../previews/lartsch/subwoofer.gif" width="330" alt="Dense dot mosaic pulsing in dots only: every kick bursts a 1px-gap wave outward from the centre"><br><code>subwoofer</code><br>Dense dot mosaic pulsing in dots only: every kick bursts a 1px-gap wave outward from the centre</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/radar.gif" width="330" alt="Rotating sonar sweep illuminating target blips"><br><code>radar</code><br>Rotating sonar sweep illuminating target blips</td>
<td width="50%" align="center"><img src="../../previews/lartsch/signal.gif" width="330" alt="Slim radio tower transmitting expanding wave arcs"><br><code>signal</code><br>Slim radio tower transmitting expanding wave arcs</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/newton.gif" width="330" alt="5-ball Newton's Cradle pendulum physics"><br><code>newton</code><br>5-ball Newton's Cradle pendulum physics</td>
<td width="50%" align="center"><img src="../../previews/lartsch/raindrops.gif" width="330" alt="Sparse, gentle concentric water ripples"><br><code>raindrops</code><br>Sparse, gentle concentric water ripples</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/rain.gif" width="330" alt="Side-view storm: ordered 1px drop curtains, drifting clouds, splash sparkles, lightning"><br><code>rain</code><br>Side-view storm: ordered 1px drop curtains, drifting clouds, splash sparkles, lightning</td>
<td width="50%" align="center"><img src="../../previews/lartsch/fireworks.gif" width="330" alt="Staggered rocket launches & radial starbursts"><br><code>fireworks</code><br>Staggered rocket launches & radial starbursts</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/nyan-cat.gif" width="330" alt="Nyan cat: 13-frame embedded pixel-art loop, bobbing cat on a wiggling trail"><br><code>nyan-cat</code><br>Nyan cat: 13-frame embedded pixel-art loop, bobbing cat on a wiggling trail</td>
<td width="50%" align="center"><img src="../../previews/lartsch/pacman.gif" width="330" alt="Arcade Pac-Man eating dots & chasing ghost"><br><code>pacman</code><br>Arcade Pac-Man eating dots & chasing ghost</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/breakout.gif" width="330" alt="Autonomous Atari Breakout with brick destruction"><br><code>breakout</code><br>Autonomous Atari Breakout with brick destruction</td>
<td width="50%" align="center"><img src="../../previews/lartsch/pong.gif" width="330" alt="Autonomous retro Pong rally with AI paddles"><br><code>pong</code><br>Autonomous retro Pong rally with AI paddles</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/snake.gif" width="330" alt="Self-playing AI Snake hunting food pellets"><br><code>snake</code><br>Self-playing AI Snake hunting food pellets</td>
<td width="50%" align="center"><img src="../../previews/lartsch/invaders.gif" width="330" alt="Space Invaders formation & bottom laser defense"><br><code>invaders</code><br>Space Invaders formation & bottom laser defense</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/life.gif" width="330" alt="Conway's Game of Life with glider injection"><br><code>life</code><br>Conway's Game of Life with glider injection</td>
<td width="50%" align="center"><img src="../../previews/lartsch/boids.gif" width="330" alt="Toroidal flocking boids with motion trails"><br><code>boids</code><br>Toroidal flocking boids with motion trails</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/gum.gif" width="330" alt="A face blows a gum bubble until it bursts"><br><code>gum</code><br>A face blows a gum bubble until it bursts</td>
<td width="50%" align="center"><img src="../../previews/lartsch/boing.gif" width="330" alt="Slapstick squash-and-stretch ball slamming side to side"><br><code>boing</code><br>Slapstick squash-and-stretch ball slamming side to side</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/splat.gif" width="330" alt="A fly rattles the wall, SPLAT, then its legs wiggle"><br><code>splat</code><br>A fly rattles the wall, SPLAT, then its legs wiggle</td>
<td width="50%" align="center"><img src="../../previews/lartsch/moody.gif" width="330" alt="Cartoon face cycling smiles, frowns, surprise and goof"><br><code>moody</code><br>Cartoon face cycling smiles, frowns, surprise and goof</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/coffee.gif" width="330" alt="Coffee break: googly mug steams, caffeinated vibration, contented sip"><br><code>coffee</code><br>Coffee break: googly mug steams, caffeinated vibration, contented sip</td>
<td width="50%" align="center"><img src="../../previews/lartsch/drive.gif" width="330" alt="Night drive: a car cruises rolling hills past swaying street lamps"><br><code>drive</code><br>Night drive: a car cruises rolling hills past swaying street lamps</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/ufo.gif" width="330" alt="A saucer slides in, beams up a cow and exits stage right"><br><code>ufo</code><br>A saucer slides in, beams up a cow and exits stage right</td>
<td width="50%" align="center"><img src="../../previews/lartsch/jelly.gif" width="330" alt="Jellyfish drifting on a current, wrapping both panel edges"><br><code>jelly</code><br>Jellyfish drifting on a current, wrapping both panel edges</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/cat-mouse.gif" width="330" alt="Cartoon gag: a cat bolts after a mouse and trots back to nap"><br><code>cat-mouse</code><br>Cartoon gag: a cat bolts after a mouse and trots back to nap</td>
<td width="50%" align="center"><img src="../../previews/lartsch/tank.gif" width="330" alt="Tank hunts a man on a one-row floor: duck, hit, rise, two shells"><br><code>tank</code><br>Tank hunts a man on a one-row floor: duck, hit, rise, two shells</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/moon.gif" width="330" alt="Moonrise over a one-row floor; a wolf howls while the moon is high"><br><code>moon</code><br>Moonrise over a one-row floor; a wolf howls while the moon is high</td>
<td width="50%" align="center"><img src="../../previews/lartsch/peekaboo.gif" width="330" alt="Cute robot peeks in from all four edges and says hi"><br><code>peekaboo</code><br>Cute robot peeks in from all four edges and says hi</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/wipers.gif" width="330" alt="Windshield wipers sweep arcs across rain-dotted glass"><br><code>wipers</code><br>Windshield wipers sweep arcs across rain-dotted glass</td>
<td width="50%" align="center"><img src="../../previews/lartsch/live.gif" width="330" alt="REC: blinking recording dot on the left, static LIVE banner"><br><code>live</code><br>REC: blinking recording dot on the left, static LIVE banner</td>
</tr>
</table>

## Portrait

10 designs, for a badge worn on its end. They are shown here as the panel
lights them; turn your head, or the badge.

<table>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/pulse-portrait.gif" width="330" alt="Portrait pulse: heart-balloons' heart low on the strip, pulse's ripples climbing to the top"><br><code>pulse-portrait</code><br>Portrait pulse: heart-balloons' heart low on the strip, pulse's ripples climbing to the top</td>
<td width="50%" align="center"><img src="../../previews/lartsch/heart-balloons.gif" width="330" alt="Portrait: a big 3-stage heartbeat releases static heart balloons upward"><br><code>heart-balloons</code><br>Portrait: a big 3-stage heartbeat releases static heart balloons upward</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/palm.gif" width="330" alt="Sun over a swaying palm; bird crossing, a coconut dropping, still sand"><br><code>palm</code><br>Sun over a swaying palm; bird crossing, a coconut dropping, still sand</td>
<td width="50%" align="center"><img src="../../previews/lartsch/rocket.gif" width="330" alt="Portrait liftoff: a ship ignites on the pad and climbs out of frame"><br><code>rocket</code><br>Portrait liftoff: a ship ignites on the pad and climbs out of frame</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/fireworks-portrait.gif" width="330" alt="Portrait: rockets climb a tall night sky and bloom over a skyline"><br><code>fireworks-portrait</code><br>Portrait: rockets climb a tall night sky and bloom over a skyline</td>
<td width="50%" align="center"><img src="../../previews/lartsch/satellite.gif" width="330" alt="Portrait: a satellite glides down the sky past a swirl of shooting stars"><br><code>satellite</code><br>Portrait: a satellite glides down the sky past a swirl of shooting stars</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/beam.gif" width="330" alt="Portrait: a hovering saucer beams up a stick figure and pockets it"><br><code>beam</code><br>Portrait: a hovering saucer beams up a stick figure and pockets it</td>
<td width="50%" align="center"><img src="../../previews/lartsch/diver.gif" width="330" alt="Portrait: a diver holds depth; bubbles race to the surface"><br><code>diver</code><br>Portrait: a diver holds depth; bubbles race to the surface</td>
</tr>
<tr>
<td width="50%" align="center"><img src="../../previews/lartsch/periscope.gif" width="330" alt="Portrait: a submarine scope rises, scans and retracts"><br><code>periscope</code><br>Portrait: a submarine scope rises, scans and retracts</td>
<td width="50%" align="center"><img src="../../previews/lartsch/fishing.gif" width="330" alt="Portrait: the line drops, a fish nibbles exactly once, then leaves"><br><code>fishing</code><br>Portrait: the line drops, a fish nibbles exactly once, then leaves</td>
</tr>
</table>
