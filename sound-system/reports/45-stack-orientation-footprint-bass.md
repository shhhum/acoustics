# 45 — Stack orientation: footprint, floor space and bass versus yaw angle

Date: 2026-12-10. Author: geometry/bass subagent (Claude, Fable 5.2), for the lead engineer. Owner: shhhum.
Question from the owner: *"find the optimum angle that this whole setup should be oriented, before we decide on
triangular / non-rectangular speakers."*
This report covers one part of that: what the yaw angle of the whole rigid stack does to **floor space, wall
space, the box shape it implies, the bass (28–100 Hz) and the 100 Hz hand-over**. Horn coverage versus angle is
another analyst's report.

Scripts, raw outputs and chart data: `scripts/followup7/footprint/`
(`geo.py` geometry, `bass.py` room model sweep, `handover.py`, `step0_control.py`, `make_chart.py`; outputs in
`out/`; `driver_positions_by_angle.json` = driver centres for other analysts; `chart_data.json` = angle versus
every metric).

**Labels.** [G] exact geometry from the stated box sizes. [C] computed with the study's room model. [E] estimate.
**Nothing here is measured.**

**Words used.** *Yaw*: the angle the stack faces, seen from above. 0° = facing straight down the room; 90° =
facing straight across the room along the front wall; 45° = facing the opposite rear corner region (the study's
assumption so far). *Baffle*: the front face that carries the drivers. *Seat-to-seat variation*: how much the
bass level differs between listening positions at one frequency (standard deviation, dB). *Worst-tenth deficit*:
how far the quietest tenth of positions sits below the average.

---

## 1. Verdict

1. **For floor space and for bass, a rectangular stack is best flat against a wall (0° or 90°) and worst at
   about 45°.** At 45° a rectangular base wastes 0.82 m² of floor per corner that nobody can use (0.52 m² sealed
   off behind it, 0.30 m² in two slivers beside it), against 0.04 m² at 0° or 90° [G]. Total floor taken per
   corner: 1.83 m² at 45° against 1.05 m² at 0°/90° — both corners together 3.65 against 2.11 m².
2. **Bass evenness does not depend on the angle at all.** Over 0–90°, seat-to-seat variation moves by 0.2 dB and
   the worst-tenth deficit by 0.4 dB [C]; the model resolves about ±1.5 dB. The quiet stripe 3.5–4.5 m from the
   front wall is there at every angle. **This is a flat (null) result and should be read as one.**
3. **Bass level depends on the angle a little, through distance from the corner.** At 30–60° the rectangular base
   holds the drivers 0.8–1.3 m from the walls instead of 0.4–1.1 m. Average level 28–100 Hz is 2.3–2.4 dB lower
   than at 0°/90° (1.4 dB lower at 28–50 Hz, 2.9 dB at 50–100 Hz), and the equalised maximum level ("flat max")
   is 1.7–1.8 dB lower (127.5 against 129.2–129.3 dB) [C]. This is only just above the model's resolution; the
   direction is reliable (it is ordinary corner loading and survives every sensitivity test, 1.7–2.8 dB), the
   size is not.
4. **How flat is the optimum?** On evenness: the whole range 0–90° is a tie. On level and floor area: 0–10° and
   80–90° are within 1 dB and 0.3 m² of the best; 30–60° is a flat-bottomed worst (within 0.25 dB and 0.1 m² of
   each other).
5. **Everything fits at every angle** [G]: the stack never reaches the front-wall recess (margin 0.55–1.41 m),
   never comes nearer than 1.31 m to a side opening, and passes under the side soffit with 0.155 m to spare.
   Wall space is therefore not what decides the angle.
6. **The hand-over at 100 Hz is not affected by the angle** [C]: 21-inch and 12-inch drivers share one baffle,
   so the path difference within a stack is 4–6 cm at the middle listener at every angle.
