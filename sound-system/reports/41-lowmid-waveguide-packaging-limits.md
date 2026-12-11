# 41 — Waveguide on the low-mid drivers: packaging and practical limits; triangular sub base (first record)

Date: 2026-12-10. Author: Claude (Fable 5.2) agent, packaging analyst of follow-up 6. Owner: shhhum.
Question from the owner: "how about adding a small waveguide to each of the low-mid drivers, like the Altec
Lansing Voice of the Theatre? Do some analysis on the limits of the design."

Scope of this report: **what physically fits, what it costs, how it is built, guarded and serviced**, and an
independent check of the owner's **triangular corner sub base** (section 6 — first time this idea is written
down). It is geometry and arithmetic only. The acoustic response of a horn is the job of the sibling reports of
this follow-up; the only acoustic number here is a geometric upper bound.

Labels: [C] computed here, [DS] datasheet, [M] from memory, [G] guess, [S] simulated in an earlier report.
**Nothing is measured.** Script and output: `scripts/followup6/packaging/packaging.py`,
`packaging_output.txt`, `packaging_results.json`.

## 1. Verdict

1. **A "small waveguide per driver" fits, but it cannot be an Altec-style horn.** Two 12NW100 frames
   (2 × 319 mm [DS]) already fill 638 of the 664 mm inside width of the face. Each driver's cell is 323 × 384 mm.
   The walls can open by only 21 mm per side horizontally and 51 mm vertically. Mouth area is 2.3 times the cone
   area; the Altec's is about 4.2 times [M]. The most such an area ratio can add on axis is **+3.7 dB**, and only
   above the frequency where the horn is long enough to work (quarter wavelength: 860 Hz for 100 mm, 430 Hz for
   200 mm, 290 Hz for 300 mm) — that is, at or above the 400 Hz hand-over. This is a bound, not a prediction.
   Report 27 simulated such flares as resonant bumps at 200–315 Hz, not as free gain; this report gives no reason
   to expect better. **On packaging grounds alone the small waveguide is buildable; it is not worth building
   unless the acoustic reports show a gain larger than its cost** (EUR 220–860 per top [G], 3–14 kg, worse
   service access, a ledge at bar height).
2. **Volume is not the obstacle for a short one.** The present box holds 173.6 L gross; 110 L net needs about
   125 L gross [C, with guessed overheads], so about 48 L (±10 L) is unassigned. A fixed horn up to 200 mm deep,
   or a bolt-on horn insert up to about 170 mm deep, fits **inside the present 0.70 × 0.42 × 0.717 m box with
   110 L net kept**. A 300 mm horn needs the box 67–129 mm deeper. Stack height does not change (1.975 m).
3. **The mouth is not the limit either; height is.** The 0.255 m² face already satisfies the usual mouth rule
   down to about 135 Hz. What is missing is area ratio. To reach the Altec ratio with two 12-inch cones the
   mouth must be 664 × 640 mm, the box 0.68 m tall, the stack **2.23 m — 231 mm over the limit and 101 mm above
   the soffit**. The horn box above can give about 30 mm. So the sub would have to drop from 0.975 to 0.744 m
   (−25 % volume, or +31 % footprint). **No "real Altec" version fits the present stack.**
4. **Ports:** once the face is all mouth the reflex ports must move to the side panels near the front edge
   (0.46–0.51 m from the wall there), or the mouth gives up 48 mm of height for a slot, or the box goes sealed
   (80 L, report 19: −0.7 dB sensitivity, −2.3 dB excursion margin, frees 82 L).
5. **Service:** the only access is from the front. A fixed horn leaves 4 mm of side clearance to pull a 319 mm,
   8.2 kg driver through a 323 mm tunnel. A bolt-on horn insert solves that but gives up the space beside the horn.
