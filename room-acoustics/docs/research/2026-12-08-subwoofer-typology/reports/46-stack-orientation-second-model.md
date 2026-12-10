# 46 — Which way should the whole stack face? Independent second model, several objectives

Date: 2026-12-10. Author: second-model analyst (Claude, Fable 5.2), for the lead engineer. Owner: shhhum.
Question from the owner: *"find the optimum angle that this whole setup should be oriented, before we decide on
triangular / non-rectangular speaker boxes."*

This report covers the **mid/high horn (500 Hz – 8 kHz)** only, with a model written from scratch so that it can
be compared with the earlier one (report 35, `hmodel.py`, which was **not** used or read). Subs and the 12-inch
low-mid pair are not in this model.

Scripts, raw outputs and chart data: `scripts/followup7/second/`
(`model2.py`, `metrics.py`, `control.py` → `control_out.txt`, `sweep.py` → `sweep_results.json`,
`tables.py` → `tables_out.txt` and `chart_data.json`, `extra_position.py` → `extra_position_out.txt`).

**Labels.** [C] computed by those scripts. [DS] datasheet. [M] from memory. [E] estimate/guess.
**Nothing here is measured.**

---

## 1. Verdict

1. **Best angle: 45–50°** (0° = facing straight down the room, 90° = facing across the room along the front
   wall). Whole-floor evenness, the quietest tenth and centre-line evenness are best at 50°; stereo overlap, the
   direct-to-reflected ratio and wall/opening spill are best at 35–45° [C].