7. **What this means for the box-shape decision.** The tops want about 45° (report 35: 40–50°, tops alone).
   A rectangular stack at 45° pays for that with 0.8 m² of dead floor per corner and about 2 dB of bass level.
   A corner-filling box at 45° (five-sided: two wall faces of 1.23 m, a 1.41 m baffle, two short end faces of
   0.23 m; same floor area as the rectangle) removes both costs: baffle 0.42 m nearer the corner, reach into the
   room 1.25 m instead of 1.61 m, bass level and flat max back to the 0° values (+2.3 dB, +1.7 dB) [C, one case].
   **So the angle question and the shape question are the same question: if the coverage study confirms 40–50°,
   the non-rectangular box is what makes that angle free; if the stack stays rectangular, the footprint and bass
   argue for flat on a wall and the coverage has to justify the diagonal.**

---

## 2. Geometry by angle (rectangular base 1.41 × 0.717 m, 20 mm from both walls) [G]

Left stack; the right one is the mirror image. Lengths in m, areas in m².

| Yaw | Front wall used | Side wall used | Farthest point from corner | Baffle plane from corner | Sealed off behind | Floor taken (box + unusable) | of which wasted | Clear front wall between stacks | Margin to recess | Clearance to side opening |
|---|---|---|---|---|---|---|---|---|---|---|
| 0° | 1.43 | 0.74 | 1.61 | 0.74 | 0.02 | 1.05 | 0.04 | 3.38 | 0.72 | 2.17 |
| 5° | 1.49 | 0.86 | 1.66 | 0.86 | 0.10 | 1.19 | 0.18 | 3.27 | 0.66 | 2.05 |
| 10° | 1.53 | 0.97 | 1.70 | 0.98 | 0.19 | 1.32 | 0.31 | 3.17 | 0.62 | 1.94 |
| 15° | 1.57 | 1.08 | 1.72 | 1.09 | 0.27 | 1.44 | 0.43 | 3.11 | 0.58 | 1.83 |
| 20° | 1.59 | 1.18 | 1.74 | 1.20 | 0.34 | 1.55 | 0.54 | 3.06 | 0.56 | 1.73 |
| 25° | 1.60 | 1.27 | 1.74 | 1.28 | 0.40 | 1.65 | 0.64 | 3.04 | 0.55 | 1.64 |
| 30° | 1.60 | 1.35 | 1.72 | 1.36 | 0.45 | 1.72 | 0.71 | 3.04 | 0.55 | 1.56 |
| 35° | 1.59 | 1.42 | 1.70 | 1.41 | 0.49 | 1.78 | 0.77 | 3.07 | 0.56 | 1.49 |
| 40° | 1.56 | 1.48 | 1.66 | 1.44 | 0.51 | 1.81 | 0.80 | 3.12 | 0.59 | 1.43 |
| **45°** | 1.52 | 1.52 | 1.61 | 1.45 | 0.52 | 1.83 | 0.82 | 3.19 | 0.63 | 1.39 |
| 50° | 1.48 | 1.56 | 1.66 | 1.44 | 0.51 | 1.81 | 0.80 | 3.29 | 0.67 | 1.35 |
| 55° | 1.42 | 1.59 | 1.70 | 1.41 | 0.49 | 1.78 | 0.77 | 3.41 | 0.73 | 1.32 |
| 60° | 1.35 | 1.60 | 1.72 | 1.36 | 0.45 | 1.72 | 0.71 | 3.55 | 0.80 | 1.31 |
| 65° | 1.27 | 1.60 | 1.74 | 1.28 | 0.40 | 1.65 | 0.64 | 3.71 | 0.88 | 1.31 |
| 70° | 1.18 | 1.59 | 1.74 | 1.20 | 0.34 | 1.55 | 0.54 | 3.89 | 0.97 | 1.32 |
| 75° | 1.08 | 1.57 | 1.72 | 1.09 | 0.27 | 1.44 | 0.43 | 4.09 | 1.07 | 1.34 |
| 80° | 0.97 | 1.53 | 1.70 | 0.98 | 0.19 | 1.32 | 0.31 | 4.30 | 1.18 | 1.38 |
| 85° | 0.86 | 1.49 | 1.66 | 0.86 | 0.10 | 1.19 | 0.18 | 4.53 | 1.29 | 1.42 |
| 90° | 0.74 | 1.43 | 1.61 | 0.74 | 0.02 | 1.05 | 0.04 | 4.77 | 1.41 | 1.48 |

