# 44 — Which way should the whole corner stack face? Mid/high and low-mid coverage versus stack angle

Date: 2026-12-10. Author: coverage-modelling subagent (Claude, Fable 5.2), for the lead engineer. Owner: shhhum.
Question from the owner: *"find the optimum angle that this whole setup should be oriented, before we decide on
triangular / non-rectangular speaker boxes."*
This report covers the **horn (400 Hz up) and the low-mid cone pair (200–400 Hz)**. The subs are not in it.

Scripts, raw output and chart data: `scripts/followup7/coverage/`
(`orient.py` library, `control7.py` + `control7_out.txt`, `run_all.py` + `run_all_out.txt`, `results.json`,
`chart_data.json` = angle versus every metric, `hmodel.py` = unmodified copy of the report 35 model).

**Everything here is computed [C]. Nothing is measured.** The coverage model is good to about ±2 dB off axis
(report 35). Evenness differences below about 0.3 dB were treated as ties in report 35 and are treated as ties here.

**Angle convention** (same as report 35 "toe-in"): 0° = the stack faces straight down the room, parallel to the
side walls. 90° = it faces across the room along the front wall. 45° = along the diagonal (current design).

---

## 1. Verdict

1. **Best angle: 45–50°. Keep 45°.** With the whole stack rotated and pushed into the corner, the model's
   most even coverage is at 50° and the largest shared zone is at 40°. 45° is inside the tie band of every
   metric. Nothing in this model argues for moving off 45°.
2. **The optimum is flat in the middle and steep at the sides.**
   - 40–55°: all metrics within ties (evenness changes by 0.15 dB, the quietest tenth by 0.4 dB).
   - 35–60°: evenness still within 0.3 dB of the best, but the shared zone shrinks at the 55–60° end
     (18 → 13.5 m²).
   - Below about 30°: the shared zone collapses (18.4 m² at 40°, 14.0 at 30°, 6.7 at 20°). Most of the floor
     would hear one top only.
   - Above about 65°: evenness, the quiet tenth and front-wall spill all get worse by clear steps
     (about 0.3 dB of spread and 0.6 dB of quiet-tenth level per 5°).
   - 0° and 90° are both clearly bad: spread 3.3 and 4.1 dB against 2.3 dB; quiet tenth 3 to 4 dB lower;
     a quarter to a third of the horn's power lands first on the near side wall (0°) or the front wall (90°).
3. **A build or placement tolerance of ±5° around 45° does not matter.** ±10° is still inside the model's
   resolution for evenness, but costs shared zone on either side.
4. **What drives it** (section 5): the angle the floor subtends from the corner (evenness), the overlap of
   the two beams (shared zone), and how much of the beam grazes the near side wall or the front wall.
   The position shift that comes with rotating a rectangular base matters less than the aim itself.
5. **The low-mid cone pair does not constrain the angle** between 0° and about 55°. It gets worse above 60°.
   So it agrees with 45° and rules out nothing the horn has not already ruled out.
6. **For the triangular-box decision.** The rectangular 1.41 m base puts the horn mouth 1.03 m from each wall
   at 45°, not the 0.76 m assumed in reports 30 and 35. On the same floor that costs about 0.4 dB of spread and
   0.5 dB of quiet-tenth level against a mouth at 0.76 m (section 4). That is small: it is at the edge of the tie
   threshold. It is the only coverage argument for a box shape that lets the horn sit deeper in the corner,
   and it is a weak one. The rectangular base also leaves a 0.50 m² dead triangle behind it at 45°.

**Biggest uncertainty:** the shape of the horn's off-axis roll-off (how fast level falls outside the nominal
angle). With a slower roll-off the optimum is flat from 15° to 50°; with a faster one it is a sharp optimum at
55–60°. The real width (66–80°) and the wall absorption shift the best-evenness angle by another 5°.
Across every variant tried, the best-evenness angle lies between 40° and 60° and the best shared-zone angle
between 35° and 45°. 45–50° is the only range inside all of them.

