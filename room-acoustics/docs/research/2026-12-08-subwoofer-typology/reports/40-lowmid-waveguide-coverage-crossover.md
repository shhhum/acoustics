# 40 — Small waveguide on the low-mid drivers: directivity, crossover and alignment

Date: 2026-12-10. Author: coverage / crossover analyst (Claude Fable 5.2 subagent), for the lead engineer. Owner: shhhum.
Scripts and raw outputs: `scripts/followup6/coverage/` (list at the end).

**Labels.** [C] = computed here from a stated model. [DS] = maker's datasheet. [E] = estimate / rule of thumb.
[M] = from memory, not checked. **Nothing is measured.**

**Scope.** This report covers only where the sound goes (directivity), the hand-over to the horn, time alignment and
the room-level effect. Whether a short horn raises the efficiency or the excursion headroom of the 12-inch pair
(horn loading) is a different question and is not answered here.

## Verdict

**On coverage, crossover and alignment a small waveguide does not pay. It changes almost nothing in the 100–400 Hz
band, and the little it changes goes the wrong way.**

1. **It cannot shape the pattern below 400 Hz.** A mouth of 0.33 × 0.40 m (or 0.68 × 0.40 m shared) is smaller than
   the wavelength (0.86 m at 400 Hz, 1.7 m at 200 Hz). The sound leaves the mouth as if from a flat panel of the
   same size. Horizontal −6 dB width at 400 Hz: 103° as built, 97–100° with any of the waveguides. Vertical: no
   −6 dB point at all up to 500 Hz, with or without [C].
2. **Depth (0.10–0.30 m) makes no difference to the pattern** (< 2°, < 0.1 dB) [C]. The pattern is set by the mouth
   size; the box width fixes that at 0.68 m, which the two cones already span.
3. **The hand-over to the ME464 does not improve and cannot move.** The low-mid section is already *narrower*
   horizontally than the horn at 400–450 Hz (103° / 88° against "no control" for the horn); the waveguide makes it
   5° narrower still. The only gain is vertical and only above 600 Hz, where the crossover cannot go.
4. **Alignment is a non-issue in itself** — recessing the cones 0.1–0.3 m shortens the delay the DSP puts on the
   low-mid from 1.3–1.7 ms to 0.5–1.5 ms. It must be re-set (leaving the old value costs 0.6 / 2.6 / 6.9 dB at
   400 Hz for 0.1 / 0.2 / 0.3 m) but that is one number in the DSP.
5. **One real cost the DSP cannot fix:** a 0.40 m tall mouth fills the 0.42 m box, so the low-mid's acoustic centre
   drops to the middle of the box. The design relies on the cones being mounted high (0.41 m below the horn centre,
   report 24). At 0.525 m the crossover dip for a person lying 1.5 m away grows from −1.9 to −3.3 dB at 400 Hz and
   from −3.2 to −5.6 dB at 500 Hz [C].
6. **Listeners:** the largest change is −0.7 dB at 400 Hz for someone lying 1.5 m from the stack; everyone else
   ≤ 0.2 dB [C]. **Room:** evenness changes by ≤ 0.04 dB and the share of sound hitting walls first by
   ≤ 1.5 percentage points at 100–315 Hz [C]. Both are far below the model's ±2 dB uncertainty.

The Altec Voice of the Theatre works because it is a different size: a 15-inch cone in a horn whose mouth is roughly
as wide as our whole box and a good deal taller, crossed at 500–800 Hz, where that mouth is about one wavelength
across. Scaled to our band (pattern control at 200 Hz) the mouth would have to be about 1.4 m wide [E, Keele rule].

## Numbers

### 1. −6 dB beamwidth of the low-mid section [C]

"Beamwidth" = the angle over which the level stays within 6 dB of the on-axis level. 180° = never drops 6 dB in front
of the baffle. H = horizontal, V = vertical. Cone centres 0.35 m apart.