How the columns are defined:
- *Sealed off behind*: floor enclosed between the back of the box and the corner; cannot be reached.
- *Floor taken*: the box plus everything between it and the two walls (the sealed corner, the tapering slivers
  beside the end faces, the 20 mm gaps). The box alone is 1.011 m². *Wasted* = floor taken − box.
- *Margin to recess*: the recess starts 2.15 m from the side wall; positive = the stack stops short of it.
  The smallest margin is 0.55 m at 25–30°.
- *Clearance to side opening*: the opening starts 2.91 m from the front wall. Smallest 1.31 m at 60–65°.

**Soffit.** The stack top is 1.975 m; the side soffit underside is 2.13 m. Clearance 0.155 m at every angle —
confirmed, no clash. At every angle part of the stack is under the 1.0 m deep soffit. At 30–60° the horn mouth
centre is 1.01–1.05 m from the side wall, i.e. just outside the soffit edge; at 0° it is 0.73 m from the side
wall (under the soffit). Other analysts who model the soffit bounce should take the mouth position from
`driver_positions_by_angle.json`, not the 0.76 m used in reports 30 and 35: **with a 1.41 m wide rectangular
base at 45°, the horn mouth is 1.05 m from each wall, not 0.76 m.**

**Driver positions.** `driver_positions_by_angle.json` gives, per 5°, the centres of both 21-inch drivers, both
12-inch cones and the horn mouth for the left and right stacks (x from the left side wall, y from the front
wall, z up). Conventions: sources on the common baffle plane plus 0.04 m (this reproduces the study's "0.78 m
out from the wall" at 0°); 21-inch cone centre at 0.25 m height (study convention; the real height depends on
the box drawing — 0.49 m tested as a sensitivity); 12-inch cones at 1.185 m; horn mouth centre at 1.70 m.
Examples (left stack, x, y): 0° — 21s at (0.37, 0.78) and (1.08, 0.78), horn (0.73, 0.78); 45° — 21s at
(0.81, 1.30) and (1.30, 0.81), horn (1.05, 1.05); 90° — 21s at (0.78, 1.08) and (0.78, 0.37), horn (0.78, 0.73).

---

## 3. The box shape each angle implies [G]

Rule used: keep the floor area (1.011 m², so the same outer volume at the same height) and the direction the
baffle faces, but let the box back fill the corner. Two versions:

- **Triangle**: the two walls plus one baffle running wall to wall.
- **1.41 m-baffle polygon**: the baffle stays exactly 1.41 m (what two 21-inch drivers side by side need); its
  two ends are joined square to the nearest wall. Of all such shapes with the right area, the one reaching
  least far into the room is taken.

