# 48 — Practical review of the stack-orientation study (reports 44, 45, 46)

Date: 2026-12-10. Author: adversarial practical reviewer (venue designer / system tech role; Claude, Fable 5.2),
for the lead engineer. Owner: shhhum.
Question from the owner: *"find the optimum angle that this whole setup should be oriented, before we decide on
triangular / non-rectangular speakers."*

Reviewed: `reports/44-stack-orientation-coverage.md`, `45-stack-orientation-footprint-bass.md`,
`46-stack-orientation-second-model.md`. None of them was edited.

My scripts and outputs: `scripts/followup7/review/` — `review_geo.py` (+ `review_geo_out.txt`, `review_geo.json`),
`review_cov.py` (+ `review_cov_out.txt`, `review_cov.json`), `review_extra.py` (+ `review_extra_out.txt`),
`review_geo_lib.py`. (The files named `r*.py` and `rerun/` in the same folder belong to another reviewer; I did
not use or change them.)

**Labels.** [G] geometry from the stated box sizes, my own arithmetic. [C] computed with the study's coverage
model (report 35's `hmodel.py`, imported unchanged). [E] estimate. [M] from memory.
**Nothing in this study, including this review, has been measured.**

**Words used.** *Yaw*: the direction a box faces seen from above; 0° = straight down the room, 90° = across the
room along the front wall. *Base*: the two 21-inch sub boxes side by side, 1.41 × 0.717 m, 0.975 m tall.
*Top*: the low-mid box and the horn box above the base, footprint 0.70 × 0.717 m. *Rigid stack*: base and top
turned together as one block (what reports 44–46 assumed). *Five-sided base*: report 45's corner-filling shape.
*Spread*: standard deviation of level over the listening floor (dB); lower is more even. *Shared zone*: floor
where both tops are within 3 dB of each other. *Lobe exponent*: the coverage model's number for how fast the horn
gets quieter off its axis (1.0 slow, 1.3 the study's fit, 2.0 fast).

**Controls run before any new number** [C]: report 44 table 5.1 at 0 / 45 / 50 / 90° reproduced
(3.314 / 2.348 / 2.300 / 4.137 dB spread against 3.31 / 2.35 / 2.30 / 4.14; quiet tenth and shared zone also
match). Report 45 hand-over rows at 0° and 45° reproduced (+0.039 / 0.702 m and +0.056 / 0.845 m against
+0.04 / 0.70 and +0.06 / 0.85). The bass model of report 45 was **not** re-run by me.

---

## 1. Corrections and confirmations

1. **"The stack never reaches the front-wall recess" (45 §1.5, 44, 46) — CONFIRMED.** Recess starts 2.150 m from
   the side wall. Rectangular stack: margin 0.549 m at its smallest (25–30°), 0.626 m at 45°, 0.674 m at 50°.
   Five-sided base: 0.90 m [G]. Sight line (my addition, coarse 2-D check): averaged over the floor, the stacks
   hide at most 0.2 % of the recess width in any arrangement tried. The recess is not blocked, physically or
   visually.
2. **"Never nearer than 1.31 m to a side opening" (45 §1.5) — CONFIRMED.** 1.309 m at 65°, 1.386 m at 45°,
   1.349 m at 50°; five-sided base 1.66 m [G]. A passage wider than 1.3 m remains at every angle, so circulation
   through the openings does not choose the angle. Soffit clearance 0.155 m (1.975 against 2.13 m): CONFIRMED.
3. **"Floor taken per corner 1.83 m² at 45° against 1.05 m² flat on a wall" (45 §1.1) — CONFIRMED as arithmetic
   (1.825 / 1.058), CORRECTED as a cost.** Reports 44 and 45 disagree with each other (44 gives 1.51 / 1.01 m²)
   because they count different things: 44 counts only the pocket behind the box, 45 also counts the two wedges
   beside it and the 20 mm gaps. Counting instead the floor a standing person (a 0.5 m disc) cannot use [G]:
   **1.71 m² at 45° against 1.08 m² flat: the diagonal rectangle costs 0.63 m² per corner, 1.26 m² for both
   (3.5 % of the 36.3 m² room).** Report 45's 0.78 m² is the upper bound, report 44's 0.50 m² the lower bound.
4. **"Sealed off behind: 0.52 m² at 45°" (45) — CONFIRMED within 0.02 m².** 0.497 m² to the 20 mm gap lines,
   0.538 m² to the wall surfaces; 44 and 46 quote 0.50.
5. **"30–60° is a flat-bottomed worst for floor" (45 §1.4) — CONFIRMED.** Person-unusable floor is
   1.68–1.71 m² from 35° to 55°. Consequence the reports do not state plainly: **inside the acoustically flat
   range, floor space cannot choose between angles (0.03 m²). It can only choose between shapes.**
6. **Five-sided base dimensions "1.23 m on each wall, 1.41 m baffle, 0.23 m end faces, baffle 1.03 m and farthest
   point 1.25 m from the corner" (45 §3) — CONFIRMED** (1.228 / 0.231 / 1.032 / 1.250 m, area 1.011 m²) [G].
   Person-unusable floor 1.09 m², the same as a rectangle flat on a wall (1.08 m²).
7. **"Buildable in two door-sized pieces" — UNSUPPORTED in report 45 (it says build was not checked). My check
   [G], door opening 0.97 × 2.16 m (report 17):**
   - In one piece the five-sided base does **not** pass: its narrowest width is 1.03 m, and laid on its side it is
     0.975 m, both over 0.97 m. The pure triangle (1.42 m legs) does not pass either (1.01 m).
   - Split down the corner diagonal into two halves, one 21-inch driver each, it **does** pass: each half is
     0.73 m wide × 1.23 m long × 0.975 m tall, 0.24 m to spare in width. Each half has the same floor area as a
     rectangular sub (0.5055 m²).
   - Each half is a four-sided box with corners of 45° / 90° / 135° / 90°: the same number of panels as a
     rectangular box, two non-square joints, 12 % more side panel (3.20 m against 2.84 m), about 6 L more plywood
     out of 493 L gross [E, 18 mm ply]. The port and tuning must be re-simulated for the new shape. Depth behind
     the baffle is 0.68 m at the driver centre and 0.42 m at the shallow edge of the cut-out; a 21-inch driver is
     about 0.25–0.30 m deep [M], so it fits — check against the driver drawing.
   - **At exactly 45° the two halves are mirror images: two shapes to build. At any other angle (report 45's
     lopsided versions at 35–55°) there are four different boxes.** That is the only joinery reason to prefer one
     angle inside the flat range, and it points to exactly 45°.
   - Not known: the clear width of the door with its frame (0.97 m is the opening), and whether a 1.23 m long
     box can turn in the approach. Measure both before cutting.
8. **"Depth is not the limit for the top on the five-sided base; the end faces are" (45 §3) — CORRECTED.** Depth
   is the limit. The base is 1.03 m deep on its centre line but only 0.682 m deep where the top's back corners
   sit (0.35 m off centre), and the top is 0.717 m deep. Flush with the baffle, the top's back corners would be
   5 mm *inside the wall*. The top must stand 35 mm proud of the base's baffle (or lose its back corners) [G].
   A 0.70 × 0.717 m top at 45° cannot have its mouth closer than **0.77 m** to each wall, whatever is under it.
9. **"A corner-following box could bring the mouth to roughly 0.6–0.8 m" and the 0.8 dB gain for 1.03 → 0.55 m
   (46 §6, summary) — CORRECTED.** With the present top box the reachable position is 0.77 m (item 8), not
   0.55 m. The gain to quote is the 1.03 → 0.76 m row of 46's own table (2.83 → 2.32 dB, 0.5 dB), or 0.42 dB in
   report 44's model. 0.55 m needs a narrower or shallower top box, which nobody has designed.
10. **"The horn mouth is 1.05 m from each wall at 45°" (45 §2) against "1.03 m" (44, 46) — CORRECTED: 1.026 m**
    is the centre of the mouth plane; 1.054 m is report 45's acoustic-centre convention (0.04 m in front).
    Immaterial to any result.
11. **"The recommendation survives a 66° horn" (44 §5.4, 46 §6) — CONFIRMED** [C]. With a 66° horn the most even
    angle is 55°; 45° is 0.10–0.21 dB worse than that and 50° is 0.00–0.09 dB worse, across four wall
    reflectances. All ties.
12. **"Wall absorption does not move the optimum" (46) / "shifts it about 5°" (44) — CONFIRMED** [C]. From very
    dead walls (reflectance 0.05) to live walls (0.8) the most even angle stays at 50–55°; it never moves more
    than 5°. Shared zone does not depend on the walls at all (it is direct sound).
13. **"45° is 0.6 dB off the best for the fast-roll-off lobe" (44 §5.5) — CORRECTED for the combined case.**
    Reports 44 and 46 changed one assumption at a time. With a 66° horn *and* the fast roll-off together, 45° is
    0.78–0.84 dB off the best evenness, 50° is 0.4–0.5 dB off, 55° is 0.1–0.2 dB off — but 55° gives up 2.6 m²
    of shared zone against 45° (12.7 → 10.1 m²) [C]. In that corner of the assumptions no angle passes both
    tests; the study's own fit (exponent 1.3) says this corner is the less likely one.
14. **"Flat range 40–55°" (44, 46) — CONFIRMED, with a sharper statement** [C, 36 combinations of horn width
    66/73/80°, lobe exponent 1.0/1.3/2.0, wall reflectance 0.05 / project / 0.5 / 0.8, all on the same floor
    cells]. Number of combinations in which an angle is within 0.3 dB of the best spread **and** within 3 m² of
    the best shared zone, rigid rectangular stack: 35° 16, 40° 23, **45° 24, 50° 24**, 55° 11, 60° 8, 30° and
    below 0, 65° and above ≤ 2. The 12 failures at 45° and 50° are all the fast-roll-off lobe. 45° and 50° cannot
    be told apart; 40° and 55° are each weaker on one side.
15. **"How deep the horn sits in the corner matters more than the angle inside the flat range" (46 §1.7) —
    CONFIRMED with the other model; "a weak argument" (44 §1.6) — CORRECTED, it is understated** [C]. On
    identical cells, moving the mouth from 1.03 m to 0.75 m from the walls improves the spread by 0.28–0.79 dB
    (median 0.42 dB) in all 36 combinations and the quiet tenth by 0.3–1.3 dB. Turning the rigid stack from 45°
    to 50° changes the spread by −0.07 to +0.44 dB (median +0.06 dB). Position beats angle in every combination.
16. **The assumption that base and top must turn together (all three reports) — UNSUPPORTED as a constraint.**
    The reports' own results say only the horn cares which way it faces: turning the sub pair about a fixed point
    changes the bass by 0.2 dB (45 §4); the low-mid pair is flat from 0° to 55° (44 §5.6). The floor and bass
    costs of 45° come entirely from turning a 1.41 m wide *rectangular base* with the horn. An arrangement none of
    the three examined — **base flat on a wall, top turned 45° above it, everything rectangular** — is in §3.
17. **"A non-rectangular box makes 40–50° cost-free" (45 §1.7) — CONFIRMED, but it is not the only way and not
    the cheapest** (item 16, §3).
18. **Bass figures of report 45 (2.3 dB lower level and 1.7 dB lower maximum at 30–60°; evenness a tie) — NOT
    RE-RUN here.** The geometry behind them checks: mean distance from a 21-inch driver centre to its nearest
    wall is 0.55 m flat on a wall, 0.78 m for the rectangle at 45°, 0.50 m for the five-sided base [G]. The
    direction is ordinary corner loading; the size (about 2 dB, at the model's resolution) is for the physics
    reviewer.
19. **"±5° build tolerance does not matter" (44 §1.3, 46 §1.6) — CONFIRMED** by item 14 (40°, 45°, 50° all pass
    in the same combinations except one).

---

## 2. The checks the brief asked for

### 2.1 Does the recommended angle block anything?

No (items 1, 2). At 45° the rectangular stack uses 1.52 m of each wall and leaves 3.19 m of front wall clear
between the stacks; at 50° it is 1.48 m of front wall, 1.56 m of side wall, 3.29 m clear. The five-sided base
uses 1.25 m of each wall and leaves 3.74 m clear.

### 2.2 Floor cost against the alternatives [G] (`review_geo_out.txt`, section C)

Per corner. "Person-unusable" = the boxes plus every bit of floor a 0.5 m wide person cannot get into.

| Arrangement | Person-unusable floor (m²) | Front wall used (m) | Side wall used (m) | Clear front wall between stacks (m) | Margin to recess (m) | Clearance to opening (m) | Horn mouth from each wall (m) | 21-inch centres to nearest wall (m) |
|---|---|---|---|---|---|---|---|---|
| Rigid rectangle, 0° | 1.08 | 1.43 | 0.74 | 3.38 | 0.72 | 2.17 | 0.72 / 0.74 | 0.55 |
| Rigid rectangle, 40° | 1.70 | 1.56 | 1.48 | 3.12 | 0.59 | 1.43 | 1.02 | 0.77 |
| **Rigid rectangle, 45°** | **1.71** | 1.52 | 1.52 | 3.19 | 0.63 | 1.39 | 1.03 | 0.78 |
| Rigid rectangle, 50° | 1.70 | 1.48 | 1.56 | 3.29 | 0.67 | 1.35 | 1.02 | 0.77 |
| Rigid rectangle, 55° | 1.68 | 1.42 | 1.59 | 3.41 | 0.73 | 1.32 | 1.01 | 0.76 |
| Rigid rectangle, 90° | 1.08 | 0.74 | 1.43 | 4.77 | 1.41 | 1.48 | 0.74 / 0.72 | 0.55 |
| **Five-sided base at 45°**, top 35 mm proud | **1.09** | 1.25 | 1.25 | 3.74 | 0.90 | 1.66 | 0.77 | 0.50 |
| **Base flat on the front wall, top turned 45°** | **1.08** | 1.43 | 0.74 | 3.38 | 0.72 | 2.17 | 0.77 | 0.55 |
| Base flat on the side wall, top turned 45° | 1.08 | 0.74 | 1.43 | 4.77 | 1.41 | 1.48 | 0.77 | 0.55 |
| Addendum 5 layout (corner sub at 45°, second sub flat beside it) | 1.42 | 1.73 | 1.03 | 2.78 | 0.42 | 1.88 | 0.78 | 0.76 |

- The rigid rectangle at 40–55° costs 0.6 m² per corner more than any of the three arrangements in bold or
  below them, and holds the subs 0.2–0.3 m further from the walls.
- The five-sided base and the flat base with a turned top cost the same floor and put the horn in the same
  place. They differ in which wall they use and in joinery.

### 2.3 Is the non-rectangular shape buildable in two door-sized pieces?

Yes, as two mirror-image halves, only at exactly 45°, and not in one piece (item 7). The top needs a 35 mm
step forward or clipped back corners (item 8).

### 2.4 66° horn; more or less absorbent walls [C] (`review_cov_out.txt`)

Rigid rectangular stack, lobe exponent 1.3, spread in dB on identical floor cells:

| Horn width, walls | 35° | 40° | 45° | 50° | 55° | 60° | Best | 45° off best | 50° off best |
|---|---|---|---|---|---|---|---|---|---|
| 66°, very dead (0.05) | 2.93 | 2.80 | 2.66 | 2.56 | 2.56 | 2.68 | 55° | 0.10 | 0.00 |
| 66°, project walls (0.12–0.16) | 2.77 | 2.65 | 2.52 | 2.42 | 2.40 | 2.49 | 55° | 0.12 | 0.02 |
| 66°, walls 0.5 | 2.37 | 2.28 | 2.16 | 2.04 | 1.98 | 2.02 | 55° | 0.18 | 0.06 |
| 66°, live (0.8) | 2.15 | 2.07 | 1.95 | 1.83 | 1.74 | 1.74 | 55° | 0.21 | 0.09 |
| 80°, very dead | 2.46 | 2.40 | 2.35 | 2.34 | 2.40 | 2.53 | 50° | 0.01 | 0.00 |
| 80°, project walls | 2.32 | 2.26 | 2.21 | 2.20 | 2.24 | 2.35 | 50° | 0.02 | 0.00 |
| 80°, walls 0.5 | 1.97 | 1.91 | 1.85 | 1.81 | 1.82 | 1.90 | 50° | 0.04 | 0.00 |
| 80°, live | 1.77 | 1.71 | 1.64 | 1.59 | 1.58 | 1.64 | 55° | 0.06 | 0.01 |

The recommendation survives both doubts. The only thing that breaks it is a horn that is narrow **and** falls
off fast outside its beam (item 13): then 55–60° is 0.8 dB more even than 45°, at the price of stereo overlap.

With the mouth at 0.75 m instead of 1.03 m, 45° passes both tests in 31 of 36 combinations and 50° in 32
(rigid rectangle: 24 and 24). A horn deeper in the corner is also less sensitive to the angle.

### 2.5 Is the optimum flat enough to choose on floor and joinery grounds?

Yes for the angle, and the answer is then trivial: floor does not vary inside 40–55° (item 5); joinery says
exactly 45° if the base is five-sided (item 7), and says nothing if everything is rectangular. The decision that
floor and joinery really do make is the *shape*, and there the study's 2 dB of bass and 0.4–0.5 dB of evenness
both point the same way as the 0.6 m² of floor: do not stand a 1.41 m rectangle on the diagonal.

---

## 3. The arrangement nobody examined: flat base, turned top

All boxes stay rectangular. The 1.41 m base stands flat against the front wall (or the side wall); the 0.70 ×
0.717 m top is turned 45° on it and pushed into the corner.

| | Rigid rectangle 45° | Five-sided base 45° | Flat base + turned top |
|---|---|---|---|
| Person-unusable floor per corner [G] | 1.71 m² | 1.09 m² | 1.08 m² |
| Horn mouth from each wall [G] | 1.03 m | 0.77 m | 0.77 m |
| Bass, flat max (report 45's table, not re-run) | 127.5 dB | 129.2 dB (one case) | 129.2 dB (= its 0° row; 129.3 for 90°) |
| 100 Hz hand-over, path difference within a stack: median / worst [G, my calculation] | +0.06 / 0.85 m | not run | +0.10 / 0.75 m |
| Sub boxes to build | 4 identical rectangles | 2 + 2 mirror-image four-sided boxes | 4 identical rectangles |
| Passes the 0.97 m door | yes | yes, in halves only | yes |
| Horn can be re-aimed after the build | yes (whole stack) | yes (top only, 35–55° stays within 1.02 m of both walls) | yes (top only) |
| Sub position can be changed after the build | yes | no | yes |

What it costs: the turned top overhangs the front of the base by a **0.285 m prow** (0.08 m², 16 % of the top's
footprint) between 0.975 m and 1.975 m above the floor [G]. The top's centre is still over the base, so the
overhang does not tip it, but a sharp corner at chest-to-head height needs a guard, a rounded edge or a small
filler below it. Turning only a small horn box (0.62 × 0.50 m [E]) cuts the overhang to 0.075 m, but then the
12-inch pair faces 0° while the horn faces 45°; their overlap at the 400 Hz crossover has not been modelled, so
I do not recommend that version without a check.

What is not known for this arrangement: the bass figure is taken from report 45's 0° row, not from a run of this
exact layout; the base's top surface beside the turned top (a 0.7 m shelf at 0.975 m) and the prow are not in any
model; whether the owner accepts the look.

---

## 4. Decision I would give the owner

**Aim the horns at 45° (anything from 40° to 55° is the same within what the models can tell), and do not turn
the bass boxes with them: keep the sub base as plain rectangles flat against a wall with the top turned on it,
or — if a single clean block matters more than simple joinery — build the five-sided base at exactly 45° in two
mirror-image halves. Either one gives back about 0.6 m² of floor per corner, about 2 dB of bass and about
0.4 dB of evenness that a rigid rectangular stack on the diagonal gives away, so the rigid rectangle at 45° is
the one option to drop.**

Order of work that follows: build one top first (it is the same rectangular box in every option), measure it,
and only then cut any non-rectangular wood.

**The single measurement on the first built top that settles the angle:** its horizontal off-axis level,
averaged 1–4 kHz, at **60° off axis** relative to on axis (outdoors or time-gated, 2 m, also note 45°).
- 13 dB down or less (the study's fitted lobe gives about 11 dB for a 73° horn, 13 dB for a 66° horn): keep 45°.
- 16 dB down or more (the fast-roll-off lobe gives 16–20 dB): turn the top to 50–55°.
- In between: 50°.
In the two recommended arrangements this is a turn of the top box alone, by hand, on a base that stays put.
[Thresholds are the coverage model's lobe formula at 60°; they are a decision rule, not a measured fact.]

---

## 5. Limits of this review

- Nothing is measured. All coverage numbers come from one model (report 35's); I re-ran it with combined
  assumptions but did not write a third model. Report 46's independent model was read, not re-run.
- The 36-combination grid scores every case on report 44's common floor (≥ 1 m from a mouth). The five-sided and
  flat-base arrangements free floor close to the stack, where people would then stand; that part of the
  position gain may be given back (the caveat report 46 already makes).
- "Person-unusable floor" uses a 0.5 m disc on a 1 cm raster (±0.01 m²). A different person size shifts all
  rows together.
- The sight-line check is two-dimensional and coarse; it is enough to say "not blocked", no more.
- Door: 0.97 × 2.16 m is the opening size in report 17. Frame, threshold and approach were not available.
- Joinery cost, port redesign and net volume of the four-sided sub halves are estimates [E]; the driver depth
  is from memory [M].
- The bass model was not re-run (item 18). The flat-base figure is report 45's own 0° / 90° row.
- The prow overhang, the shelf beside the turned top and the cabinet's shadow are not in any acoustic model.