---

## 2. Terms

- **Yaw / stack angle**: the direction the whole rigid stack faces, as above.
- **sd (spread)**: standard deviation of level over the listening floor, in dB. Lower = more even.
- **Quiet tenth**: the level that the quietest 10 % of positions fall below, relative to the floor average.
  Closer to zero = fewer weak spots.
- **Shared zone**: the floor area where the direct sound of the two tops is within 3 dB of each other, so a
  listener hears both (stereo). Given in m², averaged over the three ear heights.
- **Near side wall**: for the left stack, the left side wall. **Front wall**: the wall behind the stacks.
- **Opening level**: direct sound plus floor bounce at a side opening, relative to the floor average.
  Lower = less sound leaving the room.
- **Tie**: a difference smaller than the model can resolve.

---

## 3. Method

**Model.** `hmodel.py` from report 35, unchanged: for each top the direct path plus floor, ceiling and one wall
bounce (25 paths), added as energy; five octave bands from 500 Hz to 16 kHz, A-weighted pink noise; room
6.24 × 5.81 × 2.84 m; reflectances floor 0.90, ceiling 0.50, walls 0.12–0.16. Horn lobe shape exponent 1.3,
mouth 0.575 × 0.505 m, centre 1.70 m high, tilt 10° down. `orient.py` adds an explicit source position.