| Yaw | Triangle: leg on front wall | leg on side wall | baffle width | Polygon: shape | on front wall | on side wall | baffle plane from corner | farthest point from corner | Rectangle: farthest point | baffle plane |
|---|---|---|---|---|---|---|---|---|---|---|
| 0° | — (a strip) | — | — | rectangle | 1.41 | 0.72 | 0.72 | 1.58 | 1.61 | 0.74 |
| 10° | 3.39 | 0.60 | 3.44 | 4 sides (skewed trapezoid) | 1.39 | 0.85 | 0.84 | 1.52 | 1.70 | 0.98 |
| 20° | 2.36 | 0.86 | 2.51 | 4 sides | 1.33 | 1.00 | 0.94 | 1.42 | 1.74 | 1.20 |
| 30° | 1.87 | 1.08 | 2.16 | 4 sides | 1.22 | 1.18 | 1.02 | 1.31 | 1.72 | 1.36 |
| 35° | 1.70 | 1.19 | 2.07 | 5 sides | 1.18 | 1.26 | 1.04 | 1.26 | 1.70 | 1.41 |
| 40° | 1.55 | 1.30 | 2.03 | 5 sides | 1.21 | 1.25 | 1.03 | 1.25 | 1.66 | 1.44 |
| **45°** | 1.42 | 1.42 | 2.01 | 5 sides, symmetric | 1.23 | 1.23 | 1.03 | 1.25 | 1.61 | 1.45 |
| 50° | 1.30 | 1.55 | 2.03 | 5 sides | 1.25 | 1.21 | 1.03 | 1.25 | 1.66 | 1.44 |
| 55° | 1.19 | 1.70 | 2.07 | 5 sides | 1.26 | 1.18 | 1.04 | 1.26 | 1.70 | 1.41 |
| 60° | 1.08 | 1.87 | 2.16 | 4 sides | 1.18 | 1.22 | 1.02 | 1.31 | 1.72 | 1.36 |
| 70° | 0.86 | 2.36 | 2.51 | 4 sides | 1.00 | 1.33 | 0.94 | 1.42 | 1.74 | 1.20 |
| 80° | 0.60 | 3.39 | 3.44 | 4 sides | 0.85 | 1.39 | 0.84 | 1.52 | 1.70 | 0.98 |
| 90° | — (a strip) | — | — | rectangle | 0.72 | 1.41 | 0.72 | 1.58 | 1.61 | 0.74 |

(Every 5° and the polygon corner coordinates are in `out/geometry.txt` and `chart_data.json`. Corner-filling
shapes are drawn touching the walls; subtract the 20 mm gap when drawing.)

What the table says in words:

- **At 45°**, the pure triangle is right-isosceles with 1.42 m legs — but its baffle is 2.01 m wide, 0.6 m wider
  than the drivers need, and its sharp tips are thin, hard-to-use volume. The practical shape is the **five-sided
  box**: 1.23 m along each wall, a 1.41 m baffle, and two 0.23 m end faces square to the walls. Its baffle sits
  1.03 m from the corner (rectangle: 1.45 m) and nothing reaches farther than 1.25 m from the corner
  (rectangle: 1.61 m). It takes 1.01 m² of floor against the rectangle's 1.83 m².
- **At 35–55°** the shape is the same five-sided box, lopsided: one end face grows as the other shrinks
  (35°: 0.45 m and 0.02 m).
- **At 10–30° (or 60–80°)** one baffle end reaches a wall and the shape is a four-sided skewed box: for example
  at 20°, 1.33 m on the front wall, 1.00 m deep at the side wall and 0.52 m deep at the inner end. The triangle
  version becomes absurd (a 2.4–3.4 m leg).
- **At 0° and 90°** the corner-filling shape *is* the rectangle. No gain from a special shape.
- The gain from going non-rectangular is largest at 45° and falls to nothing at 0°/90°: floor recovered per
  corner 0.82 m² at 45°, 0.71 m² at 30°/60°, 0.43 m² at 15°/75°, 0.04 m² at 0°/90°.

Not checked here [E]: whether the low-mid box and the 0.46 m deep horn plus driver still fit above a five-sided
base (the base is 1.03 m deep on the centre line, so depth is not the limit; the end faces are), the internal
volume after bracing, and build cost. Those belong to the shape decision itself.

---

## 4. Bass, 28–100 Hz, by angle [C]

All four 21-inch drivers, in phase, equal level, at the positions each angle gives. 192 listening points
(8 × 8 positions × ear heights 0.3 / 0.9 / 1.6 m), 1 Hz steps. Subwoofers radiate equally in all directions at
these frequencies, so **only position matters**; the angle acts only by moving the drivers.