2. **The optimum is flat: 40–55° cannot be told apart.** In that range every "core" objective (evenness, quietest
   tenth, stereo area, direct-to-reflected ratio, level at the openings, energy on the two walls next to the
   stack, centre-line evenness) is within the model's noise floor of its own best. This holds in a dead, a
   medium and a live room. Across lobe-shape and geometry variants the range is 35–60° at the widest and
   collapses to 50° only for the most pessimistic lobe shape (which fits the maker's data worst) [C].
3. **Outside about 25–65° the loss is real** (larger than the model's accuracy): at 0° the quietest tenth is
   4.6 dB lower and the level spread 0.9 dB larger than at 50°; at 90° they are 6.7 dB and 2.2 dB worse [C].
4. **What drives it: the aim, not the position.** Rotating the rectangular stack moves the horn mouth by at most
   0.3 m; scoring the same aims from a fixed mouth position gives the same curve to within 0.1 dB (section 5).
   The floor seen from a front corner is a 90° fan; aiming down its middle is what covers it with an 80° horn.
5. **No single angle wins every objective.** "Least power on the near side wall" alone prefers ≥ 60° (it just
   moves the spill to the front wall), "least power into the openings" prefers ≤ 45°, and "people lying next to
   the stacks" prefers 50–75°. The last one is where this model is least trustworthy (section 8).
6. **One stack 5° off does not matter**: evenness changes by ≤ 0.05 dB, the quietest tenth by ≤ 0.3 dB, stereo
   area by ≤ 0.5 m², and the left/right level difference on the centre line is 0.6–0.7 dB on average (1.5 dB at the worst point) [C].
7. **For the box-shape decision:** this study gives no reason to prefer any yaw other than about 45° ± 10°, so a
   non-rectangular box does not need to be designed around an unusual angle. A separate one-variable test
   suggests *how deep in the corner the horn sits* matters more than the angle inside the flat range: at a fixed
   45° aim, each 0.25 m closer to the corner is about 0.5 dB more even, at the cost of about 0.4 dB of
   direct-to-reflected ratio and more energy on the adjacent walls (section 6). That is the lever a triangular
   or wedge-backed box would pull — to be confirmed by the other analysts' work on the low bands.

**Agreement with the first model.** Report 35 found toe-in 40–50° flat with stereo overlap peaking at 45° for
the tops aimed from a fixed point. This independent model gives 45–50° best and 40–55° flat for the whole stack.
Two different methods, same answer.

---

## 2. Terms

- **Yaw**: the angle of the whole stack seen from above. 0° = front face parallel to the front wall, firing
  down the room. 90° = front face parallel to the side wall, firing across. The earlier study called this toe-in.
- **sd (standard deviation)**: the typical spread of level over the floor, in dB. Lower = more even.
- **Quietest tenth**: the level that the quietest 10 % of floor positions fall below.
- **Direct-to-reflected ratio (D/R)**: direct sound from the horns divided by the sound arriving after one
  bounce. Higher = clearer.
- **Image source**: a way to compute a reflection — the wall is replaced by a mirror-image loudspeaker behind it.
- **Lobe shape**: how fast the horn gets quieter as you move off its axis.
- **Noise floor** (of the model): a difference smaller than this is not reported as a difference.

---

## 3. Results by angle

Whole rigid stack pushed into the corner, both stacks mirror images, **medium room**, 80° × 60° horn, tilt 10°
down. All [C] (`tables_out.txt`). Levels are dB relative to one top's on-axis level at 1 m.

| Yaw | (a) sd, whole floor, dB | (b) quietest tenth, dB | (c) stereo area, m² | (d) D/R, dB | (e) level at openings re floor mean, dB | (e) power into openings, % | (e) power on near side wall, % | power on front wall, % | (f) centre-line sd, dB | (f) lying near stacks re floor median, dB | near-stack sd, all postures, dB |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0° | 3.68 | −16.8 | 4.2 | 1.9 | +2.9 | 4.9 | 24.6 | 0.9 | 2.77 | −4.3 | 5.71 |
| 10° | 3.36 | −15.3 | 4.9 | 3.0 | −0.2 | 4.1 | 13.2 | 1.0 | 3.05 | −4.9 | 5.42 |
| 20° | 3.14 | −14.2 | 6.7 | 3.6 | −3.2 | 3.1 | 6.9 | 1.1 | 3.16 | −4.8 | 5.05 |
| 30° | 3.03 | −13.2 | 10.2 | 3.9 | −5.0 | 3.0 | 3.7 | 1.5 | 3.01 | −4.2 | 4.69 |
| 35° | 2.97 | −12.9 | 11.4 | 4.0 | −5.3 | 3.3 | 2.7 | 1.7 | 2.84 | −3.7 | 4.50 |
| 40° | 2.90 | −12.6 | **12.3** | **4.0** | **−5.3** | 3.7 | 2.1 | 2.1 | 2.63 | −3.1 | 4.31 |
| **45°** | 2.82 | −12.3 | 12.2 | 4.0 | −5.0 | 4.2 | 1.7 | 2.6 | 2.42 | −2.3 | 4.09 |
| **50°** | **2.77** | **−12.2** | 11.6 | 3.9 | −4.7 | 4.7 | 1.3 | 3.4 | **2.27** | −1.4 | 3.87 |
| 55° | 2.78 | −12.2 | 10.8 | 3.8 | −4.3 | 5.1 | 1.1 | 4.4 | 2.29 | −0.7 | 3.66 |
| 60° | 2.90 | −12.5 | 10.1 | 3.7 | −4.0 | 5.4 | 1.0 | 5.9 | 2.51 | **0.0** | 3.50 |
| 70° | 3.44 | −14.3 | 9.1 | 3.2 | −3.4 | 5.3 | 0.8 | 11.0 | 3.45 | +1.0 | **3.36** |
| 80° | 4.23 | −16.5 | 8.7 | 2.4 | −3.0 | 4.3 | 0.7 | 20.0 | 4.53 | +2.1 | 3.53 |
| 90° | 4.98 | −18.9 | 8.8 | 1.2 | −2.8 | 2.8 | 0.7 | 33.6 | 5.38 | +3.2 | 3.89 |

Free floor counted: 26.8–28.0 m² (everything ≥ 0.3 m from a wall and ≥ 0.3 m from a stack, minus the dead pocket
behind each stack), ears at 0.3, 0.9 and 1.6 m pooled. Every 5° is in `tables_out.txt` and `chart_data.json`.

**Best angle per objective, and the range within the noise floor of the best** [C]

| Objective | Noise floor used | Best (dead / medium / live room) | Within noise of best (medium) |
|---|---|---|---|
| (a) most even level, whole floor | 0.5 dB sd | 50° / 50° / 50° | 15–65° |
| (b) loudest quietest-tenth | 2 dB | 50° / 50° / 55° | 25–65° |
| (c) largest stereo area (both tops within 3 dB and 5 ms) | 2 m² | 40° (direct sound only, same in all rooms) | 35–55° |
| (d) highest direct-to-reflected ratio | 2 dB | 35° / 40° / 45° | 5–80° (flat) |
| (e) lowest level at the openings relative to the floor | 2 dB | 35° | 25–70° |
| (e) least power into the openings | ×1.6 | 90° (second minimum at 25°) | 10–45° and 80–90° |
| (e) least power on the near side wall | ×1.6 | 85° | 60–90° |
| (e) least power on near side wall + front wall | ×1.6 | 40° | 25–55° |
| (f) most even along the centre line | 0.5 dB sd | 50° / 50° / 50° | 40–60° (0° also falls just inside the 0.5 dB rule) |
| (f) lying near the stacks closest to the floor median | 2 dB | 60° | 50–75° |
| (f) most even near the stacks, all postures | 0.5 dB sd | 70° | 55–85° |
| **Core set** (a, b, c, d, level at openings, adjacent walls, centre line) | — | — | **40–55°** (dead, medium and live) |
| Every objective at once | — | — | none |

Reading it:

- **(a), (b), (f centre line)** have a clear shallow bowl with the bottom at 50°. Between 40° and 55° the sd
  moves by 0.13 dB and the quietest tenth by 0.4 dB — far below what the model can resolve.
- **(c) Stereo area** is the sharpest objective: 12.3 m² at 40°, 12.2 at 45°, 10.1 at 60°, 6.7 at 20°, 4.2 at
  0°. With little yaw each top covers only its own half and the overlap is a strip on the centre line; with a lot
  of yaw the tops fire across each other. The 5 ms test only bites from 25° upward; with the level test alone
  the area is 18.4 m² at 40°. Changing the level test to 5 dB or 1 dB moves the best angle to 45–50° or 40°.
- **(d) D/R** is flat (4.0 dB from 35° to 45°, 3.2 dB at 70°, 1.9 dB at 0°). In a dead room it is 6.2 dB at
  45°, in a live room 2.6 dB: the room changes it far more than the angle does.
- **(e) Spill.** "Near side wall alone" is a misleading objective: it falls from 25 % of the top's power at 0°
  to under 1 % above 65°, but the front wall rises from 1 % to 34 %. The two together are least at 40°
  (4.2 %; 4.3 % at 45°, 4.7 % at 50°, 6.9 % at 60°). Power straight into the two openings is small at every
  angle (2.8–5.5 %) and varies by less than a factor of two; relative to the sound the floor gets, the openings
  are quietest at 35–40° (−5.3 dB) and within 1 dB of that from 30° to 55°. Report 35 gave −4.8 to −5.5 dB for
  toe-in 30–55°: the two models agree.
- **(f) Near the stacks.** More yaw helps people lying beside a stack, because the horn then fires along the
  front wall where those people are. This is the least reliable row (section 8).

---

## 4. Method

**Geometry.** Room 6.24 × 5.81 × 2.84 m. The footprint is one rectangle, 1.41 m wide × 0.717 m deep. For each
yaw it is rotated and pushed into the corner until it is 20 mm from both walls; the horn mouth centre is at the
middle of the front face, 1.72 m high, aimed 10° down. Positions of the left stack [C]:

| Yaw | Mouth centre: from side wall / from front wall | Footprint reaches along front wall / along side wall |
|---|---|---|
| 0° | 0.72 / 0.74 m | 1.43 / 0.74 m |
| 30° | 0.99 / 0.99 m | 1.60 / 1.35 m |
| 45° | 1.03 / 1.03 m | 1.52 / 1.52 m |
| 60° | 0.99 / 0.99 m | 1.35 / 1.60 m |
| 90° | 0.74 / 0.72 m | 0.74 / 1.43 m |

The footprint never reaches the front-wall recess (2.15 m from the side wall) or the side openings (2.91 m from
the front wall), and the horn top (1.97 m) stays under the soffit (2.13 m) at every angle.

**Sound paths.** Direct sound from each top plus one bounce off each of six surfaces: near side wall, far side
wall, front wall, rear wall, floor, ceiling. A side-wall bounce that lands in an opening is dropped. A ceiling
bounce under a side soffit uses the soffit underside (2.13 m), otherwise the slab (2.84 m). All paths are added
as energy (no interference). Octave bands 500 Hz, 1, 2, 4, 8 kHz, on-axis response assumed equalised flat,
combined with A-weighting [M]; small air-absorption term [M].

**Rooms** (fraction of energy reflected — all guesses [E]):

| Room | Walls | Floor | Ceiling |
|---|---|---|---|
| dead | 0.15 | 0.60 | 0.30 |
| medium | 0.40 | 0.80 | 0.50 |
| live | 0.70 | 0.90 | 0.80 |

**Horn directivity (this model's own).** Attenuation off axis is read from a table, not from a formula:
−12, −18 and −24 dB angles are the points digitised from B&C's ME464 contour map [DS] (the digitised numbers were
copied as data into `me464_digitised.json`; none of the earlier model's values or code were used), averaged per
octave. The −6 dB angle is the nominal ±40° × ±30° (80° × 60°), or the diffraction limit of a 575 × 505 mm
opening where that is wider — which only happens in the 500 Hz band, where the pattern becomes ±46° × ±55°.
Inside −6 dB the lobe is a parabola in dB. Directions between horizontal and vertical are interpolated on an
ellipse. Floor −30 dB.

| Band | Horizontal half-angle at −6 / −12 / −18 / −24 dB | Vertical half-angle at −6 / −12 / −18 / −24 dB |
|---|---|---|
| 500 Hz | 46 / 76 / 115 / 170° | 55 / 79 / 111 / 170° |
| 1 kHz | 40 / 64 / 91 / 151° | 30 / 54 / 83 / 132° |
| 2 kHz | 40 / 62 / 83 / 111° | 30 / 50 / 69 / 102° |
| 4 kHz | 40 / 58 / 72 / 95° | 30 / 49 / 66 / 91° |
| 8 kHz | 40 / 54 / 67 / 84° | 30 / 45 / 59 / 79° |

**Listening floor.** 0.1 m grid; every point at least 0.3 m from a wall and 0.3 m from a stack footprint,
excluding the pocket directly behind a stack. Ear heights 0.3 m (lying), 0.9 m (sitting), 1.6 m (standing),
pooled. The floor therefore changes slightly with yaw (26.8–28.0 m²); a run on one common floor gives the same
curve (section 5).

**Objectives.**
(a) sd of total level (direct + reflections). (b) 10th percentile of total level. (c) floor area where the two
tops' direct sounds are within 3 dB and their arrival times within 5 ms (1.7 m path difference).
(d) mean over the floor of direct ÷ first reflections. (e) share of one top's radiated power whose first hit is
an opening / the near side wall / the front wall (20,000 rays), and the direct level averaged over the two
opening apertures relative to the floor mean. (f) sd along the centre line (0.3–5.5 m from the front wall, three
ear heights); for people near the stacks: ears at 0.3 m, 0.3–1.5 m from a footprint, mean level relative to
the whole-floor median, and the sd over all three postures in that zone.

**Noise floors.** Report 35 put the coverage model's off-axis accuracy at about ±2 dB and called sd differences
under about 0.5 dB ties. The same rules are used here: 0.5 dB for an sd, 2 dB for a level or ratio, a factor of
1.6 (2 dB) for a power share, and 2 m² for stereo area (the spread between four lobe shapes at one angle is
1–2 m²).

---

## 5. Control check and the one-variable ladder

**Self-checks** [C] (`control_out.txt`): inverse-square law and on-axis level exact; left/right mirror symmetry
3 × 10⁻¹⁵ dB; power budget sums to 100 %; a floor reflection matches a hand calculation to six figures.

**Control against report 35.** Same set-up as that study's baseline: toe-in 45°, source 0.76 m from each wall,
1.70 m high, tilt 10°, its floor (0.2 m grid, ≥ 0.3 m from walls, ≥ 1.0 m from a stack) [C]:

| Horn, lobe shape | sd, reflections off | sd with report 35's stated reflectances | Recorded in report 35 |
|---|---|---|---|
| 70 × 55, report 35's lobe formula re-typed into this model | 2.83 dB | **2.20 dB** | **2.14–2.16 dB** |
| 80 × 60, same formula | 2.72 | 2.07 | 1.98 |
| 90 × 60, same formula | 2.67 | 2.01 | 1.87 |
| 80 × 60, this model's table lobe | 2.98 | 2.34 | — |
| 80 × 60, cos-power lobe | 3.33 | 2.78 | — |

- **With reflections off the number is 2.7–3.0 dB, not "about 2 dB".** The gap is explained: report 35's
  2.14 dB baseline included its floor (0.90), ceiling (0.50) and one-wall (≈ 0.14) reflections. Putting the same
  reflectances into this model's six first-order reflections gives 2.20 dB — within 0.06 dB of the recorded
  2.14–2.16 dB. Those reflections fill in about 0.6 dB of unevenness.
- Toe-in curve at that fixed point, same formula and reflectances: 2.64 / 2.37 / 2.28 / 2.22 / 2.20 / 2.26 /
  2.40 / 2.63 dB at 20 / 30 / 35 / 40 / 45 / 50 / 55 / 60°, against recorded 2.46 / 2.24 / 2.19 / 2.16 / 2.14 /
  2.17 / 2.26 / 2.44. Same shape and minimum; this model is 0.05–0.2 dB higher throughout.
- Stereo overlap (share of floor within 3 dB): 0.22 / 0.46 / 0.57 / 0.65 / 0.66 / 0.64 / 0.60 / 0.56 against
  recorded 0.22 / 0.39 / 0.48 / 0.60 / 0.65 / 0.63 / 0.58 / 0.54.
- This model's own table lobe is 0.1–0.15 dB less even than the formula lobe and is almost indifferent to the
  nominal width (2.95 / 2.98 / 2.95 dB for 70 / 80 / 90°), because its −12 dB points are pinned to the datasheet.
- The cos-power lobe is 8.3 dB rms away from the datasheet's −12 to −24 dB contours (too steep); the formula
  lobe is 3.6 dB away. Cos-power is kept only as a pessimistic bound.

**Ladder — one thing changed at a time** (medium room, table lobe) [C]. Each cell: sd / quietest tenth / stereo m².

| Yaw | A: aim only, source fixed at 0.76 m, report-35 floor | B: aim only, source fixed where the 45° stack puts it (1.03 m), 45° floor | C: whole stack (aim and position move) | C on one common floor |
|---|---|---|---|---|
| 0° | 3.37 / −16.9 / 4.2 | 3.72 / −17.0 / 4.1 | 3.68 / −16.8 / 4.2 | 3.33 / −16.8 / 4.2 |
| 20° | 2.63 / −13.7 / 6.4 | 3.24 / −14.5 / 6.9 | 3.14 / −14.2 / 6.7 | 2.99 / −14.0 / 6.7 |
| 30° | 2.36 / −12.2 / 9.6 | 3.09 / −13.4 / 10.3 | 3.03 / −13.2 / 10.2 | 2.96 / −13.1 / 10.2 |
| 40° | 2.20 / −12.0 / 11.5 | 2.91 / −12.6 / 12.3 | 2.90 / −12.6 / 12.3 | 2.87 / −12.5 / 12.3 |
| 45° | **2.18** / −12.0 / **12.2** | 2.82 / −12.3 / 12.2 | 2.82 / −12.3 / 12.2 | 2.80 / −12.3 / 12.2 |
| 50° | 2.22 / −12.0 / 11.9 | **2.77** / −12.2 / 11.6 | **2.77** / −12.2 / 11.6 | **2.75** / −12.1 / 11.6 |
| 60° | 2.55 / −12.7 / 10.6 | 2.90 / −12.5 / 10.0 | 2.90 / −12.5 / 10.1 | 2.85 / −12.5 / 10.1 |
| 70° | 3.18 / −14.5 / 9.4 | 3.39 / −14.2 / 8.9 | 3.44 / −14.3 / 9.1 | 3.32 / −14.3 / 9.1 |
| 90° | 4.64 / −18.9 / 8.7 | 4.88 / −18.7 / 8.2 | 4.98 / −18.9 / 8.8 | 4.62 / −19.0 / 8.8 |

- **B → C (letting the position move with the rotation): ≤ 0.1 dB.** The rotation moves the mouth by at most
  0.3 m; that does not matter for the horn band. The whole-stack answer *is* the aiming answer.
- **A → B (source 0.76 m → 1.03 m from the walls, and people allowed within 0.3 m of the stack instead of 1 m):**
  every sd rises by 0.25–0.65 dB (most in the middle of the range) and the best angle moves from 45° to 50°. Both shifts come from the listeners
  close to the stacks, not from the angle.
- **Common floor:** the curve keeps its shape; the ends (0°, 90°) improve by 0.35 dB because the extra floor
  that opens up beside a flat-against-the-wall stack is poorly covered floor.

---

## 6. How robust is the range?

Whole stack, medium room, one assumption changed at a time [C] (`tables_out.txt`, "VARIANTS").

| Variant | (a) best / tie | (b) best / tie | (c) best / tie | (f) centre line best / tie | Core-set range |
|---|---|---|---|---|---|
| Baseline (80 × 60, table lobe) | 50° / 15–65° | 50° / 25–65° | 40° / 35–55° | 50° / 40–60° | **40–55°** |
| Narrow end of the maker's range (66° wide) | 50° / 15–65° | 50° / 20–65° | 40° / 30–90° | 50° / 35–60° (and 0–10°) | 35–60° |
| Report 35's lobe formula, 70 × 55 | 50° / 15–65° | 50° / 15–65° | 40° / 30–90° | 50° / 35–60° (and 0–5°) | 35–55° |
| Cos-power lobe (steep skirts, poor fit) | 55° / 45–65° | 55° / 40–70° | 40° / 30–55° | 55° / 50–65° | 50° |
| Acoustic centre 0.23 m behind the mouth | 45° / 10–65° | 50° / 15–65° | 45° / 35–60° | 50° / 35–60° | 35–60° |
| Nobody within 1.0 m of a stack | 45° / 10–60° | 25° / 10–65° | 40° / 30–60° | 50° / 40–60° | 40–55° |
| Tilt 15° instead of 10° | 50° / 15–65° | 50° / 20–65° | 45° / 35–60° | 50° / 40–60° | 40–55° |
| Dead room / live room | 50° / 50° | 50° / 55° | 40° | 50° | 40–55° / 40–55° |

- The best angle for any single objective moves by 5–10° between variants, never outside 40–55° except for the
  cos-power lobe's 55° and the quietest tenth when the near-stack zone is excluded (then it is flat from 10° to
  65°).
- **A horn with steep skirts wants a little more yaw (50–55°); a horn with wide skirts does not care.** The real
  ME464's skirts are wide according to the maker's map, so the baseline is the better guess.
- Room liveliness does not move the optimum.

**Asymmetry: one stack 5° off** (left at the stated yaw, right 5° more or less; medium room) [C]

| Left yaw | Right yaw | Change in sd | Change in quietest tenth | Change in stereo area | L/R level difference on centre line, mean / max | Arrival-time difference on centre line |
|---|---|---|---|---|---|---|
| 45° | 40° | +0.05 dB | −0.2 dB | −0.1 m² | 0.6 / 1.5 dB | 0.02 ms |
| 45° | 50° | −0.03 dB | +0.1 dB | −0.4 m² | 0.7 / 1.5 dB | 0.02 ms |
| 50° | 45° | +0.02 dB | −0.1 dB | +0.2 m² | 0.7 / 1.5 dB | 0.02 ms |
| 50° | 55° | 0.00 dB | 0.0 dB | −0.5 m² | 0.7 / 1.5 dB | 0.05 ms |
| 20° | 25° | −0.03 dB | +0.3 dB | +1.0 m² | 0.8 / 1.5 dB | 0.14 ms |
| 80° | 85° | +0.20 dB | −0.6 dB | −0.3 m² | 1.1 / 1.6 dB | 0.22 ms |

Everything is below the noise floor. The only audible candidate is the centre-line level difference: 1.5 dB at
its worst point (close to the front wall, between the stacks), 0.6–0.7 dB on average — enough to pull a centre
image slightly toward one side near the front, and correctable with a channel trim. A building tolerance of ±5°
is fine; ±2° would be a sensible target so the stacks look and sound symmetrical.

**Position along the corner diagonal** (aim fixed at 45°, floor fixed, medium room) [C] (`extra_position_out.txt`)

| Mouth centre, distance from both walls | sd | Quietest tenth | Stereo area | D/R | Power on near side + front wall | Centre-line sd |
|---|---|---|---|---|---|---|
| 0.40 m | 1.85 dB | −11.7 dB | 11.7 m² | 2.9 dB | 8.5 % | 1.36 dB |
| 0.55 m | 2.01 | −11.7 | 11.9 | 3.2 | 7.2 % | 1.55 |
| 0.76 m | 2.32 | −11.9 | 12.2 | 3.6 | 5.7 % | 1.87 |
| 1.03 m (rectangular stack at 45°) | 2.83 | −12.3 | 12.2 | 4.0 | 4.3 % | 2.43 |
| 1.20 m | 3.16 | −12.9 | 12.1 | 4.1 | 3.6 % | 2.85 |

- Moving the mouth from 1.03 m to 0.55 m from the walls makes the level 0.8 dB more even over the floor and
  0.9 dB more even along the centre line; that is larger than anything yaw does between 40° and 55°, and it is
  at or above the 0.5 dB sd noise floor. It costs 0.8 dB of D/R (below the noise floor) and puts 7 % instead of
  4 % of the power on the adjacent walls.
- Mechanism: with the source further back, the nearest listener is further from it relative to the farthest
  one, so the near-stack hot zone shrinks. **Caveat:** the floor was held fixed. If a different box shape also
  lets people stand closer to the horn, part of the gain is given back.
- The rectangular footprint at 45° puts the mouth 1.03 m from each wall and leaves a triangular pocket of about
  0.5 m² behind the stack. A box whose back follows the corner could bring the mouth to roughly 0.6–0.8 m [E].
  Whether that is worth it depends on the sub and low-mid results, which this report does not cover.

---

## 7. Negative and flat results

| Tried | Result | Why |
|---|---|---|
| Finding a sharp optimum | None: 40–55° is flat in every room and variant | The floor is a 90° fan from the corner and the horn is 80° wide with wide skirts; a few degrees either way trades one edge for the other |
| Flat against the front wall (0°), the simplest build | Quietest tenth −4.6 dB, sd +0.9 dB, stereo area 4.2 m² instead of 12, 25 % of the power on the near side wall, openings 8 dB louder relative to the floor | Each top covers its own half; the far front corner and the other side are 60–90° off axis |
| Flat against the side wall (90°), tops facing each other | Worst on every whole-floor measure (sd +2.2 dB, quietest tenth −6.7 dB, centre-line range 16.8 dB) | The rear half of the room is 60–90° off axis; 34 % of the power hits the front wall |
| Yaw to keep sound off the near side wall | Works (25 % → 1 %) but the front wall takes it instead (1 % → 34 %) | The stack sits in a corner: turning away from one wall turns toward the other. The pair is least at 40° |
| Yaw to starve the openings | Power into the openings only varies 2.8–5.5 % | The openings are 2.9–3.9 m down the side walls, small, and off axis at every yaw |
| Yaw to raise clarity (D/R) | Flat within 0.3 dB from 30° to 60° | The same; room absorption moves D/R by 3.6 dB, yaw by 0.3 dB |
| Choosing yaw for people lying by the stacks | Prefers 50–75°, but costs the whole floor above 60° | See section 8 — least trustworthy row |
| Different optimum in a dead or live room | No: 50° / 50° / 50° for evenness, core range 40–55° in all three | Reflections raise all levels but do not change which directions are poorly covered |
| Expecting the control to give "about 2 dB" with reflections off | It gives 2.7–3.0 dB; 2.20 dB with report 35's reflections on | The recorded baseline included a strong floor bounce |

---

## 8. Limits

- **Nothing is measured.** The lobe shape inside −12 dB is not on the maker's map; the true −6 dB width is
  somewhere in 66–80°. This is the largest uncertainty for the whole-floor numbers; it moves the best angle by
  about 5° and the absolute sd by up to 0.6 dB, but not the 40–55° conclusion.
- **Near the stacks the model is weakest.** A person lying 0.5–1.5 m from a stack is 45–70° below the horn axis
  and within two mouth-widths of a 0.5 m mouth. A point source with a far-field pattern is a rough guess there,
  the box below the horn shadows the sound, and in reality the 12-inch pair (lower down, not modelled) carries
  much of what that person hears. Treat the "lying near the stacks" rows as direction only.
- **Only the horn band.** The 12-inch pair (100–400 Hz, two cones side by side, so its own horizontal pattern
  narrows toward 400 Hz) and the subs (corner loading, wall distance, modes) will have their own preferred
  orientation and wall distance. The overall optimum must combine those; this report supplies the 500 Hz–8 kHz
  part.
- **First-order reflections, added as energy.** No interference (comb filtering from the near walls), no second
  bounces, no reverberant tail. D/R here is "direct ÷ first bounces", higher than a real D/R.
- **Reflectances are guesses**, the same at all frequencies. The front-wall recess, the cross beam, the grating
  and the soffit side faces are not modelled as reflectors; the soffit underside and the openings are.
- **People are not modelled.** A standing crowd blocks high frequencies toward the rear; that could favour a
  little less yaw (more aim down the room) than an empty-room model shows. Not quantified.
- **The stereo measure** counts only level and arrival time of the direct sound. It says where both tops are
  heard, not how good the image is.
- **Tilt was fixed at 10°** (15° tested: same range). Stack height, footprint and the 20 mm gap were as given.
- A-weights and air absorption are from memory [M]; they shift all angles together.

## 9. What to check on the prototype

1. Before fixing anything to the floor, set one stack at 40°, 45° and 55° and measure level (pink noise,
   500 Hz–8 kHz) at five floor points and three ear heights, including one point 1 m in front of the other
   corner and one 1.2 m from the near side wall. The model says these should differ by less than 1 dB between
   45° and 55°; if 40° is clearly worse at the near-wall point, the real horn has steeper skirts than the map
   suggests, and 50° is the better choice.
2. Horizontal polar of the horn at ±35°, ±45°, ±60° (also asked for in report 35) — it settles the lobe shape.
3. Level 0.5–1.5 m in front of a stack at lying height with the 12-inch pair running, to replace the weakest
   part of this model.

## 10. Files

`scripts/followup7/second/`:
`model2.py` (model) · `metrics.py` (objectives) · `me464_digitised.json` (maker's contour points, data only) ·
`control.py`, `control_out.txt` · `sweep.py`, `sweep_out.txt`, `sweep_results.json` (every case) ·
`tables.py`, `tables_out.txt` · `extra_position.py`, `extra_position_out.txt`, `extra_position.json` ·
`chart_data.json` (yaw vs every metric for no / dead / medium / live room, the ladder, the variants, asymmetry,
best angles and tie ranges, noise floors).
Re-run order: `control.py`, `sweep.py` (≈ 20 s), `tables.py`, `extra_position.py` (python3 + numpy only).
