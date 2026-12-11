# 51 — Five-sided corner sub: the port design ("can it be two ports instead of one?")

Date: 2026-12-11. Author: Claude (engineer "design", follow-up 8). Combines report 49 (acoustic envelope) and
report 50 (layouts). Scripts and raw output: `scripts/followup8/design/` (results in `results/`).
**Nothing here is measured.** Labels: [M] modelled here, [DS] datasheet (as fetched by report 50; not re-fetched),
[R] recorded earlier in this study, [G] guess. Not yet reviewed by a second party.

Jargon: *tuning* = the frequency at which the air in the port and the air in the box resonate together (the
study chose 34 Hz); *end correction* = the extra air just outside each end of a port that moves with it, so the
port acts longer than it is; *chuffing* = wind noise from a port; *dividing wall* = the panel on the diagonal
that the two mirror-image halves share; *end face* = the short 231 mm face next to the room wall;
*wall-side panel* = the 1.228 m panel that stands against the room wall.

## 1. Answer

**Can it be two ports? Yes. Should it be? Yes — two per half, stacked one above the other, and not on the
front.** The recommended port is a floor-to-top channel along the wall-side panel that opens on the short end
face, divided at mid height by one shelf into **two openings of 128 × 451.5 mm, each 490 mm long**. The shelf is
not decoration: without it the 18 mm panel between port and box is a 0.92 m unsupported span whose own
resonance falls at 35–80 Hz and which bows by 1–4 mm at full power (hand estimate, section 6). Acoustically
the two stacked openings behave as one port. The finished corner base (two halves) then has four openings, two
beside each side wall.

What the design gives, one half, true 90 Vrms, 27 Hz high-pass [M]:

- tuning **34.0 Hz** with both halves in the corner (expected range as built 33.7–35.0 Hz; trim after an
  impedance test — the port length is adjustable from 400 to 700 mm);
- net air **313 L** (target 300; the extra 13 L is worth +0.1 to +0.4 dB at 28–40 Hz);
- peak port air speed **16.2 m/s (lower opening) / 16.6 m/s (upper)** against 17.0 m/s for the rectangular
  design computed the same way — 2–4 % slower, i.e. no worse;
- response within **−0.1 / +0.4 dB** of the rectangular design from 25 to 120 Hz.

**Fallback** (if the end face beside the room wall cannot be used): two stacked 106 × 451.5 mm slots on the
front face against the dividing wall, 420 mm long, with the sharp rear corner closed off; 34 Hz, 288 L,
**18.7 / 19.2 m/s — about 13 % faster than the rectangular design**. That is the price of a front-face port
on this shape; no simple front-face layout avoids it.

**Three corrections to the two source reports** (details in section 5):

1. The lengths in report 50 (0.54–0.71 m) are on the study's old convention and are too long. Built as
   dimensioned there, layout 5a/5b would tune to about **30.5 Hz** and 8a to **29.9 Hz** [M], costing about
   2 dB at 37–40 Hz. Report 49 was right that the real port is shorter; my figure for the chosen geometry is
   490 mm.
2. Report 49's statement that ±20 L of box volume changes port air speed by under 1 % is wrong: it is about
   ±4 % (speed ∝ volume^0.6 at fixed tuning and area) [M]. Report 50's scaling was right. A bigger box runs
   the same port faster, so the spare volume freed by the shorter port is better spent on a wider port.
3. Report 50's fallback 11a cannot be built as drawn: its 116 mm mouth is drawn at 600–716 mm along a front
   face that is 705 mm long, and the end-face panel leaves only 80 mm clear there.

## 2. Table — every layout that fits, computed the same way