| Yaw | Average level, 28–100 Hz (dB) | 28–50 Hz | 50–100 Hz | Seat-to-seat variation (dB) | Worst-tenth deficit (dB) | Worst position (level re average, dB) | Flat max (dB) |
|---|---|---|---|---|---|---|---|
| A1 control | +1.2 | +2.7 | +0.6 | 6.2 | 11.9 | −10.9 | 128.8 |
| 0° | +1.7 | +2.9 | +1.1 | 6.2 | 11.9 | −11.2 | 129.2 |
| 5° | +1.2 | +2.6 | +0.5 | 6.3 | 12.1 | −12.0 | 128.9 |
| 10° | +0.7 | +2.4 | −0.1 | 6.3 | 12.0 | −13.0 | 128.6 |
| 15° | +0.3 | +2.2 | −0.6 | 6.3 | 12.1 | −13.4 | 128.2 |
| 20° | −0.1 | +1.9 | −1.1 | 6.4 | 12.1 | −12.3 | 128.0 |
| 25° | −0.4 | +1.8 | −1.4 | 6.4 | 11.9 | −12.2 | 127.8 |
| 30° | −0.6 | +1.6 | −1.6 | 6.3 | 11.9 | −11.7 | 127.6 |
| 35° | −0.7 | +1.6 | −1.7 | 6.3 | 11.9 | −11.5 | 127.5 |
| 40° | −0.7 | +1.5 | −1.8 | 6.3 | 11.9 | −11.5 | 127.5 |
| **45°** | −0.7 | +1.5 | −1.8 | 6.3 | 11.9 | −11.5 | 127.5 |
| 50° | −0.7 | +1.5 | −1.7 | 6.3 | 11.9 | −11.6 | 127.6 |
| 55° | −0.6 | +1.6 | −1.7 | 6.3 | 12.1 | −11.8 | 127.7 |
| 60° | −0.5 | +1.7 | −1.5 | 6.4 | 12.0 | −12.2 | 127.9 |
| 65° | −0.3 | +1.9 | −1.3 | 6.4 | 12.2 | −12.3 | 128.0 |
| 70° | −0.1 | +2.0 | −1.0 | 6.4 | 12.2 | −13.2 | 128.2 |
| 75° | +0.3 | +2.2 | −0.6 | 6.4 | 12.2 | −13.4 | 128.5 |
| 80° | +0.7 | +2.5 | −0.1 | 6.4 | 12.3 | −12.5 | 128.7 |
| 85° | +1.2 | +2.7 | +0.5 | 6.3 | 12.1 | −11.7 | 129.0 |
| 90° | +1.7 | +2.9 | +1.1 | 6.2 | 11.9 | −11.1 | 129.3 |
| 5-sided box at 45° | +1.6 | +2.9 | +1.1 | 6.3 | 12.0 | −11.2 | 129.2 |

- *Average level*: dB relative to the same drivers radiating into open half-space at 3 m (the study's "room
  gain"). Only differences between rows mean anything.
- *Worst position*: the single listening point with the lowest band-average level. At every angle it is a
  standing position 4.0–4.5 m from the front wall, 1.6 m from a side wall; for 28–50 Hz alone the worst point is
  always 3.5 m from the front wall (−17 to −18 dB). The same stripe as in reports 29/33 — it does not move.
- *Flat max*: the study's equalised maximum level (same method as report 29: 34 Hz tuning, cut-only EQ flat
  28–80 Hz, driver excursion limit). Limited at 80 Hz at every angle.

**Range over 0–90°:** average level 2.4 dB (28–50 Hz: 1.4 dB; 50–100 Hz: 2.9 dB); flat max 1.8 dB; seat-to-seat
variation 0.2 dB; worst-tenth deficit 0.4 dB. **Range over 30–60°:** 0.2 / 0.4 / 0.1 / 0.2 dB — nothing.

**Does the angle change the bass by more than the model can resolve (about ±1.5 dB)?**
Evenness: **no**, by a wide margin. Level and headroom: **marginally** — 1.8–2.4 dB between the extremes
(flat on a wall versus 30–60°), nothing within 30–60°.