| Frequency | As built (two 12-inch, flat baffle) H / V | Waveguide per driver, 0.33 × 0.40 m mouth H / V | One shared mouth 0.68 × 0.40 m H / V | Two point sources (lower bound) H |
|---|---|---|---|---|
| 100–250 Hz | 180 / 180 | 180 / 180 | 180 / 180 | 180 |
| 315 Hz | 167 / 180 | 143 / 180 | 150 / 180 | 180 |
| 400 Hz | 103 / 180 | 97 / 180 | 99 / 180 | 109 |
| 450 Hz | 88 / 180 | 83 / 180 | 85 / 180 | 93 |
| 500 Hz | 78 / 180 | 73 / 180 | 75 / 180 | 82 |
| 630 Hz | 60 / 180 | 57 / 111 | 58 / 111 | 62 |
| 800 Hz | 46 / 180 | 44 / 81 | 45 / 81 | 48 |

- Waveguide depth 0.10 / 0.20 / 0.30 m and the "flat wavefront" bound all give the same row within 2° (vertical at
  630 Hz: 113 / 111 / 111 / 110°).
- Horizontally nothing changes because the two cones already form a source 0.61 m wide in a 0.70 m box; a mouth of
  0.68 m is only 11 % wider.
- Vertically the mouth (0.40 m) is taller than the cone (0.26 m), so the waveguide does narrow the vertical pattern —
  but only above about 550 Hz, which is the horn's band.

Level 45° off axis, dB relative to on-axis (horizontal / vertical) [C]:

| Frequency | As built | Waveguide per driver | Shared mouth |
|---|---|---|---|
| 200 Hz | −1.0 / −0.1 | −1.2 / −0.4 | −1.2 / −0.4 |
| 315 Hz | −2.7 / −0.3 | −3.1 / −1.0 | −3.0 / −1.0 |
| 400 Hz | −4.7 / −0.5 | −5.3 / −1.6 | −5.1 / −1.6 |
| 500 Hz | −8.2 / −0.8 | −9.2 / −2.6 | −8.6 / −2.6 |

Directivity index (DI: how many dB louder on axis than the same sound power spread evenly over the front half-space;
3.0 dB = no control) [C]:

| Frequency | As built | Waveguide per driver (change) | Shared mouth (change) |
|---|---|---|---|
| 100 Hz | 3.2 | 3.3 (+0.1) | 3.3 (+0.1) |
| 200 Hz | 3.8 | 4.0 (+0.3) | 4.0 (+0.2) |
| 315 Hz | 4.8 | 5.5 (+0.7) | 5.4 (+0.6) |
| 400 Hz | 5.8 | 6.8 (+1.0) | 6.7 (+1.0) |
| 500 Hz | 7.0 | 8.5 (+1.5) | 8.4 (+1.4) |

- The DI change is the most on-axis level the *pattern* can give for the same radiated power: +0.1 to +0.3 dB at
  100–200 Hz (where the kick drum is), +1.0 dB at the very top of the band. It does not rescue the +1.4 dB margin.

Geometry facts behind this [C / E]:

- Wavelength / half wavelength: 3.43 / 1.72 m at 100 Hz, 1.72 / 0.86 m at 200 Hz, 0.86 / 0.43 m at 400 Hz.
- A straight-sided waveguide from a 0.26 m cone to a 0.33 × 0.40 m mouth has walls only 13–39° apart horizontally and
  26–70° vertically (depth 0.30 → 0.10 m). By the mouth-size rule (Keele [E]) such a mouth holds those angles only
  above 890–5,700 Hz. In our band it is a short duct, not a horn.
- Mouth needed to *hold* a 90° pattern down to 400 / 200 / 100 Hz: 0.69 / 1.39 / 2.78 m wide. To hold 60° vertically
  at 400 Hz: 1.04 m tall [E, Keele K = 25,000].
- Air volume of one waveguide: 10 / 20 / 29 L at 0.10 / 0.20 / 0.30 m, so 20–58 L for the pair, against 110 L net and
  about 64 L of spare room in the box envelope (report 31) [C].

### 2. Pattern match at the hand-over [C; ME464 from the digitised B&C map, DS]