**Stack geometry [C from the brief's dimensions].** Footprint = the sub base, 1.41 m wide × 0.717 m deep,
rotated and pushed into the corner until it is 20 mm from both walls. The horn mouth and the cone pair are
taken at the centre of the front face (flush with it; the horn is 460 mm deep in a 717 mm box, so this is an
assumption). The two stacks are mirror images.

| Stack angle | 0° | 15° | 30° | 45° | 60° | 75° | 90° |
|---|---|---|---|---|---|---|---|
| Mouth from the side wall (m) | 0.73 | 0.89 | 0.99 | 1.03 | 0.99 | 0.90 | 0.74 |
| Mouth from the front wall (m) | 0.74 | 0.90 | 0.99 | 1.03 | 0.99 | 0.89 | 0.73 |
| Dead triangle behind the base (m², per corner) | 0 | 0.25 | 0.43 | 0.50 | 0.43 | 0.25 | 0 |
| Floor taken, base + triangle (m², per corner) | 1.01 | 1.26 | 1.44 | 1.51 | 1.44 | 1.26 | 1.01 |
| Furthest point along the front wall (m) | 1.43 | 1.57 | 1.60 | 1.52 | 1.35 | 1.08 | 0.74 |
| Furthest point down the room (m) | 0.74 | 1.08 | 1.35 | 1.52 | 1.60 | 1.57 | 1.43 |

The base stays clear of the front-wall recess (starts at 2.15 m) and of the side openings (start at 2.91 m) at
every angle.

**Listening floor.** 0.2 m grid; ears at 0.3 m (lying), 0.9 m (seated), 1.6 m (standing), pooled unless stated.
Three floor definitions, to check that the answer does not depend on one:
- *Stack floor* (main): at least 0.3 m from walls, at least 1.0 m from either horn mouth, minus the cabinet,
  a 0.3 m strip around it and the triangle behind it. 25.4–27.0 m² depending on the angle.
- *Common floor*: the cells that are in the stack floor at every angle (25.4 m²). Identical cells at every angle.
- *Central zone* (report 35): at least 1.5 m from the front wall, 0.8 m from the rear wall, 0.5 m from the sides.

**Steps, one change at a time.**
- A: rotate the aim only, at the fixed point report 35 used (0.76 m from each wall).
- Ladder at 45°: move the mouth to where the real base puts it; then change the floor definition.
- B: rotate the whole stack; the mouth follows the footprint.
- C: B for horn widths 66°, 73°, 80° (vertical 55°) and per ear height.
- D: B for the low-mid cone pair at 200 and 400 Hz.

**Low-mid model (D).** Two rigid pistons (cone area 531 cm² each), centres 0.335 m apart side by side (as report
36's hand-over script), centre 1.185 m high, no tilt. Times a simple cabinet term so that the rear is 5 dB down at
200 Hz and 12 dB down at 400 Hz [E — an estimate, not a calculation]; also run with no cabinet term. One
third-octave band each at 200 and 400 Hz, wall reflectance 0.11 (project wall model) and 0.5 (what-if).
Because walls 0.7–1.0 m away are within about one wavelength at these frequencies, a second version adds each
top's own reflections with phase (coherent sum), averaged over the third-octave.

---

## 4. Control check (run before any new result)

`control7_out.txt` [C]:

| Control | Recorded | Reproduced here |
|---|---|---|
| Report 35 baseline, 45°, best tilt, spread: 70×55 / 80×60 / 90×60 | 2.14 / 1.98 / 1.87 dB | 2.1404 / 1.9774 / 1.8728 dB |
| Report 35 toe-in row, 70×55, 20–60° | 2.46 2.24 2.19 2.16 2.14 2.17 2.26 2.44 | same to 0.004 dB (rounding) |
| My evaluation with an explicit position against `hmodel.metrics` (spread, mean, quiet tenth, shared zone, direct-to-reflected) | — | identical (< 10⁻⁹) |
| My opening level and first-surface power shares against `hmodel` | — | identical (opening); ≤ 0.0001 (power) |
| `hmodel.py` copy against the original | — | byte-identical |
| Report 26 aiming control (`followup4/aiming/control.py`) | 0.0000 dB | still passes, 0.0000 dB |
| Footprint: nearest corner to each wall at every angle | 0.020 m | 0.020 m |

**Ladder at 45°** (73×55 horn, tilt 10° down). Each row changes one thing.

| Step | Spread (dB) | Quiet tenth (dB) | Shared zone | Opening level (dB) |
|---|---|---|---|---|
| 1. Report 35 point (0.76 m), report 35 floor | 2.10 | −3.0 | 18.2 m² | −5.3 |
| 2. Mouth moved to 1.03 m (real base), same floor rule | 2.43 | −3.5 | 17.4 m² | −5.6 |
| 3. As 2, floor also excludes cabinet and dead triangle | 2.35 | −3.3 | 17.3 m² | −5.6 |
| 5. Report 35 point, on the common floor | 1.94 | −2.8 | 17.9 m² | −5.1 |
| 4. Mouth at 1.03 m, on the common floor | 2.35 | −3.3 | 17.3 m² | −5.6 |

Reading: on identical floor cells, the 0.38 m that the wide base pushes the mouth out along the diagonal costs
0.41 dB of spread and 0.5 dB of quiet-tenth level (rows 5 → 4). The extra positions hurt are those beside the
stack along both walls, which end up further off the horn's axis. The floor-definition change is worth 0.08 dB.

---

## 5. Results

### 5.1 Table by angle — whole stack, 73×55 horn, tilt 10° down, stack floor (step B) [C]

| Angle | Spread sd (dB) | Quiet tenth (dB re mean) | Mean level (dB re on-axis 1 m) | Shared zone (m²) | Power to near side wall | Power to front wall | Opening level (dB re mean) | Direct / wall+ceiling (dB) |
|---|---|---|---|---|---|---|---|---|
| 0° | 3.31 | −6.2 | −11.4 | 4.9 | 25.3 % | 0.5 % | +0.2 | 6.5 |
| 10° | 2.97 | −5.3 | −10.6 | 5.5 | 14.1 % | 0.7 % | −2.2 | 7.3 |
| 20° | 2.74 | −4.2 | −10.2 | 6.7 | 7.8 % | 0.9 % | −4.2 | 7.7 |
| 30° | 2.62 | −3.6 | −9.9 | 14.0 | 4.3 % | 1.4 % | −5.5 | 8.1 |
| 35° | 2.54 | −3.6 | −9.8 | 17.1 | 3.2 % | 1.8 % | −5.8 | 8.3 |
| 40° | 2.45 | −3.5 | −9.8 | **18.4** | 2.4 % | 2.3 % | −5.8 | 8.5 |
| **45°** | 2.35 | −3.3 | **−9.7** | 17.3 | 1.8 % | 3.0 % | −5.6 | **8.5** |
| 50° | **2.30** | **−3.1** | −9.8 | 15.6 | 1.4 % | 4.0 % | −5.2 | 8.5 |
| 55° | 2.31 | −3.1 | −9.9 | 14.3 | 1.1 % | 5.2 % | −4.8 | 8.4 |
| 60° | 2.43 | −3.4 | −10.0 | 13.5 | 0.9 % | 6.9 % | −4.4 | 8.3 |
| 70° | 2.93 | −4.6 | −10.3 | 12.6 | 0.6 % | 12.0 % | −4.3 | 7.9 |
| 80° | 3.57 | −5.9 | −10.9 | 12.4 | 0.5 % | 20.5 % | −5.0 | 7.5 |
| 90° | 4.14 | −7.0 | −11.7 | 12.5 | 0.4 % | 33.6 % | −6.0 | 6.7 |

"Power to" = share of one top's radiated power whose first surface is that wall (1° ray cast, empty room).
The part of that power that is inside the horn's nominal −6 dB beam: near side wall 21 % of the beam at 0°,
7 % at 10°, 2 % at 20°, none from 25° to 60°; front wall 3 % at 70°, 13 % at 80°, 32 % at 90°.

### 5.2 Best angle and flat range per metric (same case) [C]

| Metric | Best angle | Within 0.5 dB of best | Within model resolution | Value at 45° |
|---|---|---|---|---|
| Spread sd | 50° (2.30 dB) | 20–65° | 35–60° (0.3 dB tie); 45–55° within 0.1 dB | 2.35 dB |
| Quiet tenth | 50° (−3.1 dB) | 30–60° | 15–70° (2 dB) | −3.3 dB |
| Shared zone | 40° (18.4 m²) | — | 35–50° (within 3 m²) | 17.3 m² |
| Power to near side + front wall | 40° (4.7 %) | — | 25–55° (within 3 points) | 4.8 % |
| Opening level | 90° (−6.0 dB) and 35–45° (−5.8 dB) | 35–45°, 90° | 20–90° (2 dB) | −5.6 dB |
| Direct / wall+ceiling | 45° (8.5 dB) | 30–65° | 5–90° (2 dB) | 8.5 dB |
| Mean level | 45° (−9.7 dB) | 20–65° | 0–90° (2 dB) | −9.7 dB |

The range common to every row at its tighter tolerance is **45–50°**. At the model's resolution it is **35–50°**
(the shared zone sets the upper end, evenness the lower end).

**Other floor definitions.** Common floor: best spread 50°, within 0.3 dB 30–60°; shared zone best 40°
— no change. Central zone only: best spread moves to 20° (1.72 dB against 2.10 dB at 45°), but the shared zone
there is 3.4 m² against 12.9 m². This is the same trade report 35 found and rejected: each top covers its own
half and most people hear one top.

### 5.3 What drives the result

- **Aim against the floor's angular span (largest effect).** Step A (aim only, fixed point) already gives the
  whole shape: best spread at 45° (2.10 dB), within 0.3 dB from 30° to 55°, 3.4 dB at 0° and 4.1 dB at 90°.
  From the corner the floor spans about 90°; aimed along a wall, half the beam is spent on that wall and the
  far half of the floor is 50–90° off axis.
- **Beam overlap (shared zone).** Needs both beams to cross the middle of the room. It rises steeply between
  20° and 35°, peaks at 40°, and falls slowly above 50°.
- **Wall grazing.** Below 25° the beam itself hits the near side wall; above 65° it hits the front wall.
  Between 25° and 65° neither wall is inside the −6 dB beam, and the spill is 5–8 % of the power.
- **Openings.** At small angles each top fires along its own side wall into its own opening (at 0° the opening
  is as loud as the floor average). At large angles each top fires across into the opposite opening. The two
  cross over near 35–40°, which is where the opening level is lowest. From 20° to 90° it changes by less than
  2 dB, so this is not a deciding effect.
- **Position moving with the angle (small effect).** On identical cells, whole-stack minus aim-only is
  +0.3 to +0.5 dB of spread between 20° and 50° (where the base pushes the mouth out to about 1.0 m) and about
  zero near 0° and 90° (mouth 0.73 m out). This shifts the best-evenness angle from 45° to 50° and does not
  change the flat range. Shared zone and opening level change by less than the model can resolve.

### 5.4 Horn width and ear height (step C) [C]

Best-evenness angle, with the range within 0.3 dB in brackets; best shared-zone angle after the slash.

| Horn width | All postures pooled | Lying 0.3 m | Seated 0.9 m | Standing 1.6 m |
|---|---|---|---|---|
| 66° | 55° (40–60°) / 40° | 55° (50–65°) / 35° | 55° (40–60°) / 40° | 50° (20–60°) / 40° |
| 73° | 50° (35–60°) / 40° | 55° (45–65°) / 40° | 50° (35–60°) / 40° | 40° (20–55°) / 40° |
| 80° | 50° (25–60°) / 40° | 55° (45–65°) / 40° | 50° (20–60°) / 45° | 35° (15–55°) / 45° |

- A narrower horn wants slightly more angle for evenness (55° at 66°) and has a narrower flat range.
  At 45° the 66° horn is 0.12 dB off its best: a tie.
- Lying listeners prefer 50–60°; standing listeners are indifferent from 20° to 55°. 45° is inside every
  cell's flat range except lying with the 66° horn (0.37 dB off the best). 50° is inside all.
- The best shared-zone angle is 35–45° in every case.
- Spread at 45° for the three widths: 2.52 / 2.35 / 2.21 dB. Wider is more even, as in report 35.

### 5.5 Sensitivity of the whole-stack sweep (one change each) [C]

| Assumption changed | Best-evenness angle | Within 0.3 dB | Best shared-zone angle |
|---|---|---|---|
| Baseline (73×55, lobe exponent 1.3, absorptive walls, tilt 10°) | 50° | 35–60° | 40° |
| Lobe exponent 1.0 (pointed centre, slow roll-off) | 40° | 5–55° | 90° (flat from 40°) |
| Lobe exponent 2.0 (flat centre, fast roll-off) | 60° | 50–65° | 35° |
| Walls moderately reflective (0.5) | 55° | 35–65° | 40° |
| Tilt 15° down | 50° | 25–60° | 40° |
| Keep-out 1.5 m from the mouth instead of 1.0 m | 50° | 20–60° | 40° |
| Vertical 60° instead of 55° | 50° | 35–60° | 40° |

The lobe exponent is the one assumption that moves the answer. Report 35 fitted 1.3 to B&C's published map
(3.0 dB rms error; exponent 2.0 gave 4.5 dB), and that map has no data inside −12 dB. 50–55° is inside the
0.3 dB range of every row; 45° is inside all but the exponent-2.0 row (where it is 0.6 dB off the best).

### 5.6 Low-mid cone pair, 200 and 400 Hz (step D) [C, cabinet term E]

Whole-stack sweep, stack floor.

| Angle | 0° | 15° | 30° | 45° | 60° | 75° | 90° |
|---|---|---|---|---|---|---|---|
| 200 Hz spread, energy sum (dB) | 1.59 | 1.65 | 1.73 | 1.94 | 2.19 | 2.47 | 2.63 |
| 200 Hz spread, coherent check (dB) | 4.29 | 4.16 | 4.02 | 4.04 | 4.19 | 4.49 | 4.80 |
| 400 Hz spread, energy sum (dB) | 2.03 | 1.83 | 1.87 | 2.15 | 2.59 | 3.31 | 3.94 |
| 400 Hz spread, coherent check (dB) | 3.57 | 3.62 | 3.49 | 3.58 | 3.92 | 4.57 | 4.75 |
| 400 Hz quiet tenth, energy sum (dB) | −2.9 | −2.5 | −2.8 | −3.1 | −3.9 | −5.3 | −6.6 |
| 400 Hz shared zone (m²) | 4.5 | 5.7 | 11.8 | 16.9 | 15.0 | 13.5 | 14.0 |
| 400 Hz power to near side + front wall | 28 % | 17 % | 13 % | 12 % | 14 % | 20 % | 32 % |
| 400 Hz opening level (dB re mean) | −0.7 | −3.4 | −5.5 | −6.1 | −5.9 | −6.0 | −6.5 |
| 400 Hz mean level, coherent (dB) | −7.5 | −6.2 | −5.7 | −5.6 | −5.9 | −6.4 | −7.7 |

- **Flat from 0° to about 55°.** Energy sum: best spread at 0–25°, within 0.3 dB to 40°, within 0.5 dB to
  45–50°. Coherent check: within 0.3 dB from 0° to 55° (400 Hz) or 65° (200 Hz).
- **Worse above 60°** in both versions and both frequencies (400 Hz coherent check: +0.4 dB at 60°, +1.1 dB at 75°).
- At 400 Hz the shared zone peaks at 45° (within 1 m² from 40° to 50°), the same place as the horn's.
- At 200 Hz the pair is close to omnidirectional (no −6 dB angle; rear 5 dB down by assumption), so angle
  changes little: spread 1.6–2.0 dB from 0° to 45°.
- The coherent version's absolute spread is about twice the energy version's. That is the interference ripple
  from the nearby walls, floor and ceiling, which the energy sum ignores. Its dependence on angle is weak.
- Mean level in the coherent check is about 2 dB lower at 0° and 90° than at 30–50°. That is at the model's
  resolution, not a finding.
- With no cabinet term, or with walls at 0.5, the flat ranges are the same to within 5–10°.

**Negative result:** the low-mid band gives no reason to prefer any angle between 0° and 55°. It cannot be
used to refine the horn's answer.

---

## 6. Limits

- Nothing is measured. The horn's real off-axis roll-off is the main unknown (section 5.5).
- Reflections are added as energy for the horn bands. Interference between the two tops, and between a top
  and its reflections, is not in the horn results.
- The side soffits, the cross beam and the front-wall recess are not in the reflection model. The soffits are
  in the power-share ray cast only. At 30–60° the mouth is 1.0 m from the side wall, level with the soffit lip.
- The cabinet does not cast a shadow in the model. Positions beside or behind the baffle get the parametric
  rear level of the horn (floor −30 dB) plus the other top.
- The horn mouth and cones are assumed flush with the front of the base and centred on it. If the horn sits
  further back, the mouth is closer to the corner by that amount and the ladder in section 4 applies in reverse.
- Sub-base dimensions (1.41 × 0.717 m) are taken from the brief, not re-derived.
- Both stacks are rotated together as mirror images. Unequal angles were not tried.
- The low-mid cabinet term is an estimate. The coherent check uses a third-octave average at two frequencies only.
- Wall absorption at 200–400 Hz is taken from the project wall model (0.11); 0.5 was tried as a what-if.
- The sub band (28–100 Hz) is outside this report. At those wavelengths the facing direction of a box matters
  little; its position does. That is for the sub analysis to say.
- The coverage model cannot see the crossover or driver limits (README Addendum 6, item 4).

---

## 7. What would change the answer

- A measured horn that rolls off faster than modelled (flat centre, steep sides): move toward 50–55°.
- A measured horn narrower than about 66°: move toward 50–55°.
- If only the central zone is used and stereo does not matter: 20–30° is more even. Not recommended (report 35).
- A box shape that lets the horn mouth sit 0.3–0.4 m deeper in the corner at 45°: about 0.4 dB more even in
  this model. Small; decide the box shape on other grounds (floor area, subs, build) and take this as a bonus.