**What drives the level difference (one variable at a time):**
- *Spinning the pair of drivers about a fixed point* (the 45° baffle centre, no translation): 0.2 dB change in
  level, 0.05 dB in variation. So the orientation of the pair as such does nothing.
- *Moving the stack* is the whole effect. The rectangular base at 45° stands its baffle 1.45 m from the corner;
  flat on a wall it is 0.74 m. Farther from the walls means the wall reflections arrive later and add less,
  increasingly so as frequency rises (hence 2.9 dB at 50–100 Hz but 1.4 dB at 28–50 Hz).
- *Confirmation*: the five-sided box at 45° puts the baffle 1.03 m from the corner and gets back +2.3 dB of
  level and +1.7 dB of flat max — the same as the rectangle at 0°. (One case, same model.)

**Sensitivities (range of average level over 0–90° / of variation / of worst-tenth deficit):**
21-inch cone at 0.49 m height: 2.6 / 0.3 / 0.6 dB. Acoustic centre at the middle of the box instead of the
baffle: 1.7 / 0.6 / 1.4 dB. Walls twice as absorptive: 1.7 / 0.4 / 0.8 dB. Walls half as absorptive:
2.8 / 0.3 / 0.6 dB. Finer grid (16 × 16, 768 points): 2.6 / 0.3 / 0.3 dB. The conclusion is the same in each.

---

## 5. The 100 Hz hand-over between the 21s and the 12s [C]

Direct sound only (no room), same method as report 29 section 5. Wavelength at 100 Hz is 3.43 m; a quarter
wavelength (where two equal sources start to lose noticeably when summed) is 0.86 m.

| Yaw | Path difference within one stack, 21s minus 12s: middle listener | 10th–90th percentile | Worst single position | All four subs against each 12-inch pair, after one common delay: worst tenth of positions |
|---|---|---|---|---|
| 0° | +0.04 m | −0.14 to +0.26 m | 0.70 m | −6.3 dB |
| 15° | +0.05 m | −0.13 to +0.28 m | 0.78 m | −6.0 dB |
| 30° | +0.06 m | −0.14 to +0.30 m | 0.83 m | −6.2 dB |
| 45° | +0.06 m | −0.14 to +0.31 m | 0.85 m | −5.8 dB |
| 60° | +0.05 m | −0.14 to +0.30 m | 0.83 m | −5.3 dB |
| 75° | +0.05 m | −0.15 to +0.28 m | 0.79 m | −5.0 dB |
| 90° | +0.04 m | −0.15 to +0.25 m | 0.70 m | −4.7 dB |

- **Confirmed: small, and the same at every angle.** Because both sets of drivers sit on one baffle, one above
  the other, turning the stack does not change their path difference. For 80 % of positions it stays within
  −0.15 to +0.31 m (−15° to +32° of phase at 100 Hz, under 0.4 dB of summation loss).
- The path difference is set by **height**, not angle: the 21s are near the floor, the 12s at 1.19 m. Lying
  listeners get the subs about 0.11 m early, standing listeners about 0.2–0.24 m late. The worst single position
  (0.70–0.85 m) is a standing listener closest to a stack; it grows slightly toward 45° only because the stack
  itself stands nearer the listening area. With the 21-inch cone at 0.49 m instead of 0.25 m the worst case
  drops to 0.50–0.62 m.
- The last column is the whole-system figure report 29 used. It is 5–6 dB at every angle and is set by the
  *other* stack's subs (6 m away across the room), which every front-corner layout shares. The 1.6 dB trend
  toward 90° is smaller than a direct-sound-only check can support; not a reason to choose an angle.

---

## 6. Method

- **Frame.** x along the front wall from the left side wall, y from the front wall, z up. Room 6.24 × 5.81 ×
  2.84 m (report 17).
- **Placement.** For each yaw the 1.41 × 0.717 m rectangle is rotated and slid until its bounding box touches
  the lines 20 mm off the side wall and 20 mm off the front wall. That position is unique. Areas by the shoelace
  formula on convex hulls (`geo.py`).