| Frequency | ME464 H / V | As built H / V | Waveguide per driver H / V | Shared mouth H / V |
|---|---|---|---|---|
| 400 Hz | 180 / 180 (no control) | 103 / 180 | 97 / 180 | 99 / 180 |
| 450 Hz | 180 / 180 | 88 / 180 | 83 / 180 | 85 / 180 |
| 500 Hz | 124 / 129 | 78 / 180 | 73 / 180 | 75 / 180 |
| 630 Hz | 91 / 96 | 60 / 180 | 57 / 111 | 58 / 111 |

- The ME464 is nominally 80° × 60° [DS] but holds that only above roughly 700–900 Hz. At 400–450 Hz the digitised
  map shows no −12 dB contour, i.e. no control.
- Horizontal mismatch at 400 Hz (horn minus low-mid): +77° as built, +83° / +80° with the waveguides. Slightly worse.
- Vertical mismatch at 400–500 Hz: unchanged (the low-mid has no vertical control either way).
- The low-mid's horizontal width falls to 90° at 443 Hz as built, 423 Hz (per driver) or 431 Hz (shared). The waveguide
  *lowers* the frequency at which the low-mid becomes too narrow, by about 15–20 Hz.
- **Moving the hand-over up** (to 630 Hz, where the waveguide gives 111° vertical against the horn's 96°): the
  horizontal width is then 57° against 91°, the crossover dip for a close lying listener is −5.5 dB (report 36) and
  the cone pair has no margin for it (−0.2 dB, Addendum 6). Not helped.
- **Moving it down:** set by the horn and its driver (about 400 Hz, Addendum 6), not by the low-mid. Not helped.

### 3. Path-length alignment [C from the given 0.46–0.60 m]

The horn's diaphragms sit 0.46–0.60 m behind the horn mouth. As built the cones sit in the same plane as the mouth,
so the DSP delays the low-mid way.

| Cones recessed by | Offset to delay out | Delay on the low-mid | If the old delay were left in: loss at 400 Hz | Loss at the 100 Hz sub hand-over |
|---|---|---|---|---|
| 0 (as built) | 0.46–0.60 m | 1.34–1.75 ms | 0 | 0 |
| 0.10 m | 0.36–0.50 m | 1.05–1.46 ms | −0.6 dB | −0.04 dB |
| 0.20 m | 0.26–0.40 m | 0.76–1.17 ms | −2.6 dB | −0.15 dB |
| 0.30 m | 0.16–0.30 m | 0.47–0.87 ms | −6.9 dB | −0.33 dB |

- One sample of delay is 7 mm at 48 kHz. Resolution is not a limit. With per-way delay the recess **does not matter**;
  it just has to be measured and re-entered. A recess makes the offset smaller, never zero.
- What delay cannot fix is the *vertical* distance between the two sources. Crossover dip (level at the crossover
  frequency relative to a perfect sum; LR4 = 24 dB/octave filters; aligned for a seated listener at 3 m):

| Case | 400 Hz: lying 1.5 m / standing 1.5 m | 450 Hz | 500 Hz |
|---|---|---|---|
| As built, cones mounted high (0.41 m below the horn centre) | −1.9 / −0.7 dB | −2.5 / −0.9 | −3.2 / −1.1 |
| Cones centred in the box (0.49 m, report 24) | −2.8 / −1.1 | −3.7 / −1.4 | −4.8 / −1.7 |
| 0.40 m mouth centred in the 0.42 m box (0.525 m) | −3.3 / −1.3 | −4.3 / −1.7 | −5.6 / −2.1 |
| As built height, low-mid phase centre 0.30 m further back (bound) | −3.1 / −0.6 | −4.0 / −0.8 | −5.2 / −1.0 |
| Both of the last two (worst case) | −4.6 / −1.2 | −6.3 / −1.5 | −8.4 / −1.9 |

- Seated listeners and everyone at mid-room (3.2 m): ≤ 0.9 dB in every case.
- "Phase centre further back" = if the sound behaves as though it still comes from the recessed cone rather than from
  the mouth. At 400 Hz the mouth is smaller than half a wavelength, so the mouth is the more likely origin [E]; the row
  is an upper bound.
- To keep the 0.41 m spacing the mouth would have to be about 0.19 m shorter (top edge at the box top, centre 0.095 m
  down), which removes the vertical narrowing that was the waveguide's only effect.

### 4. Lying, seated and standing listeners [C]

Change in direct level from the waveguide's pattern, dB relative to as built (each option equalised flat on its own
axis; low-mid centre 1.30 m, axis horizontal; listener on the stack's axis = room diagonal). Per-driver waveguide and
shared mouth agree within 0.01 dB on the diagonal.

| Listener | Angle below the low-mid axis | 200 Hz | 250 Hz | 315 Hz | 400 Hz |
|---|---|---|---|---|---|
| Lying, 1.5 m | 34° | −0.16 | −0.26 | −0.41 | −0.67 |
| Seated, 1.5 m | 15° | −0.04 | −0.06 | −0.09 | −0.14 |
| Standing, 1.5 m | 11° above | −0.02 | −0.03 | −0.05 | −0.08 |
| Lying, mid-room 3.19 m | 17° | −0.05 | −0.07 | −0.12 | −0.19 |
| Seated, mid-room | 7° | −0.01 | −0.01 | −0.02 | −0.03 |
| Standing, mid-room | 5° above | 0.00 | −0.01 | −0.01 | −0.02 |
| Lying 1.5 m, 45° to the side (along a wall) | — | −0.26 | −0.41 | −0.66 | −1.06 (−0.9 shared) |

- No listener gains. The largest loss is 0.7 dB (1.1 dB off to the side) at the top of the band, for the closest
  lying listeners — the same people who already have the crossover dip.
- With the mouth centre dropped to the box centre (1.185 m) the figures are −0.51 dB (lying 1.5 m, 400 Hz) and
  −0.18 dB (standing 1.5 m). Same size.

### 5. Room level, 100–400 Hz [C]

Front pair, toed in 45°, exact room, three ear heights, 1 m keep-out at each stack. Image-source energy model
(`hmodel.py`), only the directivity object changed. Change relative to as built, project wall model:

| Quantity | Band | Waveguide per driver | Shared mouth | For scale: no directivity at all (one point source) |
|---|---|---|---|---|
| Evenness (sd of level over the floor; as built 1.90 / 1.99 dB) | 100–160 / 200–315 Hz | −0.01 / −0.04 dB | −0.01 / −0.04 dB | +0.01 / +0.05 dB |
| Mean level for the same on-axis level | 100–160 / 200–315 Hz | −0.09 / −0.32 dB | −0.08 / −0.30 dB | +0.26 / +0.88 dB |
| Quietest tenth of the floor | 100–160 / 200–315 Hz | −0.07 / −0.25 dB | −0.06 / −0.22 dB | +0.26 / +0.82 dB |
| Direct sound over wall bounces | 100–160 / 200–315 Hz | +0.06 / +0.23 dB | +0.05 / +0.19 dB | −0.27 / −1.06 dB |
| Posture means (lying / seated / standing) | 200–315 Hz | −0.35 / −0.31 / −0.31 dB | −0.32 / −0.28 / −0.28 dB | — |
| Share of power whose first surface is a wall (as built 55.1 / 51.8 %) | 100–160 / 200–315 Hz | 55.4 / 53.2 % | 55.4 / 53.3 % | 56.3 / 56.3 % |

- Same table with a shadow behind the box (second rear-radiation assumption): evenness −0.01 / −0.01 dB, wall-first
  share 35.8 → 36.0 % and 32.2 → 33.0 %. With walls reflecting 50 %: evenness −0.01 / −0.04 dB. Same conclusion in
  all four combinations.
- The wall-first share goes very slightly **up**, not down: the waveguide narrows the pattern vertically (less to
  floor and ceiling) but not horizontally, so a larger fraction of what is left goes sideways.
- Nothing here is material. The whole span from "no directivity at all" to "as built" is only 0.05 dB of evenness
  and 4.5 points of wall share in the 200–315 Hz band.

## Method

- **Source model (`lmsrc.py`).** Far-field (Fraunhofer) pattern of sources lying in the plane of an infinite flat
  baffle.
  - As built: two rigid circular pistons, radius 0.130 m (from Sd 531 cm² [DS 12NW100]), centres 0.35 m apart.
  - Waveguide per driver: two rectangular mouths 0.33 × 0.40 m, 0.35 m apart, uniform amplitude.
  - Shared horn: one rectangular mouth 0.68 × 0.40 m, uniform amplitude.
  - **Phase assumption.** The wavefront in the mouth is an arc centred where the straight walls would meet
    (radius = depth × mouth ÷ (mouth − throat), throat = 0.26 m cone, or 0.61 m for the shared mouth's width). A flat
    wavefront is run as the "most directive possible" bound. Why uniform amplitude is defensible: below the first
    cross-mode of the mouth (429 Hz for 0.40 m, 520 Hz for 0.33 m, 504 Hz for the shared mouth driven symmetrically)
    only a plane wave travels down a short duct, so the mouth field is close to uniform.
  - Lower bound on directivity: two point sources at the cone centres.
- **Listeners (`analysis.py`).** Off-axis angle from geometry, pattern from the source model, direct sound only.
- **Crossover dip (`align.py`).** Same formula as report 36 (`handover.py`), extended with a front-back offset.
- **Room (`room.py`).** `hmodel.py` copied unchanged; `lmsrc.Src.att` passed in place of `Horn.att`. Bands of three
  1/3-octave frequencies; wall reflectance 0.21 / 0.11 / 0.11 (project wall model, `tops/coverage/model.py`); rear
  radiation run two ways (mirror image front/back, and a cardioid-like shadow).
- One variable at a time: every row differs from "as built" only in the source object. The lower mouth centre
  (a second variable) is shown separately.

## Control check (run before any new number; `control_out.txt`)

| Control | Recorded | Reproduced here |
|---|---|---|
| Coverage baseline, sd over the floor, 70×55 / 80×60 / 90×60, toe 45°, best tilt (report 35) | 2.14 / 1.98 / 1.87 dB | 2.140 / 1.977 / 1.873 dB |
| Report 26 control: aiming model vs `tops/coverage/model.py` direct sound | 0.0000 dB | 0.0000 dB |
| Report 36 pair beamwidth, 0.335 m spacing, 400 / 450 / 500 / 630 / 800 Hz, with my own source model | 109 / 93 / 82 / 62 / 48° | 109.1 / 92.8 / 81.3 / 62.3 / 48.1° |
| Report 36 pair vertical width at 1 kHz | 137° | 136.5° |
| Report 36 crossover dip, lying 1.5 m, 400 / 450 / 500 Hz | −1.9 / −2.5 / −3.2 dB | −1.92 / −2.49 / −3.15 dB |
| Aperture integral vs analytic; uniform-line −6 dB width vs textbook | — | 3 × 10⁻⁵; 44.7° vs 44.7° |

All pass. Two notes on earlier numbers:

- This report uses 0.35 m cone spacing (the brief); report 36 used 0.335 m. That alone moves the as-built width at
  400 Hz from 109° to 103°.
- Report 27 quotes 112° / 83° / 49° at 400 / 500 / 800 Hz for the plain pair; I get 103 / 78 / 46° at 0.35 m and
  109 / 81 / 48° at 0.335 m. Report 27's figure implies a slightly closer spacing. Its conclusion ("at most 112° → 95°
  at 400 Hz for an ideal 0.70 m mouth") agrees in kind with this report (103° → 97–99°).

## Limits and uncertainty

- **Nothing measured.** All patterns are textbook diffraction of an assumed mouth field.
- **Infinite baffle.** The real baffle is 0.70 m wide (the stack is about 2 m tall, in a corner). Below about 250 Hz
  the box radiates almost equally to the rear; the model's front-hemisphere widths are then optimistic for every
  option equally. The room runs bracket this with two rear-radiation assumptions.
- **What the source model cannot capture:**
  - diffraction at the box edges and the waveguide lips;
  - the resonance of the recess itself (reports 27 / 31: a bump of several dB near 200–250 Hz for recesses deeper
    than about 0.1 m; upper bounds +6 to +11 dB) — this changes the on-axis response and the EQ, not the pattern;
  - any change in efficiency, excursion or cone loading from the horn (out of scope here);
  - non-uniform mouth field above about 430–520 Hz, and the two cones' separate contributions to a shared mouth;
  - the horn above it and the sub below it as obstacles; the near corner walls except through the image sources.
- **Size of the error [E]:** ±10° on beamwidths at 400 Hz, ±0.5 dB on the off-axis differences between options.
  The conclusion does not depend on it: the two bounding cases (two point sources and a perfectly flat mouth
  wavefront) are only 109° and 97° apart at 400 Hz and within 1 dB at every listener.
- **Room model:** energy sums, no interference, no room modes. Below roughly 200 Hz the real response is dominated by
  individual room modes; the model only says how much the *change in directivity* could shift the average. ±2 dB
  absolute (report 35), differences between options much better than that.
- **Crossover dip:** ideal LR4 filters, point sources, direct sound only; the as-built 0.41 m spacing is taken from
  reports 23 / 24. From the box dimensions alone (0.975 m base, 0.42 m box, horn centre about 1.70 m) a 12-inch frame
  at the very top of the box gives about 0.47–0.49 m [C], so 0.41 m may itself be optimistic. That needs checking on
  the drawing; it affects the baseline, not the comparison.
- **Horn path 0.46–0.60 m** is the range given in the brief; the true acoustic delay of the DCX464 on the ME464 must
  be measured (impulse response) whatever is decided.
- **Altec comparison** is from memory and a brief web check; exact 828 cabinet horn dimensions were not found.

## What would change the answer

- A low-mid mouth of about 0.7 m wide **and** 1 m tall would start to hold a pattern at 400 Hz. It does not fit the
  0.42 m box or the 2.00 m stack.
- If the loading analysis shows a real efficiency or excursion gain from a short horn, the coverage cost found here is
  small enough to accept — *provided the mouth centre stays high* (item 5 of the verdict) and the recess resonance is
  dealt with.
- A measurement of the prototype's low-mid polar at 315–500 Hz would replace all of section 1.

## Files (`scripts/followup6/coverage/`)

| File | What |
|---|---|
| `control.py`, `control_out.txt` | The five controls above |
| `lmsrc.py` | Source models (pistons, point sources, rectangular mouths with wavefront curvature) |
| `align.py` | LR4 sum and path-difference helpers |
| `analysis.py`, `analysis_out.txt`, `analysis_results.json` | Sections 1–4 |
| `room.py`, `room_out.txt`, `room_results.json` | Section 5 |
| `hmodel.py` | Unchanged copy of `followup5/coverage/hmodel.py` |
| `aim_model.py`, `me464_directivity_digitised.json` | Unchanged copies from `followup4/aiming/` |

Re-run: `python3 control.py && python3 analysis.py && python3 room.py` (python3 + numpy only; about 1 minute).

## Sources

- B&C 12NW100 (Sd 531 cm²) and ME464 / DCX464 data: as cited in reports 19, 26 and 36
  (https://marketing.bcspeakers.com/ME464.pdf, https://www.bcspeakers.com/en/products/horn/1-4/0/ME464).
- Keele mouth-size rule (K ≈ 25,000 deg·m·Hz) and the project's coverage model: reports 18, 35.
- Altec A7 "Voice of the Theatre": 15-inch woofer on a short front horn in a bass-reflex cabinet, 800 Hz crossover —
  https://enjoythemusic.com/magazine/valve/vol6_1994/altec_alternatives.htm ; 500 or 800 Hz crossover variants and the
  825 / 828 cabinets — https://www.diyaudio.com/community/threads/altec-lansing.91372/page-4 (forum, not verified);
  builder's notes — https://tnt-audio.com/casse/altec_a7_clones_e.html . Cabinet about 1.07 × 0.76 × 0.61 m [M].
- Reports 24 (0.41 / 0.49 m spacing), 27 and 31 (recess resonance, spare box volume), 36 and 37 (hand-over, withdrawn
  numbers not used).
