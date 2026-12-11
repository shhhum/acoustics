# 47 — Physics review of the stack-orientation reports (44, 45, 46)

Date: 2026-12-10. Author: adversarial physics reviewer (Claude, Fable 5.2), for the lead engineer. Owner: shhhum.
Reviewed: `44-stack-orientation-coverage.md`, `45-stack-orientation-footprint-bass.md`,
`46-stack-orientation-second-model.md`. The reports themselves were not edited.

Reviewer's own scripts and outputs: `scripts/followup7/review/`
(`rgeom.py` geometry, `rcov.py` coverage sweep, `rbass.py` bass check, `rextra.py` openings / wall power /
100–200 Hz; each with `_out.txt`; `rerun/` = the analysts' control scripts re-run by me). None of it imports
the analysts' code.

**Everything here is computed [C] or estimated [E]. Nothing is measured.**

Angle convention as in the reports: 0° = facing straight down the room, 90° = facing across the room along the
front wall, 45° = the diagonal.

---

## 1. Corrections and verdicts (numbered; the list the lead should act on)

**Headline**

1. **"Best angle 45–50°, keep 45°" (44, 46) — CONFIRMED as "45°", CORRECTED as to "50°".**
   My own direct-sound sweep (different lobe, different floor rule, no reflections) puts best evenness at 45°
   and the largest shared zone at 40° for the rectangular stack. But the preference for 50° over 45° is
   0.05 dB of spread in both reports (2.30 against 2.35 dB; 2.77 against 2.82 dB), against a tie rule of
   0.3–0.5 dB and a model accuracy of ±2 dB. It is not a finding. It also exists only for the rectangular
   stack: with the horn where a corner-filling box puts it (0.73 m from each wall) all three models put best
   evenness at 35–45°, not 50°. **45° is the one angle that is central for both box shapes.**

2. **"40–55° is flat, everything ties" (44 summary, 46 item 2) — CORRECTED to 40–50°.**
   Report 44's own table contradicts its summary: its shared zone at 55° is 14.3 m², 4.1 m² below the best,
   outside its own 3 m² tie band (which is 35–50°). My sweep agrees: within 2 m² of the best only from 35° to
   45°, 2.2 m² down at 50°, 3.7 m² down at 55°. Report 46 keeps 55° inside only because its stereo measure adds
   a 5 ms arrival-time test, which cuts the peak at 35–45° and so flattens the curve. Evenness alone is flat
   much wider (item 3). The range where nothing can be told apart is **40–50°**; 35° and 55° are the first
   angles where one metric (shared zone) starts to move.

3. **"Evenness within 0.3 dB over 35–60°; report 35 treated 0.3 dB as a tie" (44) — CORRECTED.**
   Report 35's tie rule is 0.5 dB of spread, not 0.3 (report 35, limits section). With the correct rule
   report 44's own evenness tie band is **20–65°**, which matches report 46 (15–65°) and my sweep (15–60°).
   This is the only place where 44 and 46 appear to disagree by more than 10° (lower edge 35° against 15°),
   and the cause is the tie rule, not the physics.

4. **"45–50° is the only range inside every metric's tie band" (44) — UNSUPPORTED as worded.**
   It is obtained with tolerances tighter than the model resolves (0.1 dB of spread). At the model's stated
   resolution report 44's own answer is 35–50°. Evenness cannot choose an angle anywhere between 20° and 60°;
   the shared zone is the only metric that narrows the range, and it gives 35–50°.

5. **"Outside about 25–65° the loss is real" (46); "0° and 90° clearly bad" (44) — CONFIRMED.**
   My sweep: spread 4.2 dB at 0° and 5.5 dB at 90° against 3.1 dB at 45°; shared zone 4.0 m² at 0° against
   16.7 m² at 40°. A third of the horn's power lands first on the near side wall at 0° and on the front wall at
   90° (mine 32 %; reports 25 % and 34 %). The lower limit is set by the shared zone (real loss below about
   30°), the upper by evenness (real loss above about 65°).

**Geometry**

6. **Stack corner geometry at 0, 30, 45, 60, 90° — CONFIRMED** (re-derived, `rgeom_out.txt`). Horn mouth from
   the side / front wall: 0.73 / 0.74, 0.99 / 0.99, 1.03 / 1.03, 0.99 / 0.99, 0.74 / 0.73 m. Baffle plane from
   the corner 0.74 m at 0°/90°, 1.45 m at 45°. Reports 44, 45 and 46 agree with each other and with me to 1 cm
   (report 45's 1.05 m includes its 0.04 m acoustic-centre offset).

7. **Dead floor at 45° — three different numbers, all defensible, one CORRECTED.** Sealed triangle behind the
   base: 0.497 m² inside the 20 mm gap lines (report 44's 0.50), 0.537 m² out to the walls; report 45's 0.52
   is neither (it is ½ × 1.017²). Floor taken per corner: 1.51 m² (44: base + triangle) against 1.83 m² (45:
   also the two wedges beside the end faces). I get 1.826 m² for report 45's definition and recommend that one,
   because nobody can stand in a wedge with 0.5 m legs. The README should quote one number: **1.83 m² taken,
   0.82 m² wasted, per corner at 45°; 1.05 and 0.04 m² at 0°/90°.**

8. **Five-sided box at 45° (45) — CONFIRMED:** wall legs 1.228 m, end faces 0.231 m, baffle plane 1.032 m from
   the corner, farthest point 1.250 m. **Consequence the reports did not state:** a horn flush with that baffle
   is 0.73 m from each wall. That is report 35's assumed position (0.76 m) to within 3 cm. The corner-filling
   box does not open a new option; it restores the geometry reports 30 and 35 were computed for.

**Position versus aim**

9. **"The rectangular base's 1.03 m stand-off costs about 0.4 dB of spread" (44) — CONFIRMED.** Mine: 0.42 dB
   on identical floor cells (2.64 → 3.06 dB, mouth 0.73 → 1.03 m, aim fixed at 45°). Report 46's own table
   gives 0.5 dB for the same step.

10. **"Moving the mouth to 0.55 m is 0.8 dB more even, more than yaw does inside the flat range" (46) —
    CORRECTED to about 0.4–0.5 dB.** 0.55 m is not reachable with a same-volume five-sided box; 0.73 m is
    (item 8). The reachable gain is 0.4 dB (44), 0.5 dB (46's table, interpolated) or 0.42 dB (mine). By the
    study's 0.5 dB rule that is a tie, not a lever. Report 44's wording ("small, a bonus") is the right one.

11. **"Aim, not position: B → C ≤ 0.1 dB" (46) — CONFIRMED but narrower than it reads.** It tests only the
    ≤ 0.3 m the mouth moves *while rotating*, starting from the 45° position. It does not test the stand-off
    itself, which is item 9. Report 46's A → B step changes two things at once (mouth position and how close
    listeners may come: 1.0 m → 0.3 m), so its attribution "from the listeners close to the stacks" is
    **UNSUPPORTED**; report 44's ladder separates them (position alone: 0.33–0.41 dB).

12. **"Position shifts the best-evenness angle from 45° to 50°" (44, 46) — CONFIRMED in direction.** Mine:
    35° at 0.73–0.76 m, 45° at 1.03 m. Further from the corner, a little more yaw. All inside the tie band.

**Disagreements between 44 and 46 (more than 10°)**

13. **Quiet-tenth with nobody within 1 m of a stack: 50° (44) against 25° (46) — not a real disagreement.**
    The curve is flat within 2 dB from about 15° to 65° in all three models, and the position of its maximum
    flips with small changes (in my sweep: 50° with a 1.0 m keep-out, 20° with 1.5 m; 50° as an absolute
    level, 25° relative to the mean on the common floor). Cause: report 44 quotes it relative to the floor
    mean, report 46 as an absolute level, plus different skirts. The quiet tenth cannot pick an angle.

14. **Level at the side openings at 0° and 90°: +0.2 / −6.0 dB (44) against +2.9 / −2.8 dB (46) — 46
    CORRECTED.** Report 46 divides by the arithmetic mean of the dB values over the floor; report 44 by the
    energy mean. Where the floor is very uneven (0°, 90°) the dB-mean is 2–3 dB lower, which inflates 46's
    figure. Mine, with an energy mean: +1.3 dB at 0°, −6.3 dB at 40°, −6.3 dB at 90°. Between 30° and 60° the
    two reports agree within 1 dB and the conclusion (openings do not decide the angle) stands.

15. **Posture.** Not a disagreement, but understated in both: lying listeners prefer 55° and standing listeners
    35° in my sweep (44: 55° and 35–40°). The pooled "45–50°" is a compromise between postures 20° apart, with
    equal weight on each. At 45° each posture is within 0.1 dB of its own best. **CONFIRMED** that 45° is safe;
    the pooled optimum has no meaning beyond that.

16. **Absolute spread at 45°: 2.35 dB (44) against 2.82 dB (46).** Different keep-out (1.0 m against 0.3 m),
    wall reflectance (0.14 against 0.40) and lobe. Not an angle disagreement. Mine, direct sound only: 3.06 dB
    (1.0 m keep-out), 3.44 dB (0.3 m). Only differences between angles carry over between models.

**Lobe shape**

17. **"The lobe shape is the biggest uncertainty" (44, 46) — CONFIRMED, and stronger than stated.** At 30° yaw
    my three lobe shapes differ by 1.5 dB of spread; at 45° by 0.8 dB; at 60° by 0.3 dB. The whole variation
    of spread across 20–60° yaw is 0.3 dB. So the angle effect on evenness is smaller than the lobe uncertainty
    everywhere below 60°. A pointed, slow-rolling lobe gives best evenness at 20° (tie 5–45°) and no shared-zone
    peak; a steep one gives 50° (tie 40–60°). The polar measurement at ±35°, ±45°, ±60° already on the list is
    what would settle it.

**Bass (report 45)**

18. **"Bass evenness does not depend on angle" — CONFIRMED** by an independent modal sum (`rbass_out.txt`):
    seat-to-seat variation changes 0.3 dB and the worst-tenth deficit 0.6 dB over 0–90°.

19. **"Level 2.3–2.4 dB lower at 30–60°; cause is distance from the corner" — CONFIRMED, slightly larger.**
    Mine: −2.8 dB at 45° (decay time 0.3 to 0.9 s: −2.6 to −2.9 dB), and −2.3 dB from a model with no room at
    all (the drivers plus their images in the floor and two walls). Two methods and the study's give 2.3–2.8 dB,
    so the size is better supported than report 45 claimed. Spinning the pair about a fixed point: 0.17 dB
    (45: 0.2 dB). Five-sided box: back to within 0.1 dB of the 0° value (45: the same).

20. **Where in the band the loss sits — ADDED (not in 45).** It is concentrated at the top: −0.9 dB at
    28–35 Hz, −1.5 dB at 36–44 Hz, −2.2 dB at 45–56 Hz, −3.6 dB at 71–89 Hz, −6.0 dB at 90–100 Hz. The
    "flat max" loss of 1.7–1.8 dB is the 80 Hz figure, because flat max is limited at 80 Hz at every angle.
    Below 50 Hz, where the subs do their real work, the cost of the rectangular stack at 45° is 1–1.5 dB:
    inside the ±1.5 dB resolution. So **"2 dB of bass level" overstates what the owner would hear at the
    bottom and understates the dip just under the 100 Hz hand-over.**

21. **"Hand-over at 100 Hz independent of angle" — CONFIRMED on geometry** (one baffle; the path difference is
    set by driver height). I did not re-run the hand-over script.

22. **Gap closed: 100–200 Hz was covered by nobody** (the bass model stops at 100 Hz, report 44's low-mid check
    is at 200 and 400 Hz only). My modal sum for the 12-inch pair, 100–200 Hz: the rectangular stack at 45° is
    +1.4 dB against 0°, the five-sided box −0.1 dB, evenness unchanged (6.1–6.4 dB). All below ±1.5 dB.
    **Negative result: 100–200 Hz does not constrain the angle or the shape either.** Report 44's "the low-mid
    pair does not constrain the angle below about 55°" is **CONFIRMED** and now covers 100–400 Hz.

23. **"Low-mid worse above 60°" (44) — CONFIRMED, but borderline at 60° itself.** Against its own best angle
    the 400 Hz spread at 60° is 0.4 dB higher in the coherent check (a tie by the 0.5 dB rule) and 0.8 dB higher
    in the energy version (just real). By 75° both versions agree it is worse (1.1–1.5 dB).

**Controls**

24. **Report 44 control — reproduced; right control.** I re-ran `control7.py`: output identical to
    `control7_out.txt`. It reproduces report 35's 2.14 / 1.98 / 1.87 dB by running report 35's own code, so it
    proves the harness, not the physics (which is what a golden-baseline control is for). The sweep's baseline
    horn (73 × 55) is not one of the three controlled horns; the ladder's first row (2.10 dB) ties it in.

25. **Report 46 control — reproduced; "reproduces" is too strong for two rows.** I re-ran `control.py`: output
    identical to `control_out.txt`. As an independent model it matches report 35's spread to 0.06 dB (70 × 55),
    0.09 dB (80 × 60) and 0.14 dB (90 × 60), and the toe-in curve to 0.05–0.2 dB. The stereo overlap at 30° and
    35° is 0.46 and 0.57 against the recorded 0.39 and 0.48: 0.07–0.09 of the floor, about 2–2.5 m², which is
    larger than report 46's own 2 m² noise floor. **CORRECTED:** the overlap agrees from 40° to 60° and at 20°,
    not at 30–35°. The peak position (45°) is not affected.

26. **Report 45 control — reproduced; "byte-identical" CORRECTED.** I re-ran `step0_control.py`: every number
    matches. The analyst's saved file differs from the recorded one by one line (a shell timing line that was
    captured into it). The A1 row in `out/bass.txt` matches the recorded values. A1 (boxes at 0.50 / 1.21 m)
    is the right control for this harness.

**Not modelled by anyone**

27. **The pocket behind a rectangular stack at 45° [E].** It is a triangular well of about 0.5 m², open at the
    top, as deep as the stack is tall (up to 1.975 m if the tops are as wide as the base). A well that deep
    resonates as a quarter-wave pipe at roughly 343 / (4 × 2.3 m) ≈ 35–40 Hz, inside the sub band and one metre
    from the sub drivers. No model here contains it. It may do nothing audible; it may ring. It is one more
    reason to prefer the corner-filling shape or to fill the pocket. To be measured, not argued.

28. **Cabinet shadow, soffit, recess** — as the reports say. The models place listeners beside and behind the
    baffle with no box in the way; that is where the 0–20° and 70–90° numbers are least reliable. It does not
    affect 35–55°.

---

## 2. Reviewer's recommended angle

- **Build for 45°.** Flat range **40–50°**; a ±5° error does not matter.
- **Do not go below 35°** (the zone where both tops are heard shrinks: about 16 m² at 40°, 13 m² at 30°,
  6 m² at 20°) **or above 55°** (shared zone down 3–4 m²; above 65° evenness also goes).
- For a **rectangular** stack the models lean to 45–50°; for a **corner-filling** box (horn 0.73 m from each
  wall) they lean to 40–45°. 45° is inside both, so the angle can be fixed before the shape is chosen.
- The shape decision then rests on floor (0.8 m² wasted per corner with the rectangle at 45°), on the bass dip
  at 70–100 Hz (item 20) and on build cost. Coverage gives the corner-filling box about 0.4 dB of evenness,
  which is a tie.
- What would move the angle: a measured horn with a pointed, slow roll-off (toward 30–40°) or a steep one
  (toward 50–55°). Measure the horizontal polar before fixing anything to the floor.

---

## 3. The reviewer's own check

### 3.1 Geometry (`rgeom.py`) [C]

Rectangle 1.41 × 0.717 m, rotated, slid until its lowest x and lowest y are both 20 mm. Left stack.

| Yaw | Mouth from side / front wall (m) | Baffle plane from corner (m) | Reach along front / side wall (m) | Farthest point from corner (m) | Sealed behind (m²) | Floor taken (m²) | Wasted (m²) |
|---|---|---|---|---|---|---|---|
| 0° | 0.725 / 0.737 | 0.737 | 1.430 / 0.737 | 1.609 | 0.000 | 1.055 | 0.043 |
| 30° | 0.989 / 0.993 | 1.355 | 1.600 / 1.346 | 1.723 | 0.430 | 1.723 | 0.712 |
| 45° | 1.026 / 1.026 | 1.450 | 1.524 / 1.524 | 1.613 | 0.497 | 1.826 | 0.815 |
| 60° | 0.993 / 0.989 | 1.355 | 1.346 / 1.600 | 1.723 | 0.430 | 1.723 | 0.712 |
| 90° | 0.737 / 0.725 | 0.737 | 0.737 / 1.430 | 1.609 | 0.000 | 1.055 | 0.043 |

"Sealed" here is measured inside the gap lines; "taken" is the box plus everything between it and the walls.

### 3.2 Coverage sweep (`rcov.py`) [C]

Deliberately minimal and different from both reports:
- Direct sound only, two tops, added as energy. No wall, ceiling or floor reflections (one variant adds a floor
  bounce).
- Horn 73° × 55°, mouth centre 1.70 m high, 10° down-tilt, at the front-face centre of the rotated base.
- **My lobe:** −6 dB at the nominal half-angle; inside it a parabola in dB; outside it straight lines through
  −12 dB at 1.6×, −18 dB at 2.1×, −24 dB at 2.8× and −30 dB at 4× the half-angle (wide skirts). Horizontal and
  vertical combined by angle from the axis, on an ellipse. Four octave bands, 500 Hz to 4 kHz, equal weight;
  the pattern widens only where a 575 × 505 mm opening cannot hold it (the 500 Hz band).
- Floor: 0.1 m grid, at least 0.3 m from walls, outside the stack, its pocket and a 0.3 m strip round it, and
  at least 1.0 m from either mouth. Ears 0.3 / 0.9 / 1.6 m pooled.

| Yaw | Spread sd (dB) | Quiet tenth re mean (dB) | Shared zone (m²) | sd lying / seated / standing (dB) |
|---|---|---|---|---|
| 0° | 4.20 | −8.0 | 4.0 | 3.45 / 4.11 / 4.65 |
| 20° | 3.37 | −5.2 | 6.1 | 2.74 / 3.12 / 3.65 |
| 30° | 3.19 | −4.9 | 12.7 | 2.56 / 2.94 / 3.47 |
| 35° | 3.13 | −4.9 | 15.6 | 2.45 / 2.91 / 3.46 |
| 40° | 3.09 | −4.9 | **16.7** | 2.32 / 2.90 / 3.48 |
| **45°** | **3.06** | −4.8 | 16.0 | 2.19 / 2.89 / 3.53 |
| 50° | 3.07 | **−4.7** | 14.5 | 2.10 / 2.93 / 3.63 |
| 55° | 3.16 | −4.8 | 13.0 | 2.10 / 3.05 / 3.79 |
| 60° | 3.35 | −5.3 | 11.9 | 2.23 / 3.26 / 4.03 |
| 70° | 3.98 | −6.9 | 10.8 | 2.87 / 3.95 / 4.72 |
| 90° | 5.50 | −10.4 | 10.9 | 4.55 / 5.55 / 6.20 |

One change at a time against that baseline (best-evenness angle; range within 0.5 dB; best shared-zone angle
and range within 2 m²):

| Change | Best evenness | Within 0.5 dB | Best shared zone | Within 2 m² |
|---|---|---|---|---|
| Baseline | 45° | 15–60° | 40° | 35–45° |
| One lobe for all bands (no widening at 500 Hz) | 50° | 35–65° | 35° | 35–40° |
| Steep skirts (−6ρ², bell shape) | 50° | 35–65° | 40° | 35–45° |
| Pointed, slow lobe (−6ρ) | 20° | 0–50° | 90° (no peak) | 80–90° |
| Horn 66° wide | 50° | 20–60° | 40° | 35–45° |
| Horn 80° × 60° | 40° | 15–60° | 40° | 35–50° |
| Listeners allowed to 0.3 m of the stack | 45° | 15–60° | 40° | 35–50° |
| Nobody within 1.5 m of a mouth | 35° | 15–60° | 40° | 35–45° |
| Floor bounce added (energy, 0.8) | 50° | 20–65° | 40° | 35–45° |
| Lying only | 55° | 30–65° | 40° | 35–45° |
| Standing only | 35° | 15–55° | 40° | 35–50° |
| Central zone only | 20° | 5–45° | 45° | 40–55° |
| Aim only, mouth fixed at 0.76 m | 35° | 20–55° | 45° | 40–50° |
| Aim only, mouth fixed at 1.03 m | 45° | 20–60° | 40° | 35–45° |
| Aim only, mouth fixed at 0.73 m (five-sided box) | 35° | 20–55° | 45° | 40–50° |

Reading:
- **Same best angle?** Yes: 45° ± 5° for evenness in most rows, 40° for the shared zone in all rows that have a
  peak. The exceptions are the same ones the reports found (pointed lobe, central zone only, standing only).
- **Same flatness?** Evenness is at least as flat as the reports say (15–60° within 0.5 dB). The shared zone is
  less flat than their summaries say: 35–45° within 2 m², 35–50° within 3 m².
- Position ladder at a fixed 45° aim, identical cells: spread 2.31 / 2.45 / 2.64 / 2.68 / 3.06 / 3.37 dB for the
  mouth 0.40 / 0.55 / 0.73 / 0.76 / 1.03 / 1.20 m from each wall.

### 3.3 Bass (`rbass.py`) [C]

Rigid-wall modal sum of the 6.24 × 5.81 × 2.84 m room (374 modes below 300 Hz), one decay time for all modes,
four in-phase point sources at the 21-inch positions my geometry gives, 192 listening points, 28–100 Hz in 1 Hz
steps. Second method: the driver pair with its seven images in the floor and the two near walls, no room.

| Yaw | Level 28–100 Hz re 0° (dB) | 28–50 Hz | 50–100 Hz | Seat-to-seat variation (dB) | Worst-tenth deficit (dB) | No-room estimate, 28–100 Hz (dB) |
|---|---|---|---|---|---|---|
| 0° | 0.0 | 0.0 | 0.0 | 6.6 | 12.9 | 0.0 |
| 15° | −1.5 | −0.7 | −1.8 | 6.8 | 13.4 | −1.2 |
| 30° | −2.5 | −1.2 | −3.1 | 6.8 | 13.3 | −2.0 |
| 45° | −2.8 | −1.4 | −3.5 | 6.9 | 13.3 | −2.3 |
| 60° | −2.5 | −1.2 | −3.1 | 6.8 | 13.5 | −2.0 |
| 90° | 0.0 | 0.0 | 0.0 | 6.6 | 13.0 | 0.0 |
| Five-sided box, 45° | −0.1 | — | −0.2 | 6.7 | 12.9 | — |

Yes, the position change that comes with the angle matters at 28–100 Hz — for level, not for evenness, and
mostly above 70 Hz (item 20). Report 45's direction, size and mechanism all hold.

### 3.4 Openings, wall power, 100–200 Hz (`rextra.py`) [C]

- Opening level re floor energy mean: +1.3 dB at 0°, −4.4 at 20°, −6.3 at 40°, −6.1 at 45°, −5.2 at 60°,
  −6.3 at 90°. Supports report 44's column.
- First-surface power, near side wall / front wall: 32 % / 1 % at 0°, 2.7 % / 2.8 % at 45°, 1 % / 32 % at 90°;
  the sum is least (5.5 %) at 45°. Supports both reports.
- 12-inch pair, 100–200 Hz, level re 0°: +1.3 dB at 30°, +1.4 dB at 45°, +1.2 dB at 60°, −0.2 dB at 90°,
  −0.1 dB for the five-sided box. Evenness 6.1–6.4 dB throughout.

---

## 4. Limits of this review

- My coverage sweep is cruder than either report (no reflections, four bands, one made-up lobe). It can
  confirm or contradict the *shape* of the answer, not its decimals. Its absolute spread (3.1 dB) is higher
  than the reports' because reflections fill in the quiet places.
- My bass model has rigid walls and one decay time; it has no openings, no soffit and no stack.
- I did not re-run the analysts' main sweeps (`run_all.py`, `sweep.py`, `bass.py`) because they write their
  output files in place; I re-ran the three control scripts to separate files and checked the report tables
  against the saved chart data (they match).
- Item 27 is an estimate from one formula.
- Nothing in this review, or in the three reports, has been measured.