- **Bass model.** The study's modal room model, unchanged: files copied from `scripts/followup4/frontsubs/`
  (`fs.py`, `control/room.py`, `geom.py`, `box.py`, `part2_orig.py`). Rigid-walled box room with wall absorption
  and the two side openings folded in as damping; sources are points; levels at 28–100 Hz in 1 Hz steps.
- **One variable at a time.** (L0) control A1 → (L1) same model, rigid stack at 0° → (L2) yaw sweep with the
  stack pushed into the corner → (L3) driver pair spun about a fixed point → (L4) four sensitivities and a finer
  grid → (L5) five-sided box at 45°.

## 7. Control checks (run before any new result)

| Control | Recorded | Reproduced here |
|---|---|---|
| Report 29 step 0, exact geometry (layouts a, b, c: deficits, variation, decay 0.48 / 0.48 / 0.26 s, flat max 130.6 / 124.7 dB) | `followup4/frontsubs/out/step0_control_exact_geometry.txt` | byte-identical (`diff` clean) |
| Report 29 layout A1 at 28/35/40/45/50/60/80 Hz: worst-tenth deficit | 9.9 / 12.4 / 10.7 / 13.2 / 11.4 / 10.5 / 12.1 dB | 9.9 / 12.4 / 10.7 / 13.2 / 11.4 / 10.5 / 12.1 dB |
| A1 seat-to-seat variation | 5.1 / 5.5 / 6.0 / 7.0 / 6.0 / 4.9 / 6.7 dB | same |
| A1 flat max | 128.8 dB | 128.8 dB |
| Report 29 hand-over check, A1, tops on the corner sub, 110 Hz | offset −0.2 ms, spread −80…+82°, median −0.5 dB, worst tenth −5.7 dB, 18 % | same |

The rigid stack at 0° differs from A1 only in standing 0.13 m nearer the side wall: +0.5 dB average level,
+0.4 dB flat max, evenness unchanged — consistent with the direction of the main result.

## 8. Limits

- **Nothing is measured.** The wall absorption is an assumption (6 mm ply on rockwool, never measured); it
  changes the absolute numbers by several dB but not the comparison between angles (section 4, sensitivities).
- The room model is an empty box: no soffits, no cross beam, no recess, no people, no furniture, and the stack
  itself is not an obstacle. At 100 Hz the 1.4 m wide stack is 0.4 wavelengths across, so treating its drivers
  as points in an empty room is rough at the top of the band; treat 80–100 Hz figures as indicative.
- Resolution: about ±1.5 dB on figures pooled over positions (report 33); single-position figures move by more
  than that with the grid. Differences under about 1.5 dB are not narrated as differences.
- The 21-inch cone height (0.25 m) and the acoustic centre (0.04 m in front of the baffle) are conventions, not
  drawings. Tested: they do not change the conclusions.
- "Floor taken" counts every sliver between the box and the walls as lost. A sliver beside an end face is open
  to the room and could hold a cable run or a light, so the figure is an upper bound on lost *usable* floor; the
  "sealed off behind" column is the lower bound.
- The five-sided-box bass result is one case (45°) in the same model. It is a geometric consequence (same model,
  drivers nearer the corner), not an independent confirmation.
- This report says nothing about horn coverage, stereo overlap, the low-mid coverage, or sight lines versus
  angle. The overall optimum needs those; this report supplies the costs they have to be weighed against.
- The corner-filling shapes are defined by "same floor area, same baffle direction, 1.41 m baffle". Other rules
  (for example a deeper box with a narrower back) give other shapes; the trend with angle is the same.

## 9. Chart data

`scripts/followup7/footprint/chart_data.json`: per 5° — wall lengths used, reach, sealed/taken/wasted floor,
clearances, horn-mouth position, triangle and polygon dimensions and vertices, bass average level / variation /
deficit / worst position / flat max, hand-over path differences; plus the A1 control and the five-sided-box
case.
