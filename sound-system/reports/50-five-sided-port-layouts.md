# 50 — Five-sided corner sub base: port layouts by geometry ("can it be two ports instead of one?")

Date: 2026-12-11. Author: Claude (one analyst in the follow-up 8 pass; not yet reviewed by a second party).
Scripts and raw output: `scripts/followup8/layouts/` (`geom.py`, `control.py`, `layouts.py`, `results/`).
**Nothing here is measured.** Labels: [DS] datasheet, [M] modelled/computed here, [R] recorded earlier in
this study, [G] guess.

## Verdict

1. **Yes, it can be two ports — but two ports do not solve the problem; moving the port does.** The best
   layout found is **one port per half whose mouth is on the short end face and which runs straight back
   along the wall-side panel** (layout 5a). It keeps the old port area (0.107 m²), needs 0.67 m of length,
   leaves **294 L** of air and gives **about 16.8 m/s** peak air speed at 90 V — the same as the rectangular
   box (16.6–17.3 m/s [R]). It is also the easiest to build: **one flat partition**, no shelf, no bend.
   Because the base is two mirror halves, the finished corner base then has **two ports, one at each end
   of the 1.41 m front, next to each wall**.
2. **If two ports per half are wanted**, put one mid-height shelf in that same channel (layout 5b:
   2 × 118 × 451 mm). It costs 1–2 L, braces the partition, and makes the sealed-mode plugs half the size.
   Acoustically it behaves as the same single port.
3. **Every layout with the port mouth on the front face next to the driver is worse** by 15–45 % in air
   speed, because the 547 mm driver frame on a 705 mm face leaves only a 106 mm strip beside it or a 163 mm
   band under it, and the slanted wall-side panel limits how long the port can be. Best of these: a
   full-height 106 mm slot against the dividing wall (layout 8a), 19.2 m/s, 315 L. The best genuine
   "one below + one above the driver" pair (layout 2) reaches only 0.090 m² and 20.9 m/s.
4. **Negative results** (details in the table): two ports of different lengths act as one port and the
   short one runs fastest (24 m/s); cutting the inner end on the slant concentrates the flow at the short
   side (21–30 m/s); folded and hairpin ports are too long and eat 105–125 L; a straight slot at the outer
   end of the baffle has only 0.25 m of depth (32 m/s); round tubes do not work (four 150 mm tubes: 27 m/s;
   six: need 0.97 m each); a bigger port for lower air speed is not available — above about 0.12 m² no
   length tunes this box to 34 Hz at all, because the port eats the air volume faster than it lowers the
   tuning.
5. **Main uncertainty**: the real length for 34 Hz is known to about ±10 % (the mouth sits against the room
   wall and the floor, and the slot is 8:1 tall). Build the last ~150 mm of the partition as a screwed-on
   piece and set it after an impedance sweep on the first box.

## Ranked table (one half; all [M] unless marked)

Speed = peak, 90 Vrms sine at the worst frequency (just below 34 Hz), scaled from the recorded simulator
value. "Clear" = distance from the port's inner mouth edge to the nearest panel. "Drv" = smallest gap between
a port panel and the driver cut-out/frame/motor. Build: 1 easy … 5 hard.