6. **Triangular sub base: the owner's arithmetic is right** (legs 1.422 m, face 2.011 m, depth 1.006 m, same
   floor area and outer volume as two boxes). It saves 0.50 m² of dead floor and 0.42 m of projection per corner
   against the same two boxes turned 45°. **It must be divided on the centre line**: undivided, its lowest
   standing wave is 128 Hz, too close to the 100–120 Hz crossover; each half starts at 185 Hz, the same as the
   present box (186 Hz). The 0.717 m deep low-mid box overhangs the sub face by 62 mm; a 62 mm chamfer on its two
   rear corners (1.6 L) or shortening it to 0.656 m fixes that. A deeper, horn-fronted box makes this fit
   **worse**; a short horn that stays inside the present depth makes no difference.
7. **Unreviewed lead (section 7):** the triangular base gives a platform 2.0 m wide. A low-mid horn that grows
   sideways instead of upwards (baffle across the corner, mouth 2.0 × 0.38 m, 0.64 m long) is the only geometry
   found that reaches an Altec-like area ratio under the 2.00 m limit. It forces a small sealed rear chamber
   (about 42 L) and is not simulated. It is recorded as an idea, not a recommendation.

## 2. Numbers

### 2.1 The face and the driver

| Item | Value | Source |
|---|---|---|
| Face, outside / inside (18 mm ply) | 700 × 420 mm / 664 × 384 mm (0.255 m²) | [C] |
| 12NW100: overall diameter / bolt circle / cut-out | 319 / 299 / 281 mm | [DS] |
| 12NW100: depth / flange / weight / own volume / cone area | 137 mm / 13 mm / 8.2 kg / 2.7 L / 531 cm² | [DS] |
| Two frames side by side | 638 mm in 664 mm: 26 mm spare in total (6.5 mm at each wall, 13 mm between) | [C] |
| Height spare | 384 − 319 = 65 mm (today: the port slot) | [C] |
| Cell per driver at the mouth, with an 18 mm centre wall | 323 × 384 mm = 0.124 m² | [C] |
| Mouth ÷ cone area | 2.34 (Altec 828: about 4.2 [M, ±20 %]) | [C] |
| Magnet clearance | baffle + 137 mm + about 30 mm air = 170 mm behind the baffle; the box is 681 mm deep inside, no conflict | [C] |

Earlier reports used 315 mm for the frame; the current datasheet says 319 mm. It still fits, with 8 mm less spare.

```
FRONT VIEW of the low-mid face (mm), with a horn cell per driver

 |<----------------------- 700 outside --------------------->|
 +-----------------------------------------------------------+  -
 |  +------------------------+ +------------------------+    |  |
 |  |  .------------------.  | |  .------------------.  |    |  |
 |  | /      cut-out       \ | | /                    \ |    |  | 420 outside
 |  ||       281 dia        ||c||        281 dia       ||    |  | 384 inside
 |  | \   (frame 319 dia)  / | | \                    / |    |  |
 |  |  '------------------'  | |  '------------------'  |    |  |
 |  +------------------------+ +------------------------+    |  |
 +-----------------------------------------------------------+  -
    |<------- 323 --------->|18|<------- 323 --------->|
    side walls open 21 mm per side; top and bottom walls open 51 mm each
    c = centre wall. No face is left for a port.

SIDE SECTION (mm), fixed horn of depth L, "wedges kept"

   front                                         back
   |<- L ->|<---------- box air ---------------->|
   +=======+=====================================+
   |\      |  wedge (part of the box)            |
   | \_____|___                                  |
   |  mouth    | baffle; driver 137 deep ->[###] |
   |  384   281|                           [###] |
   |  _____ ___|                                 |
   | /     |                                     |
   |/      |  wedge                              |
   +=======+=====================================+
```

### 2.2 Horn depth 0.10–0.30 m (one variable changed: depth)

"Wedges kept" = fixed horn; the space between horn walls and box walls stays box volume (as in the Altec).
"Slab lost" = bolt-on horn insert in front of a flat, sealed baffle (serviceable; the slab of space is lost).
Box depth now: 0.717 m. Negative growth = the present box is deeper than needed.