One half; true 90 Vrms at the terminals; 27 Hz 4th-order high-pass; box-loss Q 8.35; both halves in the
corner. "Inner" speed is at the box end of the port (the figure comparable with the recorded "port
velocity"); "mouth" speed is a little higher because the port air is itself slightly springy. Length is
measured from the outside face of the box. All [M].

| Design | Mouth on | Openings, w × h mm | Area m² | Length for 34 Hz mm | Net air L | Peak speed inner m/s | Peak speed mouth m/s | Speed vs rectangular | Level vs rectangular at 30 / 34 / 40 Hz dB |
|---|---|---|---|---|---|---|---|---|---|
| Rectangular box, like-for-like reference (300 L, 604 × 177 slot, trimmed to 34 Hz) | front, floor | 1 × 604 × 177 | 0.1069 | 600 | 300 | 17.0 | 18.7 | — | 0 |
| **PRIMARY P-128S**: end-face channel, shelf | end face | 2 × 128 × 451.5 | 0.1156 | **490** | **313** | **16.2 / 16.6** | 17.9 / 18.4 | **−2 to −4 %** | +0.2 / +0.4 / +0.2 |
| Report 50's 5a at its real length (no shelf) | end face | 1 × 116 × 921 | 0.1068 | 421 | 327 | 17.8 | 19.2 | +5 % | +0.1 / +0.3 / +0.1 |
| **FALLBACK F8-106S + corner panel** | front, at the dividing wall | 2 × 106 × 451.5 | 0.0957 | **420** | **288** | **18.7 / 19.2** | 20.2 / 20.7 | **+13 %** | −0.2 / −0.2 / −0.1 |
| F8-106S without the corner panel | front | 2 × 106 × 451.5 | 0.0957 | 310 | 345 | 20.6 / 21.3 | 21.7 / 22.3 | +26 % | +0.2 / +0.5 / +0.1 |
| F11-116S: front mouth at the outer corner, 45° turn (report 50's 11a, corrected, with shelf) | front, outer end | 2 × 116 × 451.5 | 0.1047 | angled partition 250 | 300 | 17.4 / 17.8 | ≤ 20.6 | +5 % (mouth up to +10 %) | +0.4 / +0.6 / +0.2 |
| Report 50 layout 2: below + above the driver | front | 2 × 170 × 265 | 0.0901 | 279 | 351 | 21.9 / 23.0 | — | +36 % | +0.2 / +0.5 / +0.1 |
| Report 50 layout 1: one narrow tall floor port | front | 1 × 225 × 390 | 0.0878 | 143 | 366 | 23.0 | — | +36 % | 0.0 / +0.3 / 0.0 |
| Report 50 layout 2, driver centred | front | 2 × 245 × 170 | 0.0833 | 251 | 355 | 23.7 / 25.2 | — | +49 % | +0.2 / +0.5 / +0.1 |

Reading the speed column: the recorded figure for the rectangular box is 16.0 m/s [R]; that run was really at
81.75 V (report 49, confirmed in section 4). The same box at a true 90 V gives 17.7 m/s in the study's
slug-of-air form and 17.0 m/s (inner) in the duct form used for every row above. On the recorded 81.75 V
basis the primary design is 15.1 m/s against the recorded 16.0.

**Air-speed criterion used:** at or under about 17 m/s (5 % of the speed of sound) is treated as clean — the
classic limit attributed to R. H. Small, "Vented-Box Loudspeaker Systems", J. Audio Eng. Soc., 1973 (cited
from memory by all three engineers; paper not re-read). 17–20 m/s: a little worse. 20–25 m/s: likely audible
on sustained bass sine tones at full drive. Above 25–30 m/s: chuffing. The upper figures are hobby and trade
rules of thumb (diyAudio "Port air velocity" thread and wiki; Salvatti, Devantier and Button, "Maximizing
Performance from Loudspeaker Ports", JAES 2002, for flared ports — not re-read). These ports have no flares,
so the cautious end applies.

**Same designs as the source report dimensioned them** (what would have been built without this pass) [M]:

| As dimensioned in report 50 | Length mm | Tuning, pair in corner Hz | Level vs rectangular at 28 / 34 / 40 Hz dB |
|---|---|---|---|
| 5a (1 × 116 × 921) | 669 | 30.5 (range 30.3–32.9) | +3.5 / −1.4 / −2.1 |
| 5b (2 × 118 × 451) | 672 | 30.5 | +3.6 / −1.3 / −2.1 |
| 8a (1 × 106 × 921) | 544 | 29.9 | +3.9 / −1.9 / −2.6 |
| 11a (1 × 116 × 921, mouth as drawn does not fit) | about 710 | 33.3 | +0.9 / +0.3 / −0.3 |

A 30 Hz tuning is what the study rejected (Addendum item 1: 34 Hz gives +3.2 dB at 40 Hz and an easier room
correction).

**Width trade for the primary** (end-face channel with shelf; length is the one that gives 34 Hz) [M]:

| Channel width mm | Area m² | Length mm | Net air L | Peak speed m/s | Gap to the driver motor mm [G: 250 mm motor] |
|---|---|---|---|---|---|
| 116 | 0.105 | 410 | 328 | 18.9 | 67 |
| 120 | 0.108 | 436 | 323 | 18.1 | 63 |
| 124 | 0.112 | 463 | 318 | 17.3 | 59 |
| **128** | **0.116** | **490** | **313** | **16.6** | **55** |
| 132 | 0.119 | 518 | 307 | 16.0 | 51 |
| 136 | 0.123 | 547 | 302 | 15.3 | 47 |

128 mm is chosen: first width clearly under the rectangular design's speed, 55 mm from the motor on a guessed
motor size. 136 mm is the choice if 300 L and the lowest speed matter more than motor clearance — decide
once the real driver is on the bench.

## 3. PRIMARY — P-128S: two stacked ports on the end face

All dimensions mm. Plan dimensions are in the room frame of the brief (room corner at 0,0; the room wall
along x; the wall-side panel's outer face is y = 0). Heights are above the outer bottom of the box (the
floor is 25 mm lower if the 25 mm feet are kept [assumed]).

| Item | Value |
|---|---|
| Panels | 18 mm birch ply; front baffle and top doubled to 36 mm (assumption carried from the audited rectangular box); bottom 18 mm |
| Port channel | between the wall-side panel (y 0–18) and a partition (y 146–164): clear width **128** (y 18–146), clear height 921 (18–939) |
| Shelf | 18 mm, at height 469.5–487.5, full width of the channel, 400 long from the mouth |
| Mouths | on the end face (the plane x = 1228). Horizontally: 18 to 146 from the room-wall side of the box. **Lower opening 128 wide × 451.5 high, from 18 to 469.5 above the outer bottom; upper opening 128 × 451.5, from 487.5 to 939.** In the brief's front-face terms the mouths are round the corner, 67 mm beyond the outer end of the front face |
| End face (231 wide outside) | 18 wall-side panel edge + 128 port + 18 partition edge + 67 closed strip |
| Port length | **490** nominal, measured from the outer end face to the inner end of the partition (inner end at x = 738). Adjustable 400–700 (below) |
| Partition | 18 mm, 921 high; fixed part 400 long (x 828–1228), extension to the trimmed length |
| Total port area | 2 × 0.0578 = **0.1156 m²** |
| Driver | B&C 21SW152-4, front-mounted, removable from the front. Centre **352.5 from the dividing wall along the front face, 478.5 above the outer bottom** (centred; it may go anywhere from 297 to 660 high without touching the port). Cut-out 508, bolt circle 527, outside diameter 547 [DS] |
| Clearances | driver motor to partition 55 [G: motor 250 diameter; 30 if it is 300 — then move the driver up to 55 towards the dividing wall]; inner port end to the dividing wall about 390, to the baffle's inner face 358 (rule: at least 128); pocket between partition and baffle at the end face 34 wide (fill with a glue block) |
| Net air | **313 L** (gross inside 402.6, driver 16 [DS], bracing allowance 10.1 [G], port air and port wood 63.5) |
| Tuning | **34.0 Hz** both halves in the corner; 35.0 Hz one half alone; 33.7 Hz if the end face acts as a large baffle; 37.4 Hz only if the room wall does not act as a mirror at all and the half stands alone (extreme) |
| Peak air speed, true 90 V | 16.2 (lower) / 16.6 (upper) m/s inner; 17.9 / 18.4 at the mouth; rectangular 17.0 / 18.7 |
| Cone travel | 14.3 mm maximum above 25 Hz (rectangular 14.1; limit 15) |
| Pipe resonance of the port | about 350 Hz for the bare length, about 190 Hz counting the end air — above the 100–120 Hz crossover |
| Sealed "ambient" mode | two bungs 128 × 451; sealed volume about 368 L (study: about 370 L) |
| Outside size, door | unchanged: 0.73 × 1.23 × 0.975 m; passes a 0.97 m door on its 0.73 m width |

Plan (not to scale):

```
 y
 730 +                                        * (729.5, 729.5) dividing wall meets the front face
     |                                     .    \
     |                                  .         \    front face 705 long, baffle 36
     |          dividing wall        .              \
     |          (18, shared       .         (O)       \   driver centre 352.5 along the face
     |          plane with     .          driver        \  from the dividing wall
     |          the mirror  .            [motor]          \
     |          half)    .                  | 55 [G]        \
 231 +                .                     v                 \_________ (1228, 231)
 164 +             .            :...........+===================| 67 closed strip of the end face
 146 +          .   corner      : extension |  fixed partition  |
     |       .      pocket      :   two stacked ports, 128 wide  >>>>  MOUTHS  2 x (128 x 451.5)
  18 +    .______________________________________________________|
   0 +-----------------------------------------------------------+---> x
     0         wall-side panel 18 (against the room wall)       1228
                                738        828                 1228
                                 |<------ port 490 (400..700) --->|
```

Elevation of the end face (seen from along the room wall, looking at the box):

```
 room
 wall   18    128      18     67          <- 231 outside
  |   +----+---------+----+---------+ 975   top, 36 (doubled)
  |   |    |         |    |         | 939
  |   | w  |  UPPER  | p  |         |
  |   | a  |  PORT   | a  | closed  |        451.5
  |   | l  |128x451.5| r  | strip   |
  |   | l  |         | t  |         | 487.5
  |   |    |=========| i  |         |        shelf 18
  |   | p  |  LOWER  | t  |         | 469.5
  |   | a  |  PORT   | i  |         |
  |   | n  |128x451.5| o  |         |        451.5
  |   | e  |         | n  |         |
  |   | l  |         |    |         |  18
  |   +----+---------+----+---------+   0   bottom 18   (floor 25 lower with feet)
```

**Parts list for the port (one half; the other half is the mirror image)** — all 18 mm birch ply:

| Part | Size mm | Notes |
|---|---|---|
| Partition, fixed | 921 × 400 | front edge flush with the outside of the end face; both vertical edges rounded |
| Partition extension strips (first box) | 921 × 50 (one), 921 × 100 (two) | butt-joined in line with the partition; gives 400 to 650 in 50 mm steps. One more 100 strip reaches 700 |
| Strap | 900 × 120 | on the box side, screwed across the joints of the strips |
| Shelf | 128 × 400 | in 6 mm housings (or on 18 × 18 cleats) in the wall-side panel and the partition; cut 140 wide if housed |
| End-face closing strip | 67 wide outside × full height | bevelled to meet the baffle at 135° |
| Glue block | 34 × about 60 × 921 | fills the pocket between partition and baffle at the end face |
| Cleats | 18 × 18, about 4 m | top and bottom of the partition if not housed |
| Edge rounding | — | radius 9 on every mouth edge (the most an 18 mm edge allows); glue a half-round of 35–40 mm on the inner end of the final partition |
| Foam strip | closed-cell, 3 × 10 | under the top and bottom edges of the trial strips |
| Port plugs (optional) | 2 × 128 × 451, 50 thick foam-edged | for the sealed mode |

**Build steps**

1. Cut and assemble the outer shell as already planned, but leave the top off (or dry-fit it on a foam gasket
   with screws) until the port is trimmed. Check the driver's real motor diameter against the 55 mm clearance
   before cutting the partition housings.
2. Mark the partition line on the bottom and top panels: parallel to the wall-side panel, 128 clear of its
   inner face. Rout 6 mm housings or fix cleats.
3. Rout the shelf housings at mid height in the wall-side panel and in the fixed partition.
4. Round the mouth edges of the wall-side panel end, the partition, the shelf nose and the top and bottom
   panel edges at the mouth.
5. Glue and screw the fixed partition (400), the shelf, the end-face closing strip and the glue block. Seal
   every joint; a leak between port and box shifts the tuning.
6. Fit the 50 + 100 extension strips with the strap (length 550) on foam strip, screws only, no glue. Starting
   long is deliberate: shortening raises the tuning and is the easier direction to work.
7. Fit the driver and the top; run the tests of section 7; change strips through the driver hole (the inner
   end is an arm's length from the 508 mm cut-out).
8. When the length is settled, replace the strips by one glued piece, add the half-round to its inner end,
   glue the top. Build the other three halves to that length.

**Expected trimming** (channel 128 wide, both halves in the corner) [M]:

| Port length mm | 400 | 440 | 490 | 540 | 590 | 640 | 690 |
|---|---|---|---|---|---|---|---|
| Tuning, central estimate Hz | 35.4 | 34.8 | 34.0 | 33.3 | 32.6 | 32.0 | 31.4 |
| Tuning if the outside end correction is at its smallest Hz | 39.4 | 38.5 | 37.4 | 36.4 | 35.5 | 34.7 | 33.9 |
| Net air L | 325 | 320 | 313 | 306 | 300 | 293 | 286 |

Sensitivity: −0.15 Hz per 10 mm. The 400–700 range covers every case modelled (`results/05_trim_table.txt`).

**Two things specific to this position** [G]:

- At full power the air moves ±85 mm at up to 18 m/s along the room wall, 18 mm from it. If that wall is
  fabric over rockwool it may flap or hiss. Cure: a hard cheek — 9–12 mm ply, about 400 × 1000 mm, fixed to
  the wall (or bolted to the box as an extension of the wall-side panel) beside the end face. It also makes
  the end correction more predictable.
- Keep about 0.3 m in front of the end face clear along the wall. The opening is hand-sized; a few vertical
  bars across it are acceptable, a perforated grille is not (reports 27 and 31).

## 4. FALLBACK — F8-106S: two stacked slots on the front face at the dividing wall

Use only if the end face cannot be used. Dimensions in the baffle frame: t along the front face from the
dividing wall's outer face (0–705), d behind the outer front face.

| Item | Value |
|---|---|
| Panels | as the primary |
| Mouths | **on the front face, 18 to 124 from the dividing wall** (hard against the 18 mm dividing-wall panel). **Lower opening 106 wide × 451.5 high, 18–469.5 above the outer bottom; upper 106 × 451.5, 487.5–939** |
| Partition | 18 mm at t 124–142, 921 high, from the outer front face straight back; **length 420** nominal (adjustable 300–540: fixed 300 + strips; 60 mm ≈ 1.2 Hz) |
| Shelf | 18 mm, 106 × 300, at height 469.5–487.5 |
| Corner panel | 18 mm, 290 × 921, square to the dividing wall, 290 from the inner sharp corner (d = 698): closes 45 L of the sharp corner so the air returns to about 300 L, and stiffens two large panels |
| Total port area | **0.0957 m²** — the most that fits: the 547 mm driver frame on a 705 mm face leaves 124 mm beside it |
| Driver | centre **421.5 from the dividing wall, 478.5 above the outer bottom** (69 towards the outer end); flange 10 from the outer edge of the baffle; cut-out 25.5 from the partition; frame 28 from the end-face panel [DS dimensions] |
| Clearances | inner port end to the wall-side panel 314, to the corner panel 278 (rule: at least 106) |
| Net air | **288 L** |
| Tuning | **34.1 Hz** with both halves together (the four mouths then sit side by side in the middle of the front); **36.7 Hz for one half alone** — it must be trimmed as a pair |
| Peak air speed, true 90 V | **18.7 / 19.2 m/s** inner, 20.2 / 20.7 at the mouth: 11–13 % above the rectangular design; in the "a little worse" band |
| Response | −0.1 to −0.2 dB re the rectangular design, 25–120 Hz |
| Without the corner panel | length 310, 345 L, 20.6 / 21.3 m/s, +0.5 dB at 34 Hz — more output, faster air |

Plan (baffle frame) and front elevation (not to scale):

```
   d                                              front elevation (705 x 975)
 1032 +.  room corner                            +--+-----+--+------------------------------+ 975
      ||\                                        |  |UPPER|  |                              | 939
  698 +|__\  corner panel 290                    |  |PORT |  |          ________            |
      ||    \                                    |  |106 x|  |        /          \          |
      ||      \   wall-side panel                |  |451.5|  |       /            \         |
  420 +|P|      \  (against the room wall)       |  |=====|  |      |    driver    |        | 487.5
      ||O|        \                              |  |LOWER|  |       \   547 OD   /         | 469.5
      ||R| [motor]  \                            |  |PORT |  |        \ ________ /          |
      ||T| |     |    \                          |  |     |  |                              |
   36 +|S|_|     |_____\ 163                     +--+-----+--+------------------------------+  18
    0 ++-+-+===========+/---> t                  0  18   124 142        421.5            705
      0 18 124 142 421.5 705
```

Parts for the port (one half): partition 921 × 300 fixed + strips 921 × 60 (four) + strap 900 × 120; shelf
106 × 300; corner panel 290 × 921 with 45° edges; cleats; foam strip; half-round for the inner end. Build
steps as the primary, with the partition parallel to the dividing wall, 106 clear of it; start at 480 long.

**Alternative if air speed must be held on the front face: F11-116S** (report 50's 11a, corrected). Mouth at
the outer front corner, a 45° turn, then along the wall-side panel: 300 L, 34.0 Hz, 17.4 / 17.8 m/s. It is
not the fallback because (a) as drawn in report 50 it does not fit — the mouth has to wrap the outer corner
(baffle ends at t = 600, end-face panel cut back 51 mm) and that mouth was not separately solved; (b) the
driver moves 56 mm and sits 30 mm from the partition and 30 mm from the mouth edge; (c) it needs two
partition pieces with bevelled joints and a five-sided shelf; (d) the turn right behind the mouth is where
port noise starts. Not dimensioned for build here.

## 5. Contradictions between reports 49 and 50, and how each was resolved

| Point | Report 49 | Report 50 | Resolution here [M] |
|---|---|---|---|
| Port length | real ports are shorter than the study's convention: 400–500 mm for one 0.107 m² port | 0.67 m (5a/5b), 0.54 m (8a), on the study convention | Report 49 is right. With the inside end solved for this box and the outside end computed for each mouth: 421 mm for 5a's geometry, 490 mm for the chosen 128 mm channel, 310–420 mm for the front slot |
| 5b length | two ports each about 80 mm longer than one | 0.67 m, "0.81 m upper bound, start at 0.75 and trim" | Neither. Adjacent stacked mouths act as one; the shelf costs 2 % of area. Start at 550 and trim down |
| Inner end correction of a channel along a panel | 0.85–1.0 r assumed (156–184 mm) | folded into 1.45 r total | Plan-view flow solve: 114–135 mm (0.62–0.70 r) for the end-face channel; 116–177 mm for the front slot (grows as its inner end nears the wall-side panel) |
| Outer end correction, end-face mouth | 1.46 r computed for a 170 × 629 mouth | 0.6 r (study) | 1.44 r for the 116 × 921 mouth (265 mm), 269–291 mm per opening for the chosen design, including the other half and the corner walls; 128 mm if the room wall does not mirror |
| Air-speed basis | recorded 16.0 m/s belongs to 81.75 V; 17.7 m/s at a true 90 V | 17.0 m/s (24 Hz high-pass figure) scaled by area; own model read 20.2 | Report 49 confirmed (16.05 at 81.75 V, 17.68 at 90 V). Report 50's 20.2 is reproduced exactly by its inputs (90 V, loss Q 10, no cable resistance, 24 Hz high-pass) — an input difference, not a model fault. Everything here is true 90 V, 27 Hz |
| Speed vs box volume | "±20 L changes speed by under 1 %" | speed ∝ volume^0.67 | Report 50 is right: exponent 0.61; ±20 L is ±4 %. Report 49's sentence should be withdrawn |
| "Above 0.12 m² no length tunes 34 Hz" | — | stated | True only on the study convention. With real end corrections 0.123 m² tunes at 547 mm with 302 L |
| Stack-pair shift | 0.6–1.5 Hz lower with the second half | not examined | 1.0 Hz for end-face mouths (they are 1.6 m apart); 2.6 Hz for front slots at the dividing wall |
| 11a mouth | — | 116 mm at t 600–716 | Does not fit a 705 mm face; 80 mm clear at the face plane. Needs a corner-wrap mouth |
| Driver size | 553 mm frame (study) | 547 mm, cut-out 508, 16 L, 18.5 kg [DS] | Report 50's datasheet values used; not re-fetched by me |
| Is a shelf optional? | no view | "if two ports are wanted" | Required for stiffness (section 6) |

## 6. Method

1. **Box model**: report 49's circuit model of driver + box + ports (`model_copy_of_envelope.py`, unmodified
   copy), ports as ducts with end-correction masses at both ends, box-loss Q 8.35, 0.1 Ω cable. One variable
   at a time: box, driver, drive, filter and loss are fixed; only the port geometry changes between rows.
2. **Inside end of the port** (`lib.interior_2d`, `02_interior.py`): because these ports run floor-to-top,
   the air flow inside the box is the same at every height, so a plan-view potential-flow solve of the real
   outline gives the inside part of the port's acoustic mass (length + inner end correction + flow in the
   cavity) directly. Own finite-difference solver, 3 mm grid. Checks: closed straight duct exact to 0.1 mm;
   grid 2–6 mm changes the answer by ±5 mm. Walls rigid; the driver body is not in the solve.
3. **Outside end** (`lib.outer_endcorr`): low-frequency radiation-mass integral over the mouths, with mirror
   images for the floor (25 mm below the box), the room wall beside the end face, and the other half's
   mouths; distant sources (images in the far walls, the other half's end-face mouths 1.6 m away) as point
   sources. Checks: square 0.4705 √S (exact 0.4732); 604 × 177 slot 140.9 mm (closed form 141.7). The end
   face is only 231 mm wide, so "central" is the mean of a big flat baffle and one that stops after 0.25 m.
4. **Net volume**: report 50's geometry module (copied) — 376.5 L for air plus port — minus port air and
   port wood for each length, so length and volume are solved together.
5. **Tuning** = frequency of the box-impedance maximum in a fine sweep; **speed** = peak over 20–130 Hz;
   **response** = difference from the rectangular box put in the same duct form and trimmed to 34.0 Hz.
6. **Partition stiffness** (`04_partition.py`, hand formula, [G] for the material: E 9 GPa): peak box
   pressure 3.9 kPa at full drive. 18 mm ply spanning 921 mm: first resonance 35 Hz (edges free to rotate) to
   79 Hz (rigidly glued), bow 0.8–4.2 mm. With the shelf (span 451.5): 146–330 Hz, 0.05–0.24 mm.

## 7. Control check (done before any new result)

Target: the recorded rectangular box — 300 L, 34 Hz, slot 604 × 177 mm, 651.2 mm, "2025 W", 27 Hz high-pass
(`results/01_control.txt`).

| Quantity | Recorded [R] | My run |
|---|---|---|
| Tuning from area and length | 34.0 Hz | 34.000 Hz |
| Port length for 34 Hz | 651.2 mm | 651.2 mm |
| Pipe resonance | 263.4 Hz | 263.4 Hz |
| Peak port air speed, 27 Hz high-pass | 16.02 m/s | 16.05 m/s at 81.75 V; 17.68 m/s at 90 V |
| Peak port air speed, 24 Hz high-pass | 16.6–17.3 m/s | 16.89 m/s at 81.75 V |
| Cone travel | 12.73 mm | 12.74 mm at 81.75 V; 14.02 mm at 90 V |
| Level and port-speed curves, 20–120 Hz | curves | within 0.17 dB and 0.4 % at 81.75 V; 1.0 dB and 10.6 % off at 90 V |
| Box-loss Q fitted to the recorded run | — | 8.35 (same as report 49) |

The control reproduces at 81.75 V and not at 90 V, as report 49 found. This is the same model code as report
49, so it is a re-run, not an independent derivation; the independent part is a separately written slug-of-air
formula (report 50's), which gives 16.05 and 17.67 m/s with the same inputs.

## 8. What to check on the first built box

**Tuning by impedance dip, with a multimeter and one resistor.**

1. You need a tone generator (phone or laptop app), any amplifier, a resistor of 10–22 Ω rated 5 W or more,
   and a multimeter on AC volts. Measure the resistor's exact value R first.
2. Stand both halves in the corner as they will be used. Wire: amplifier + → resistor → the + terminals of
   both drivers joined together; both − terminals → amplifier −. (With one half only, the tuning reads about
   1 Hz high for the primary and 2.6 Hz high for the fallback.)
3. Play 30 Hz and set the level so the meter reads about 1 V across the resistor. Do not change it again.
4. Step the tone from 20 to 60 Hz in 1 Hz steps (0.5 Hz between 30 and 38). At each step read the voltage
   across the resistor (V_R) and across the driver terminals (V_D). Impedance = R × V_D ÷ V_R. Taking the
   ratio cancels the meter's own error at low frequency (most meters are only rated from about 40 Hz).
5. Plot it. Expect two humps — about 23 Hz and 49 Hz, roughly 45 Ω for one driver, half that for two in
   parallel — with a dip between them near 5.5 Ω (one driver). **The frequency of the dip is the tuning.**
   Target 34 Hz ± 0.5.
6. Too low (under 33.5 Hz): shorten the partition. Too high: lengthen it. 10 mm ≈ 0.15 Hz (primary).
7. Cross-check without the meter: at a few volts, the tuning is the frequency at which the cone almost
   stops moving while the ports pump hardest.

**Other checks**

- Block one of the two stacked openings at a time: each alone should read 24–25 Hz and the two within 0.5 Hz
  of each other. If not, there is a leak or an obstruction in one.
- Port noise: sine tones at 30, 33 and 36 Hz, raised briefly to full power, ear 1 m from the mouth. Listen
  for hiss, flapping of the wall covering, and buzz from the partition or shelf.
- Hand on the partition (through the port) and on the wall-side panel at 30–40 Hz and at 60–100 Hz for panel
  vibration.
- Confirm the motor clearance and that the driver comes out through the front with the port in place.
- Leak test: with the ports plugged, press the cone in gently; it should return slowly.

**How the port stays adjustable:** the partition is a fixed 400 mm piece plus screwed, gasketed extension
strips at its inner end (50 mm steps, 400–700 mm), reached through the driver cut-out. The shelf stays at
400 — beyond it the two ports simply merge, which changes nothing. Later changes: a longer inner piece lowers
the tuning (the "port extension" option the README keeps open), and the bungs give the sealed mode.

## 9. Limits and what I could not resolve

- **Nothing measured; no second-party review.** The new designs were not run in the 00 Simulator.
- **Tuning as built: ±1 Hz expected, +3.4 Hz in the worst case** (primary). The largest unknown is whether
  the room wall beside the mouth acts as a mirror at 34 Hz. Rockwool in front of a hard wall is nearly
  transparent at 34 Hz, so the hard wall behind should still mirror, from further away — between "central"
  and "one half alone" is the likely result. Hence the 400–700 mm trim range.
- **Absolute air speed ±20 %** (box-loss Q is fitted to a simulator run, not to a real box). Differences
  between rows are good to a few per cent. Chuffing thresholds are rules of thumb; the Small 1973 criterion
  is cited from memory.
- **Driver motor diameter and basket shape are guesses** (250 mm); the 55 mm clearance depends on them. The
  driver body was not in the flow solve; a motor 55 mm from the partition near the port's inner end may
  raise the inner end correction by a few mm (not computed).
- **Turbulence loss** at full power: about 0.9 dB at 30–40 Hz for the primary, 1.1 dB for the fallback
  (order-of-magnitude estimate, same method as report 49); real unflared slots may do worse.
- **Tall narrow openings** (128 × 451, ratio 3.5:1) have more wall per area than the old slot; wall friction
  is negligible in the model (report 49), high-level behaviour of such slots is not modelled.
- **Air blast along the room wall** and the hard-cheek cure are guesses until tried.
- **Fallback F8**: the corner panel was not in the flow solve (small effect expected); its tuning depends
  strongly on the second half being present.
- **F11 with a corner-wrap mouth** was not solved or dimensioned; its mouth speed (up to 20.6 m/s) is an
  upper estimate because the duct length used includes a dead pocket.
- **Assumptions carried over, not re-audited:** doubled baffle and top (a single 18 mm baffle would add
  11 L), 2.5 % bracing allowance, 25 mm feet, driver volume 16 L. The shelf and partition are counted; any
  further braces reduce the 313 L.
- **Box standing wave:** the longest inside dimension (1.17 m along the wall-side panel) has its first mode
  near 147 Hz, close above a 120 Hz crossover; not examined.
- **The 81.75 V question** (does the simulator convert watts to volts with 3.3 Ω?) is settled by model
  agreement only; a question to the simulator's author would close it. Recorded "at 90 V" cone travel and
  port speeds in earlier reports are about 10 % low if it holds.
- **Height of the driver** is left centred; the earlier preference for a high driver (listeners lying down)
  is compatible with both designs and was not re-studied.

## 10. Files

`scripts/followup8/design/`:

- `01_control.py` → `results/01_control.txt`, `.json` — control and the two cross-report checks
- `lib.py` — outside end-correction integral and plan-view flow solver, with self-checks (`python3 lib.py`)
- `02_interior.py` → `results/02_interior.txt`, `.json` — inside effective lengths for the three families
- `03_designs.py` → `results/03_designs.txt`, `.json` — every row of the tables above
- `04_partition.py` → `results/04_partition.txt` — partition stiffness estimate
- `05_trim_table.py` → `results/05_trim_table.txt` — tuning against port length for both designs
- `model_copy_of_envelope.py`, `geom_copy_of_layouts.py` — unmodified copies of the other engineers' modules
- `results/control_recorded_run3_final_COPY2.json` — copy of the recorded simulator run used as the control

Run order: 01, 02 (about 30 s), 03, 04, 05, from inside the folder.