| # | Layout (brief's number) | Mouth | Ports, w × h mm | Area m² | Length m | Box volume used L | Net air L | Speed m/s | Clear mm | Drv mm | Fits | Build |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **5a** end-face mouth, full-height channel along the wall-side panel | end face | 1 × 116 × 921 | 0.107 | 0.67 | 82 | 294 | **16.8** | 282 | 67 | yes | 1 |
| 2 | **5b** two ports: 5a split by a mid-height shelf | end face | 2 × 118 × 451 | 0.107 | 0.67 (0.81 upper bound) | 84 | 293 | **16.8** | 279 | 65 | yes | 2 |
| 3 | **11a** front-face mouth at the outer end, 45° bend, then along the wall-side panel | front | 1 × 116 × 921 | 0.107 | 0.71 | 95 | 282 | 16.3 | 284 | 30 | yes | 3 |
| 4 | **8a** full-height slot at the dividing wall, driver moved 69 mm outward | front | 1 × 106 × 921 | 0.098 | 0.54 | 62 | 315 | 19.2 | 239 | 26 | yes | 2 |
| 5 | **2** two ports, below + above the driver, at the dividing wall (driver at outer end) | front | 2 × 170 × 265 | 0.090 | 0.56 | 59 | 318 | 20.9 | 184 | 25 | yes | 3 |
| 6 | **1** narrow tall floor port at the dividing wall (largest that fits; driver raised and moved out) | front | 1 × 225 × 390 | 0.088 | 0.44 | 43 | 334 | 22.2 | 231 | 30 | yes | 2 |
| 7 | 2 as above, driver centred | front | 2 × 245 × 170 | 0.083 | 0.49 | 48 | 329 | 23.2 | 182 | 28 | yes | 3 |
| 8 | **3** two floor ports side by side, different lengths | front | 2 × 150 × 291 | 0.087 | 0.63 / 0.46 | 56 | 320 | 24.3 (short one; long one 19.2) | 150 | 79 | yes | 3 |
| 9 | **4** floor slot 300 wide, inner end cut on the slant | front | 1 × 300 × 345 | 0.104 | 0.78 → 0.48 | 71 | 305 | 21.1 at the short side (mean 17.7) | 150 | 25 | marginal | 3 |
| 10 | **10d** 2 × 237 mm round tubes (DN250 pipe) | front | 2 × ø237 | 0.088 | 0.53 | 52 | 325 | 21.7 | 149 | 50 | marginal | 1 |
| 11 | 4 floor slot 450 wide, slant cut, 150 mm gap | front | 1 × 450 × 214 | 0.096 | 0.78 → 0.33 | 59 | 318 | 26.5 at the short side | 150 | 156 | marginal | 3 |
| 12 | **10b** 4 × 152 mm round tubes (DN150) | front | 4 × ø152 | 0.073 | 0.44 | 35 | 341 | 27.3 | 274 | 42 | fits, too fast | 1 |
| 13 | 4 floor slot 450 wide, slant cut, 200 mm gap | front | 1 × 450 × 198 | 0.089 | 0.70 → 0.26 | 48 | 329 | 30.4 at the short side | 200 | 172 | fits, too fast | 3 |
| 14 | 10a 2 × 152 mm round tubes | front | 2 × ø152 | 0.036 | 0.14 | 6 | 371 | 58 | 484 | 117 | fits, far too fast | 1 |
| 15 | 10c 6 × 152 mm round tubes | front | 6 × ø152 | 0.109 | 0.97 | 117 | 259 | 15.1 | −227 | 42 | **no** (through the wall-side panel) | 1 |
| 16 | 1b wide floor port with the old area, driver raised | front | 1 × 310 × 345 | 0.107 | 0.66 | 78 | 299 | 16.9 | 16 | 25 | **no** (16 mm from the panel) | 2 |
| 17 | 2b two ports below + above with the old total area | front | 2 × 300 × 175 | 0.105 | 0.77 | 94 | 282 | 16.6 | −58 | 27 | **no** | 3 |
| 18 | 11b two ports: front slot at the dividing wall + end-face channel | both | 2 × 58 × 921 | 0.107 | 0.93 | 130 | 247 | 14.9 | 2 | 4 | **no** | 3 |
| 19 | **6** folded (L) port: floor duct + riser up the wall-side panel | front | 1 × 310 × 345 | 0.107 | ≥ 0.93 | 107 | 269 | — | — | 25 | **no** (tunes 31 Hz at 269 L; fixing it leaves less) | 4 |
| 20 | **7** duct along the dividing wall, hairpin in the sharp corner | front | 1 × 106 × 921 | 0.098 | ≥ 1.11 | 125 | 252 | — | — | 25 | **no** (tunes 29 Hz) | 4 |
| 21 | 10e 3 × 190 mm round tubes (DN200) | front | 3 × ø190 | 0.085 | 0.54 | 50 | 326 | 22.6 | 179 | −8 | **no** (hits the driver) | 1 |
| 22 | **8b** full-height slot at the outer end of the baffle, straight | front | 1 × 68 × 921 | 0.063 | 0.25 | 20 | 357 | 32.4 | 100 | 46 | **no** (only 0.39 m deep there) | 2 |

Layout 9 (moving the driver) is not a port; it is what makes rows 4–6 possible. The driver centre can move
only ±60 mm sideways (297–421 mm from the dividing wall; centred = 352) and 297–660 mm in height
(centred = 478). Centred, the band under the driver is 163 mm high; with the driver at the top it is
345 mm. With the driver at the outer end the strip at the dividing wall is 106 mm wide; with the driver at
the dividing-wall end the strip at the outer end is 122 mm.