| Horn depth | Wall angle side / top-bottom | Gain bound | Quarter-wave frequency | Air inside the horn | Box depth for 110 L: wedges kept / slab lost | Growth vs 0.717 m |
|---|---|---|---|---|---|---|
| 100 mm | 12° / 27° | +3.7 dB | 858 Hz | 18 L | 0.615 / 0.646 m | −102 / −71 mm |
| 150 mm | 8° / 19° | +3.7 dB | 572 Hz | 27 L | 0.657 / 0.696 m | −60 / −21 mm |
| 200 mm | 6° / 14° | +3.7 dB | 429 Hz | 37 L | 0.699 / 0.746 m | −18 / +29 mm |
| 250 mm | 5° / 12° | +3.7 dB | 343 Hz | 46 L | 0.742 / 0.796 m | +25 / +79 mm |
| 300 mm | 4° / 10° | +3.7 dB | 286 Hz | 55 L | 0.784 / 0.846 m | +67 / +129 mm |

- **Gain bound** = 10·log10(mouth area ÷ cone area). A horn works as a horn (a travelling wave that trades
  velocity for area) only when it is at least about a quarter wavelength long and the mouth is large enough.
  Below that it is a short duct: it adds air mass and a resonance, not level. The bound is the ceiling at the
  top of the band, not an average over 100–400 Hz.
- Mouth rule (mouth circumference = one wavelength, box standing against a large surface): one cell 194 Hz, both
  cells together 137 Hz [C]. So the mouth is adequate; the area ratio and the length are not.
- Every 100 mm of extra box depth moves the front of the top 100 mm out along the room diagonal (71 mm further
  from each wall).
- Volume overheads assumed: drivers 5.4 L [DS], bracing 6 L [G], port 4 L [G]. If the real overhead is 10 L
  more, add 39 mm to every depth in the table.

### 2.3 Other shapes inside the same face (geometry only, not simulated)

| Variant | Area ratio | Gain bound | Cost in space | Note |
|---|---|---|---|---|
| One shared mouth, no centre wall | 2.40 | +3.8 dB | same | No better than two cells |
| V-front: each 12-inch on one wall of a wedge, 200 mm slot throat | 3.3 | +5.2 dB | wedge 247 mm deep, 41 L | Cones face each other at 86°; paths across the wedge differ by 339 mm (half a wavelength at 506 Hz), so it is doubtful above about 250 Hz. A different loudspeaker, not a waveguide on the present one |
| Sealed 80 L instead of vented 110 L | – | – | frees 82 L, no port | Report 19: sensitivity 98.4 vs 99.1 dB, excursion margin +4.5 vs +6.8 dB |

### 2.4 Where the ports go

Fb 52 Hz in 110 L [C, Helmholtz formula]:

| Port | Area | Length | Fits a full-horn face? |
|---|---|---|---|
| 2 × 100 mm round (report 19's size) | 157 cm² | 54 mm | No face left. On the **side panels near the front edge**: yes. The panel edge is 0.51 m from the wall (0.46 m on a triangular base) |
| Slot 664 × 30 mm under the mouth | 199 cm² | 83 mm | Yes, if the mouth gives up 48 mm of height (ratio 2.04, bound +3.1 dB) |
| Slot 664 × 45 mm under the drivers (today's layout) | 299 cm² | 157 mm | Same, costs 63 mm |
| Rear port into the corner void | – | – | **No.** The void behind a toed-in stack is a 2 m shaft closed at the floor; it would add its own resonances |
| Through the horn wall into the horn | – | – | Not assessed; it couples the port to the horn |

The low-mid band starts at 100 Hz, an octave above Fb, so the port carries little (report 19: 3–8 m/s at
100 Hz). Side ports are the least harmful choice. Going sealed removes the question.

### 2.5 The "real Altec" alternative

Altec 828 cabinet [M, ±20 %; two of three outer dimensions confirmed by a seller listing]: about
762 × 1067 × 610 mm, one 15-inch cone (855 cm²) at the throat of a straight-sided horn with a mouth of roughly
0.36 m² and about 0.35–0.4 m depth, in a vented box. A secondary source says the horn loads the woofer above
about 150 Hz; below that it is a reflex box. Its crossover is 500–900 Hz, so the horn works over two octaves or
more. Ours would have 150–400 Hz at best.

Mouth area needed (circumference = wavelength rule) [C]:

| Lowest frequency | Free space | Against one large surface | In a wall/floor junction |
|---|---|---|---|
| 100 Hz | 0.94 m² | 0.47 m² | 0.23 m² |
| 150 Hz | 0.42 m² | 0.21 m² | 0.10 m² |
| 200 Hz | 0.23 m² | 0.12 m² | 0.06 m² |

Area ratio is what costs height (inside width fixed at 664 mm, throat = two 12-inch cones):

| Mouth ÷ cone area | Gain bound | Mouth | Low-mid box height | Stack | Against 2.00 m / 2.13 m soffit | Horn length for 150 / 200 Hz flare |
|---|---|---|---|---|---|---|
| 2.4 (now, whole face) | +3.8 dB | 664 × 384 mm | 0.420 m | 1.975 m | −25 / −155 mm | 159 / 119 mm |
| 3.0 | +4.8 dB | 664 × 480 mm | 0.516 m | 2.071 m | **+71** / −59 mm | 200 / 150 mm |
| 4.0 | +6.0 dB | 664 × 640 mm | 0.676 m | 2.231 m | **+231 / +101 mm** | 252 / 189 mm |
| 4.2 (Altec) | +6.2 dB | 664 × 672 mm | 0.708 m | 2.263 m | **+263 / +133 mm** | 261 / 196 mm |

(The flare length is that of an exponential horn of that ratio; to act as a horn at 150–200 Hz it should also
approach a quarter wavelength, 0.43–0.57 m. The Altec is shorter than that too, which is why it is described as a
"short horn".)

What would have to give for ratio 4 (+256 mm of height):
- **The sub:** 0.975 → 0.744 m. It loses 102 L of 409 L gross per box (25 %) unless its footprint grows 31 %.
- **The 2.00 m limit:** not enough; 2.23 m is above the soffit underside.
- **The horn box:** the ME464 mouth raked 10° is 497 mm tall; with ply that is 533 mm. The 0.58 m box can give
  about 30 mm, not 256.
- **The cone area:** one 15-inch in the present face reaches ratio 3.0, but report 19 found a single woofer
  2–3 dB short — the horn would only win back what the missing cone lost.
- **Width instead of height:** only possible on a wider base. See section 7.

Ratio 3.0 fits under the soffit with 59 mm to spare but breaks the 2.00 m rule by 71 mm, for about 1 dB more
ceiling than the face already allows.

## 3. Build, weight, cost

| Horn depth | Extra ply (wedges kept / slab lost) | Extra weight | Extra hours [G] | Extra cost per top [G] |
|---|---|---|---|---|
| 100 mm | 0.32 / 0.42 m² | 2.6 / 3.9 kg | 5–8 | EUR 220–520 |
| 200 mm | 0.60 / 0.92 m² | 4.9 / 8.8 kg | 6–10 | EUR 275–690 |
| 300 mm | 1.03 / 1.42 m² | 9.0 / 13.8 kg | 8–12 | EUR 380–860 |

- Baseline low-mid box: 2.06 m² of 18 mm ply, about 46 kg with drivers and braces [C]. Whole top: 82 kg (report 25).
- Cost is labour, not wood: ply at EUR 45–75/m² [G], joiner at EUR 40–60/h [G]. If the owner builds it, material
  is EUR 20–140 per top. No Taiwan prices checked.
- Complexity: eight trapezoid panels per box with compound bevels (4–27°), glued airtight to the baffle if the
  wedges are kept. A CNC-cut kit makes it routine; by hand it is the hardest joint in the stack. Horn walls 12 mm
  ply assumed; unbraced spans up to 384 mm need a rib each or they will buzz at 100–400 Hz.
- For scale: drivers plus wood are EUR 1.84k per top (Addendum 4). The horn adds 12–47 % to that for a gain that
  cannot exceed +3.7 dB at the top edge of the band.

## 4. Grilles and guards (against report 27)

- Report 27's rules for the low-mid box are "no recess beyond the 30 mm grille frame; no flare", because its
  model [S] found a 100 mm flare gives a +2 to +3 dB bump at 200–315 Hz and a 300 mm flare a +10.8 dB peak at
  200 Hz. A horn is that flare. If the acoustic reports of this follow-up confirm it, the rule stands and the
  horn is out. If they overturn it, the guard question is:
- **Guard at the mouth, flush with the face, is required**, not optional. The horn floor is a ledge 100–300 mm
  deep at about 1.0 m height — bar-counter height — in a public room. Glasses, bottles and phones will be put in
  it. The cones are still within arm's reach (0.1–0.3 m inside).
- A mouth guard is larger (0.25 m² against 0.12 m² over the cones) and farther from the cone, so the report 27
  limits are easier to meet: hex sheet 58 % open or more, on continuous gasket, screws every 150–200 mm. Loss
  under 0.2 dB below 400 Hz [S, report 27]. It must come off from the front for service.
- The horn floor slopes up toward the throat, so spilled liquid runs out forward, not into the driver. With a
  slot port under the mouth it would run into the port; another reason for side ports.
- The look changes: no flat hex-pattern front to match the sub. The horn mouth becomes the front.

## 5. Serviceability

The stack sits in a corner, toed in 45°, with a 35 kg horn box on top. Back, sides and top of the low-mid box
are unreachable without unstacking. **Everything must come out of the front.**

| Construction | How the driver comes out | Problem |
|---|---|---|
| Flat baffle (now) | Grille off, 8 bolts, lift out | None |
| Fixed horn, driver front-mounted at the throat | Through the horn | Frame 319 mm in a 323 mm tunnel: 4 mm total clearance, no room for fingers, 8.2 kg at arm's length and 1.2 m height. Workable at 100 mm depth, poor at 200–300 mm. Needs threaded pull-points on the frame bolts |
| Fixed horn, driver rear-mounted (the Altec way: rear hatch) | From behind | Not possible here: the back faces the corner. Unstack 35 kg from 1.4 m under a 2.13 m soffit |
| Bolt-on horn insert over a flat baffle | Insert off (about 12 screws), then as now | Works. Costs the wedge volume ("slab lost" columns) and one more gasketed joint that can buzz |

If a horn is built, build it as a bolt-on insert. That also lets the prototype be measured with and without it
on the same box, on the same day — the one-variable test this question needs.

## 6. Triangular-prism sub base — record of the idea and independent check

**The idea (owner, 2026-12-10; not previously written down).** Replace the two rectangular sub boxes of a front
corner (705 × 717 × 975 mm each, the "all-front" layout of Addendum 5) with one triangular prism that fills the
corner: right-isosceles footprint, the two equal sides ("legs") along the walls, the long side as the front
face at 45° to both walls. Split on the centre line into two mirror-image halves, one driver each. Same outer
volume. The top sits centred on it.

```
PLAN VIEW of one front corner (m). C = room corner.

  C-------- 1.42 along the front wall --------+
  | \                                       .'
  |   \   half A                          .'
  |     \            (split wall)       .'
 1.42     \- - - - - - - - - - - - -  .'     front face 2.01 wide,
  |   half B  \                     .'       1.006 from C on the diagonal
  |             \                 .'
  |               \             .'
  |                 \         .'
  +-------------------\-----.'
                       (centre line C -> middle of the face)

  Low-mid box 0.70 wide x 0.717 deep on top, toed in 45 deg:
  rear corners touch the walls 0.35 from C along the diagonal,
  front at 1.067 -> 62 mm past the sub face.
```

### 6.1 Arithmetic check [C]

| Quantity | Owner's figure | Checked |
|---|---|---|
| Footprint of two boxes | – | 2 × 0.705 × 0.717 = 1.011 m² |
| Legs along the walls | about 1.42 m | 1.422 m |
| Front face width | 2.0 m | 2.011 m |
| Depth on the diagonal | 1.0 m | 1.006 m |
| Outer volume, whole / each half | same as two / one box | 0.986 / 0.493 m³ — identical |
| The same two boxes side by side, turned 45° | projects about 1.42 m | front face at 1.422 m on the diagonal; reaches 1.50 m along each wall; takes 1.51 m² of floor including 0.50 m² of dead triangle behind |

All confirmed. Against the turned rectangular pair the triangle saves **0.50 m² of floor and 0.42 m of
projection per corner** and leaves no dead void behind the subs.

In the room (6.24 m front wall): 3.40 m of front wall stays free between the two triangles (Addendum 5's
corner-pair layout: 2.82 m); floor for both corners 2.02 m² (Addendum 5: about 2.4 m²); the central recess is
clear by 0.73 m each side; the side-wall openings (from 2.91 m) are clear by 1.49 m. It uses 1.42 m of each
**side** wall, where Addendum 5's layout uses about 1.0 m.

### 6.2 Volume and material [C]

- Inside one half (18 mm walls, double 36 mm baffle and top, as report 13): legs 0.926 m, height 0.921 m,
  **395 L gross against 409 L** for the rectangular box (−3.3 %). The 300 L net target survives; tuning shifts
  by under 1 Hz if nothing else changes.
- Ply per box: 5.84 m² against 4.98 m² (+17 %), about 72 kg against 61 kg of panels. Two extra bevel angles
  (45° and 22.5°).
- The two wall-end tips are sharp 45° wedges: weak, hard to seal, useless inside. Cutting each back 150 mm
  costs 11 L of outer volume and shortens the wall run to 1.27 m.
- The 21-inch driver (553 mm frame) must sit toward the centre line, where the half is deep; at its outer rim
  (about 0.58 m from the centre line) 0.4 m of depth remains. The 0.82 m slot port fits along the split wall.
  Not drawn in detail here.

### 6.3 Standing waves inside [C]

Standing wave = a resonance of the air between opposite inner walls. For a right-isosceles prism with rigid
walls: f = (c/2)·√((m² + n²)/a² + (p/h)²), a = inner leg, h = inner height. The formula was checked against a
finite-difference solution: 128.4 / 181.7 / 257.0 Hz numerical against 128.5 / 181.7 / 256.9 Hz.

| Enclosure | Lowest standing waves | Against the 100–120 Hz sub crossover |
|---|---|---|
| Rectangular box (now) | 186, 256, 259 Hz | clear |
| Full triangle, **no** centre wall | **128**, 182, 186, 226 Hz | **too close**: an LR4 low-pass at 100–120 Hz is only 7–11 dB down at 128 Hz |
| One half (with centre wall) | 185, 186, 262, 263 Hz | clear, same as now |

- The 128 Hz mode of the undivided triangle is a side-to-side slosh with zero pressure on the centre line. Two
  drivers placed symmetrically and moving together would not drive it — but any stereo bass, driver mismatch or
  one-driver fault would. **The centre wall removes it and is needed structurally anyway. Keep the split.**
- The half has two modes within 1 Hz (185 and 186 Hz) where the box has one. Both are 16 dB or more down the
  crossover slope; a lined wall deals with them. Uncertainty ±3 % (real inner dimensions, driver, port, braces).

### 6.4 Does the top still fit? [C]

- A 0.70 m wide box toed in 45° touches the walls with its rear corners 0.35 m from the corner on the diagonal.
  The sub face is at 1.006 m. **Any box deeper than 0.656 m overhangs the sub face.** The present 0.717 m box
  overhangs by 62 mm.
- Fixes: (a) accept 62 mm of overhang; (b) chamfer the two rear vertical corners 62 × 62 mm — loses 1.6 L;
  (c) shorten the box to 0.656 m — loses 15.7 L of the 48 L of slack, 110 L net still fits. The horn box above
  has the same 62 mm; chamfering it is harmless (the driver is at the centre of the rear).
- The top's acoustic centre moves at most 62 mm. Not a change the coverage model can see.
- **Horn-fronted box on the triangle:**

| Low-mid box | Depth | Overhang | Flush with chamfers of |
|---|---|---|---|
| Now, flat baffle | 0.717 m | 62 mm | 62 mm (or shorten to 0.656 m) |
| Horn 100–150 mm, wedges kept | 0.615–0.657 m needed | 0 | none |
| Horn 200 mm, wedges kept | 0.699 m | 44 mm | 47 mm |
| Horn 200 mm, bolt-on | 0.746 m | 90 mm | 108 mm, depth 0.763 m |
| Horn 300 mm, wedges kept | 0.784 m | 129 mm | 175 mm, depth 0.830 m |
| Horn 300 mm, bolt-on | 0.846 m | 190 mm | no solution — the rear comes to a point |

  A horn that makes the box deeper makes the fit **worse**: chamfers remove volume, which needs more depth,
  which needs bigger chamfers. Short horns that live inside the present depth make it **no worse**.

### 6.5 Open points for the triangular base

- **Wall clearance.** Report 13 kept about 100 mm to the rockwool wall lining. A prism standing 100 mm off both
  walls has its face at 1.147 m on the diagonal and reaches 1.52 m along each wall — most of the saving is gone.
  Whether it may touch the lining, and whether covering 2 × 1.4 m² of corner lining matters, is not known.
- **Bass response not re-run.** Both drivers move to a 45° face, 0.25–0.5 m either side of the diagonal. At
  100 Hz and below that is a small fraction of a wavelength, so little change is expected [G], but the modal sum
  of report 29 has not been repeated for this shape.
- Each half weighs about 100 kg with its driver (the rectangular box: 87 kg, report 13). Wedge shapes are harder to move than boxes, and the halves must be bolted together in place.

## 7. Unreviewed lead: a low-mid horn that uses the platform's width

Geometry only [C]. Not simulated, not reviewed, not a recommendation.

The triangular base is 2.0 m wide at the front. Put the two 12-inch on a baffle across the corner 0.37 m from it
and let the cabinet's side panels run along the walls at 45°:

| Item | Value |
|---|---|
| Horn length | 0.64 m (quarter wavelength at 135 Hz) |
| Mouth | 2.01 × 0.384 m = 0.77 m² |
| Mouth ÷ cone area | 7.3 → bound +8.6 dB |
| Stack height | unchanged, 1.975 m |
| Rear chamber | about 48 L gross → sealed only, about 42 L net; closed-box resonance about 74 Hz, Q about 0.35 |
| First floor-to-roof resonance in the horn | 447 Hz (just above the band) |
| Extra ply | about 2 m² of top and bottom plates, +25 kg |

It is the only shape found that gets an Altec-like ratio under 2.00 m. Its risks are obvious: a 2 m wide, 0.38 m
tall mouth is a new loudspeaker with its own pattern and resonances; the 110 L vented alignment and its
excursion margin are given up; drivers sit 0.64 m behind the ME464 mouth (delay can align that); and it only
exists if the triangular base is built. It would need its own simulation before anyone cuts wood.

## 8. Method

- All figures are plane geometry: box inside dimensions = outside minus 18 mm ply per wall; horn air volume as a
  pyramid frustum from the 281 mm cut-out circle to the 323 × 384 mm cell; port length from the Helmholtz
  formula with an end correction of 1.46 × equivalent radius; mouth rule = mouth circumference equal to one
  wavelength, halved per bounding surface; exponential-horn length = ln(area ratio) ÷ (4π·fc/c); c = 343 m/s.
- One variable at a time: section 2.2 changes only horn depth; 2.5 only area ratio; 6.4 only box depth.
- Triangle standing waves from the closed-form solution for a right-isosceles triangle (mirror-combined modes
  of a square), checked by a cell-centred finite-difference eigenvalue solve on 30 and 60 cells per leg,
  extrapolated.
- Toed-in fit: a box of width w with rear corners on both walls has its rear face w/2 from the corner along the
  diagonal.

## 9. Control check (run before any new number)

All twelve reproduced by `packaging.py`:

| Recorded | Where | Reproduced |
|---|---|---|
| Low-mid box "about 174 L gross" | report 25 | 173.6 L |
| Stack 1.975 m | brief | 1.975 m |
| Sub box 408 L gross | report 13 | 408.5 L |
| Top's acoustic centre 0.76 m from each wall | Addendum 4 | 0.757 m |
| Top needs a 1.0 m square in the corner | Addendum 4 | 1.004 m |
| Overhang over a square-on sub 0.30 m | Addendum 4 | 0.299 m |
| 100 Hz mouth, half space, 0.47 m² | Addendum 4 | 0.468 m² |
| 0.70 m mouth holds 90° above 403 Hz (Keele rule) | reports 27, 31 | 403.2 Hz |
| Volume lost to a 60 / 100 / 150 / 300 mm front recess: 13 / ~21 / 32 / 63 L | report 27 | 13.0 / 21.7 / 32.6 / 65.1 L |

The last row reproduces only if report 27 counted the whole 0.62 × 0.35 m slab as lost (the 300 mm case is 2 L
off). That is the "slab lost" accounting here. Report 27's statement that "every litre of recess comes out of
the box" is true of the slab, but it did not use the 48 L of slack that this report finds in the 174 L gross
box — a nuance, not a contradiction.

## 10. Limits and uncertainty

- **The gain bound is not a gain.** It is the ceiling set by the area ratio. Real gain in 100–400 Hz will be
  lower and may arrive as a resonance. Use the acoustic reports of this follow-up for the response.
- Volume overheads (bracing 6 L, port 4 L) are guesses: slack is 48 ± 10 L, box depths ±40 mm.
- Altec 828 mouth area and depth are from memory (±20 %); only its outer width and depth and the "above about
  150 Hz" figure have a (secondary) source. The comparison needs only that its ratio is about 4, not 2.3.
- Costs are guesses (±50 %), European prices, no Taiwan check.
- Ply 18 mm throughout; a 15 mm box would add 6 mm of cell width. It does not change any conclusion.
- Triangle standing waves assume rigid, empty prisms (±3 %).
- The rockwool wall clearance, the sub driver/port layout in a half-prism and the bass response from the 45°
  face are open (section 6.5).
- Service times and the "4 mm tunnel" judgement are engineering judgement, not trials.

## 11. Negative results

- A per-driver horn in a 0.70 × 0.42 m face cannot have an Altec-like area ratio: 2.3 against about 4.2. Two
  12-inch frames leave 26 mm of the width.
- No horn with ratio 3 or more fits the 2.00 m stack; ratio 4 does not fit under the soffit.
- A deeper horn-fronted box does not sit on the triangular base without overhang or large chamfers; at +129 mm
  of depth there is no chamfered solution.
- Rear access for the drivers (the Altec's method) is not available in a corner stack.
- An undivided triangular sub has a 128 Hz standing wave. The split is not optional.

## 12. Sources

- B&C 12NW100-8 product page (dimensions, weight, Sd): https://www.bcspeakers.com/en/products/lf-driver/12-0/8/12nw100-8
- Altec A7 listing giving 24 in deep, 30 in wide: https://reverb.com/item/98391682-altec-a7-voice-of-the-theater
- Altec 828 described as a short horn loading the woofer above 150 Hz (secondary, PDF found by search, not read
  in full): https://www.dastereo.ru/uploads/short-url/pLHR9ZKqNhX4w8oU9SSHBtcSxVD.pdf
- Altec A7 owner's manual (515-8G in an 828 cabinet): https://www.manualslib.com/manual/4787/Altec-Lansing-A7.html
- DIY A7 clone notes (no dimensions of use): https://tnt-audio.com/casse/altec_a7_clones_e.html
- In-repo: README Addenda 4–6; reports 13 (sub cabinet), 19 (low-mid simulations), 25 (practical review),
  27 and 31 (grilles and waveguides), 29 (front subs).