Speed classes used: ≤ 17.3 m/s "as the rectangular design"; 17.3–20 "a little worse"; 20–25 "worse, likely
audible on sustained bass sine tones at full drive"; > 25 "chuffing". Basis: the common design rule of
keeping port air under about 5 % of the speed of sound (≈ 17 m/s) and the ≈ 30 m/s upper limit quoted for
ports flared at both ends (secondary sources: [diyAudio thread "Port air velocity"](https://www.diyaudio.com/community/threads/port-air-velocity.84354),
[audiojudgement.com](https://audiojudgement.com/port-air-velocity-calculator-using-winisd/)). The 5 % rule is
usually attributed to R. Small (JAES 1973) and the flare work to Salvatti, Devantier and Button, "Maximizing
Performance from Loudspeaker Ports" (JAES 2002) — both cited from memory, primary papers not re-read. Our
ports are plain plywood slots without flares, so the conservative end applies; a 10–15 mm round-over on
every mouth edge is cheap and helps.

**The trade that sets the limit** (end-face channel, full height, width varied) [M]:

| Channel width mm | Area m² | Length m | Net air L | Speed m/s |
|---|---|---|---|---|
| 100 | 0.092 | 0.48 | 324 | 20.8 |
| 110 | 0.101 | 0.59 | 307 | 18.2 |
| **115** | **0.106** | **0.65** | **297** | **17.0** |
| 120 | 0.111 | 0.73 | 284 | 15.8 |
| 125 | 0.115 | 0.83 | 267 | 14.6 |
| 130 | 0.120 | 1.00 | 240 | 13.1 (clearance fails) |
| ≥ 135 | ≥ 0.124 | none | — | no length tunes 34 Hz |

Each extra 5 mm of width costs 10–17 L of air. 115–116 mm is the point that holds both the 300 L and the
17 m/s of the rectangular design; 110 mm is the choice if exactly 300+ L matters more than 1 m/s.

## The box (geometry model, `geom.py`)

Frames: `t` = distance along the front face from the dividing wall; `d` = depth behind the outer front
face; room frame `x` along the wall, corner at 0.

- Outer outline as given by the owner; 18 mm birch ply; **baffle and top doubled to 36 mm** (assumption
  carried over from the audited rectangular box, `cabinet.py`); bottom 18 mm. Internal height 921 mm.
- Inner outline (t, d) mm: (18, 36) → (716, 36) → (843, 163) → (18, 988). Inner side lengths: baffle 698,
  end face 180, wall-side panel 1167, dividing wall 952.
- Volumes [M]: outer 492.9 L; **gross internal 402.6 L** (the lead's hand figure was ~402); driver 16 L [DS];
  bracing allowance 2.5 % = 10.1 L [G, same rule as the rectangular box]; **376.5 L left for air plus port**.
  A single 18 mm baffle would add 11 L (414.0 L gross) — not assumed.
- Driver, B&C 21SW152-4, from the manufacturer's product page (fetched 2026-12-11) [DS]: overall diameter
  **547 mm** (the study had been using 553), bolt circle 527 mm, baffle cut-out **508 mm**, depth 261 mm,
  flange and gasket 16 mm (so 245 mm behind the outer baffle face), volume occupied 16 L (the study had
  used 17 [G]), 18.5 kg (the study had used 16 kg [G]), voice coil 153 mm. **Magnet/motor diameter is not on
  the page: 250 mm is my guess** [G]; the top layouts keep working with 300 mm (5a would have 49 mm instead
  of 67 mm).
- Depth available on the driver axis: 679 mm outer when centred. Frame to end-face panel: 77 mm centred,
  28 mm with the driver at the outer limit.

## Sketches of the best four (mm; not to scale)

### 5a — end-face mouth, channel along the wall-side panel (rank 1). Plan, room frame.

```
 y
 ^            dividing wall (to the mirror half)
 |          .
 |        .      \  front face 705, 36 mm baffle
 |      .          \        driver centred: 352 from the dividing wall,
 |    .     corner   \  (O)   478 above the outer bottom; cut-out 508
 |  .       pocket     \           motor to partition: 67
 |.     <--382-->        \
 |   inner mouth          \________ 231 end face
 |      |=====================|    <- partition 18 thick, 651 long, 921 high   y = 134..152
 |      |    PORT 116 wide    >>>> MOUTH 116 x 921 on the end face             y = 18..134
 +------+---------------------+--> x     wall-side panel 18 (against the room wall)   y = 0..18
 0     559                  1228
         <--- port 669 --->
```
Elevation of the end face (seen from along the wall): opening 116 wide × 921 high, starting 18 mm above the
outer bottom and 18 mm from the room wall; 46 mm of end face remains beside it, plus the 36 mm top.

### 5b — the same channel as two ports (rank 2). Elevation of the end face.

```
   room wall |18|<-118->|18|      top 36
             |  +-------+  |   _
             |  | port  |  |   451
             |  +-------+  |   _
             |  |=shelf=|  |   18   (runs the full 651 length; braces the partition)
             |  +-------+  |   _
             |  | port  |  |   451
             |  +-------+  |   _
                               bottom 18
```
Plan as 5a. Length 0.67 m if the two adjacent mouths act as one opening (expected), 0.81 m if they acted
as fully separate ports (upper bound) — start at 0.75 m and trim.

### 11a — mouth on the front face at the outer end, 45° bend (rank 3). Plan, baffle frame.

```
        d (into the box)
        ^
   988  |\
        | \   wall-side panel (inner line t + d = 1006)
        |  \\
        |   \\   channel 116 wide, partition 18
        |    \\        inner mouth ~665 from the end face, as in 5a
        |     \\
        |      \\ <- 45 deg turn at d ~ 245-270
   245  |  [M]  ||\
        | motor ||P \     end face (closed)
    36  |_(====)||__|/
     0  +---------------+--> t
        18   297  582 600 716
             driver   ^partition front leg (207 long)
             (moved 56 towards the dividing wall; cut-out edge at 551 -> 30 clear)
        MOUTH: t = 600..716 (116 wide) x 921 high, facing the room like the driver
```
Same air speed as 5a, mouth not against the room wall, but a bend (±5 % length), two partition pieces with
angled cuts, 12 L less air, and only 30 mm between the partition and the driver frame.

### 8a — full-height slot at the dividing wall (rank 4). Front elevation and plan.

```
 front elevation (outer face 705 x 975)            plan (baffle frame)
 +--+------------------------------+  top 36          d
 |  |                              |                  ^
 |S |          _______             |             540  |  |      inner mouth; 239 to the wall-side panel
 |L |        /         \           |                  |P |
 |O |       |  driver   |          |                  |O |  [motor]
 |T |       |  547 OD   |          |                  |R |
 |  |        \ _______ /           |              36  |T_|__(=========)__
 |  |                              |                  +--+---------------+--> t
 +--+------------------------------+  bottom 18      18 124 142   421.5   705
 18 124                        695 705               slot 106, partition 18 x 504 x 921
   <106>   driver centre 421.5 from the dividing wall; flange 10 from the outer edge;
           cut-out 25.5 from the partition; frame 28 from the end-face panel
```
With the two halves together the two slots sit side by side in the middle of the 1.41 m front
(106 + 36 + 106). 19.2 m/s at 315 L; 18.6 m/s if 15 L of the spare volume is filled to bring it to 300 L.

## Method

1. Geometry: polygon model of the half, inner outline by offsetting each panel; driver keep-out = the
   508 mm cut-out circle plus 25 mm in the baffle plane, and a plan silhouette of basket and motor
   (taper is a guess) against internal partitions.
2. Port length: classic Helmholtz resonator, fb = c/2π · √(A / (V · (L + ΔL))), end correction
   ΔL = 1.45 × √(A/π) per port — the value that reproduces the recorded design (control below). The net
   air volume V is what is left after the port air and the port's own plywood are removed, so length and
   volume are solved together (1 mm scan).
3. Air speed: recorded simulator peak 17.0 m/s (range 16.6–17.3) × 0.1068 / area × (V/300 L)^0.67; the
   volume exponent is the slope of the lumped model. For unequal ports the flow divides in proportion to
   area / effective length (parallel acoustic masses); the slanted slot uses the same idea strip by strip
   (crude: real flow evens out somewhat).
4. Fit rule: the inner mouth edge must be at least **max(100 mm, the smaller side of the port
   cross-section)** from the nearest panel = "yes"; at least 100 mm = "marginal"; otherwise "no". Driver
   rule: ≥ 25 mm.
5. One variable at a time: the box, drive, tuning target and end-correction rule are fixed; only the port
   layout changes between rows.

Jargon: *tuning (Fb)* = the frequency at which the air in the port and the air in the box resonate;
*end correction* = the extra air just outside each end of a port that moves with it and makes the port act
longer than it is; *chuffing* = wind noise from turbulent air in a port.

## Control check (done before any new result)

| Quantity for the rectangular box (300 L, 34 Hz, 0.1068 m²) | Recorded | My tooling |
|---|---|---|
| Port length | 0.650–0.651 m [R, reports 13/14] | **0.650 m** (tuning back-check 34.01 Hz) |
| Peak port air speed, 90 V, 24 Hz high-pass | 16.6–17.3 m/s (simulator) [R] | **20.2 m/s at 33.2 Hz** (my copy of the lumped model) |

The length reproduces. The speed does not reproduce in absolute terms: my lumped model reads 19 % high,
which is the same gap report 13 recorded between its lumped pre-sizing and the simulator ("needed about
18 % less area") and inside the ±30 % the README assigns to port speeds. I therefore did **not** use my
lumped speeds; every speed above is the recorded simulator value scaled by area. The ranking does not
depend on which absolute value is right. With the 27 Hz high-pass the README now specifies, the lumped
model gives 19.2 instead of 20.2 m/s (−5 %).

## Limits and open points

- **Not simulated.** These are geometry and a one-line resonator formula. Tuning ±1.5–2 Hz (length ±10 %)
  until the simulator or an impedance sweep says otherwise. Speeds: ±2 % relative to the rectangular
  design, ±20–30 % absolute.
- **5a/5b mouth sits against the room wall and the floor.** That lengthens the outside end correction, so
  the tuning may land 1–2 Hz low at the stated length (same caveat report 14 gave for the floor slot) —
  the fix is a shorter partition, which is why its end should be adjustable. Air at ~17 m/s runs along the
  wall surface for the first few hundred mm: if that wall is fabric over rockwool it may flutter or hiss
  [G]. Nothing may stand within about 0.3 m of the end face along the wall [G]. If either is a problem,
  11a is the fallback.
- **Tall narrow slots.** 116 × 921 is 8:1; its hydraulic diameter (4 × area / perimeter) is 0.21 m against
  0.27 m for the old 604 × 177 slot, so friction losses at high level are somewhat higher (guess: a few
  tenths of a dB more port compression). Not modelled.
- **Driver motor diameter and basket shape are guesses**; the 67 mm (5a) and 30 mm (11a) clearances
  depend on them. Check against a real driver or the manufacturer's drawing before cutting.
- **Driver position** is centred in 5a/5b. Earlier work (Addendum, item 5) noted a high driver helps
  listeners lying on the floor; 5a leaves the driver free to move 297–660 mm in height without touching
  the port.
- **No grille:** a 116 mm wide floor-to-top slot beside the wall is hand- and bottle-sized. A few
  vertical bars cost nothing acoustically.
- **Sealed "ambient" mode plug** (Addendum, item 3): one 116 × 921 bung, or two 118 × 451 with 5b; plugged
  volume ≈ 294 + 71 = 365 L (was ≈ 370 L).
- **Net volume 294 L vs 300 L:** worth under 0.2 dB by the study's own 300-vs-350 L result (0.3–0.8 dB for
  50 L). A 110 mm channel gives 307 L at 18.2 m/s if preferred.
- Port pipe resonance (the port's own first standing wave): 256 Hz for 5a, 315 Hz for 8a — above the
  sub's 100–120 Hz band, like the old 264 Hz.
- Door: no layout changes the outside (0.73 × 1.23 × 0.975 m); the driver stays front-mounted in all.
- Not examined: the internal standing waves of the half with the partition in place; interaction of the
  two halves' ports; how the end-face mouths 1.2 m from the corner affect in-room response (at 34 Hz they
  are well under a tenth of a wavelength from the drivers, so no effect is expected).

## Files

- `scripts/followup8/layouts/geom.py` — outline, volumes, driver data and limits (`results/geometry.txt`)
- `scripts/followup8/layouts/control.py` — control check (`results/control.txt`)
- `scripts/followup8/layouts/layouts.py` — enumeration (`results/layouts.txt`, `results/run_stdout.txt`,
  **`results/candidates.json`** = the candidate list with name, mouth face, mouth w × h, lengths, area,
  fits, volume used, net air volume, speed, clearances)
- `scripts/followup8/layouts/portsize_copy_of_followup.py` — unmodified copy of the earlier lumped pre-sizer
