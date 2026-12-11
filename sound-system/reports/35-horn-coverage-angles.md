# 35 — Which horn coverage angles and mouth size does this room want?

Date: 2026-12-10. Author: coverage-modelling subagent (Claude, Fable 5.2), for the lead engineer. Owner: shhhum.
Question from the owner: *"ME464 was recommended but I am not sure we did a full analysis of how we arrived at
that shape. If not, run the analysis."*
This report covers one part of that: the best coverage **angles** and **mouth size** for this room, found by
modelling, independent of what is on sale. (Catalogue alternatives and custom-horn profiles are other reports.)

Scripts, raw outputs and chart data: `scripts/followup5/coverage/`
(`hmodel.py` model, `control.py`, `validate_me464.py`, `run_sweep.py`, `tables.py`, `extras.py`, their `*_out.txt`,
`sweep_results.json` = all 6,996 cases, `chart_data.json` = web-chart series).

**Labels.** [C] computed by the scripts above. [DS] datasheet with URL. [M] from memory, unverified. [E] estimate.
**Nothing here is measured.**

---

## 1. Short answer

The earlier study had **not** done this analysis: it picked the ME464 because it is the horn B&C sells for the
DCX464 and because it works down to 300 Hz, and it compared only four angle sets with a simpler lobe shape.
Having now swept 35 angle sets, 8 mouth sizes, 6 toe-in angles and 6 tilts:

1. **70° × 55° is not the model's optimum, but it is inside the "cannot tell apart" band.** The model prefers a
   wider horizontal angle: evenness improves steadily from 50° to 120°. Against 70 × 55, a 90 × 60 horn of the
   same size is 0.27 dB more even (spread 2.14 → 1.87 dB), raises the quietest tenth of the floor by 1.3 dB and
   sends 0.6 dB more sound at the walls and ceiling relative to the listeners [C]. Model uncertainty off axis
   is about ±2 dB, so **70 × 55, 80 × 60, 90 × 60 and 100 × 50 are ties**. Only horns of 60° horizontal or
   narrower are worse by an amount worth caring about (50 × 40: quietest tenth −2.5 dB) [C].
2. **Vertical angle hardly changes evenness** (≤ 0.06 dB between 40° and 80°) [C]. It trades two other things:
   40° keeps 4 points more of the power off the ceiling but makes the lying/standing difference near a stack
   1.2 dB worse; 80° does the opposite. 55–60° is a sensible middle. No case for changing it.
3. **The big mouth does not make the level more even.** It buys *directivity at 500 Hz–2 kHz*: against a
   270 mm horn the ME464-size mouth gives +3.5 dB directivity at 500 Hz–1 kHz and +1.4 dB at 1–2 kHz, 2.6 dB
   more direct sound relative to wall/ceiling reflections at 500 Hz–1 kHz, and it cuts the change in tonal
   balance across the floor from 3.6 to 1.4 dB [C]. Above 2 kHz mouth size makes no difference. A mouth larger
   than the ME464 (up to the 0.70 m box width) adds ≤ 0.3 dB to anything [C].
4. **Toe-in and tilt are flat near the current settings.** For 70 × 55, toe-in 40–50° is within 0.03 dB of the
   best evenness, and 45° is also where stereo overlap peaks. Tilt 10–15° down is the flat bottom [C].
5. **Rear tops, if added later, do not change the answer.** The ranking of angles is the same with four tops;
   the rear pair improves evenness by 0.2–0.3 dB whatever the horn [C].

**Recommendation: keep the ME464 shape.** On coverage alone a 90° × 55–60° horn with the same mouth would be
marginally better for evenness and marginally worse for reflections; neither difference is large enough to be
trusted from a model. The property that matters and is robust is the **mouth size (about 0.5–0.6 m in both
directions)**, and the ME464 has it. Do not go narrower than 70° horizontal. Do not go smaller than about
0.45 m in mouth height.

---

## 2. Terms used once

- **Coverage angle**: the angle between the two directions where the horn is 6 dB quieter than straight ahead.
  "70 × 55" means 70° wide, 55° tall.
- **Pattern control frequency**: a horn only holds its coverage angle above a frequency set by its mouth size
  (Keele's rule: f = 25,000 / (angle in degrees × mouth in metres) [M]). Below it the sound spreads out toward
  "all directions". ME464: 620 Hz horizontally, 900 Hz vertically [C].
- **Directivity index (DI)**: how much louder the horn is straight ahead than a source that radiates the same
  power equally in all directions. Higher DI = less power sprayed away from the aim point.
- **Toe-in**: here, the angle between the horn's aim and the room's front-to-back direction. 0° = firing straight
  down the room, 45° = along the diagonal (current design). **Tilt**: degrees the horn is aimed down.
- **sd (standard deviation)**: the typical spread of level across the floor, in dB. Lower = more even.
- **10th–90th percentile spread**: the level difference between the quiet tenth and the loud tenth of positions.
- **Direct-to-reflected ratio**: direct sound from the horns divided by what arrives after bouncing off walls
  and ceiling. Higher = clearer.

---

## 3. Method

**Model.** `hmodel.py` extends `scripts/tops/coverage/model.py`: for each top, the direct path plus floor,
ceiling, floor+ceiling and one wall bounce (25 paths), summed as energy. Changes:

| Item | Value | Source |
|---|---|---|
| Room | 6.24 × 5.81 × 2.84 m | Addendum 3 |
| Horn mouth centre | 0.76 m from each wall, 1.70 m high | report 30, item 9 |
| Listening floor | 0.2 m grid, ≥ 0.3 m from walls, ≥ 1.0 m from a stack; ears at 0.3, 0.9, 1.6 m pooled | task brief |
| Bands | 500–1k, 1–2k, 2–4k, 4–8k, 8–16k (three frequencies each) | |
| Broadband level | pink noise, A-weighted, on-axis response equalised flat | as model.py |
| Reflectances (energy) | floor 0.90, ceiling 0.50, walls 0.12–0.16; "moderate walls" what-if 0.50 | model.py [E] |
| Side openings | 2.91–3.88 m from the front wall, 2.16 m high | report 17 |

**Horn.** Separate horizontal and vertical −6 dB angles. Each holds above its Keele frequency and widens smoothly
below it. Above 8 kHz the pattern narrows as √(8 kHz / f) (fitted to the ME464 map, applied to all horns [E]).
Lobe shape: attenuation = −6 dB × (off-axis angle ÷ half-angle)^p, floor −30 dB.

**Controls, all run before the sweep** (`control_out.txt`) [C]:

| Control | Result |
|---|---|
| Re-run `tops/coverage/model.py` for four cases and compare with the saved `sweep.json` | identical (0.00 dB) |
| `hmodel.py` in legacy mode against `model.py`, all 25 paths, both tops | 0.000000 dB |
| Left/right and front/rear mirror shortcut against explicit calculation | 4 × 10⁻¹³ dB |
| `followup4/aiming/control.py` | still passes (0.0000 dB) |
| Power budget sums to 100 % | yes |

**Validation against the digitised ME464 map** (`validate_out.txt`). The B&C map
[DS: https://marketing.bcspeakers.com/ME464.pdf] shows contours at −12, −18, −24 dB only. I evaluated the
parametric horn at each digitised contour angle and compared with the contour's level [C]:

| Parametric form | Error, all contours (rms) | Error, −12 dB contour only (rms) |
|---|---|---|
| Old form (reports 18–26): 70 × 55, bell-shaped lobe (p = 2) | 4.5 dB | 6.0 dB |
| **This study: 70 × 55, p = 1.3** | **3.0 dB** | **1.2 dB** |
| Web-page nominal 80 × 60, p = 1.3 | 3.7 dB | 1.8 dB |
| Free fit: 60 × 52, p = 1.2 | 2.2 dB | — |

- p = 1.3 is the only shape that agrees with **both** B&C's stated 70° × 55° at −6 dB **and** the digitised
  −12 dB contour (about 120° × 100° wide). The real horn has a pointed top and wide skirts.
- The bell-shaped lobe used earlier is too steep: it puts −12 dB at ±49° where the map shows ±60°.
- Worst band: 1–2 kHz (3.7 dB rms), where the real horn's vertical pattern wobbles (waist at 1 kHz).
- The map says nothing inside −12 dB, so lobe shape and −6 dB angle can be traded against each other
  (p = 1.0 fits with 56 × 44; p = 2.0 with 90 × 80). This is the main source of the ±2 dB uncertainty.

**"Best tilt"** in the tables = the tilt (0 to −25° in 5° steps) with the lowest pooled sd for that case.

---

## 4. (a) Is 70 × 55 near the optimum?

Front pair, ME464-size mouth, toe-in 45°, best tilt. 70 × 55 is the current horn. All [C], `tables_out.txt` §1–2.

**Evenness: sd of level over the floor, dB (lower is better)**

| Horizontal \ Vertical | 40° | 50° | 55° | 60° | 80° |
|---|---|---|---|---|---|
| 50° | 2.69 | 2.67 | 2.67 | 2.67 | 2.66 |
| 60° | 2.40 | 2.37 | 2.37 | 2.36 | 2.36 |
| **70°** | 2.19 | 2.15 | **2.14** | 2.13 | 2.13 |
| 80° | 2.05 | 2.00 | 1.99 | 1.98 | 1.96 |
| 90° | 1.95 | 1.90 | 1.88 | 1.87 | 1.85 |
| 100° | 1.89 | 1.83 | 1.81 | 1.80 | 1.77 |
| 120° | 1.82 | 1.76 | 1.74 | 1.73 | 1.69 |

**10th–90th percentile spread, dB**

| H \ V | 40° | 50° | 55° | 60° | 80° |
|---|---|---|---|---|---|
| 50° | 6.8 | 6.9 | 6.8 | 6.8 | 6.9 |
| 60° | 6.2 | 6.1 | 6.1 | 6.0 | 6.0 |
| **70°** | 5.6 | 5.5 | **5.4** | 5.4 | 5.4 |
| 80° | 5.2 | 5.1 | 5.0 | 5.0 | 5.0 |
| 90° | 5.0 | 4.9 | 4.8 | 4.8 | 4.6 |
| 100° | 4.9 | 4.8 | 4.7 | 4.6 | 4.4 |
| 120° | 4.8 | 4.6 | 4.5 | 4.5 | 4.1 |

**Named alternatives against 70 × 55** (difference; + is the direction named in the column head)

| Horn | Evenness sd | 10–90 spread | Quiet-tenth level | Mean level | Posture gap near stack | Direct / (wall+ceiling) | Stereo overlap | Verdict |
|---|---|---|---|---|---|---|---|---|
| 50 × 40 | +0.55 worse | +1.4 | −2.5 dB | −1.6 dB | +0.3 | +1.0 dB | 0.52 | worse (beyond ±2 dB) |
| 60 × 40 | +0.26 worse | +0.8 | −1.6 dB | −1.1 dB | +0.6 | +0.8 dB | 0.62 | slightly worse / tie |
| **70 × 55** | 2.14 | 5.4 | −12.8 | −9.7 | 2.6 dB | 8.6 dB | 0.65 | reference |
| 80 × 60 | −0.16 | −0.4 | +0.8 dB | +0.5 dB | −0.1 | −0.4 dB | 0.69 | tie |
| 90 × 40 | −0.19 | −0.4 | +0.3 dB | 0.0 dB | +1.2 | +0.2 dB | 0.75 | tie; worse posture gap |
| 90 × 60 | −0.27 | −0.7 | +1.3 dB | +0.8 dB | +0.1 | −0.6 dB | 0.70 | tie (best of the ties) |
| 100 × 50 | −0.31 | −0.7 | +1.2 dB | +0.7 dB | +0.7 | −0.3 dB | 0.73 | tie |
| 120 × 60 | −0.41 | −1.0 | +2.1 dB | +1.5 dB | +0.4 | −1.1 dB | 0.69 | marginally more even; more wall energy |

Levels are dB relative to one top's on-axis level at 1 m. Posture gap = average over positions 1–2 m from a
stack of (loudest − quietest of lying / seated / standing). Stereo overlap = share of the floor where the
direct sound of the two tops is within 3 dB of each other.

**Why wider is more even (mechanism).** From a corner stack toed in 45°, the floor spans ±70° of horizontal
angle; only 75 % of it lies within ±35° (the 70° horn's −6 dB edges), 85 % within ±45° [C]. The people a
narrow horn misses are the ones near the side wall next to the stack and along the front, who are also far
from the other stack. A wider horn fills them in.

**What wider costs.**

| Where one top's power goes first (tilt −10°) | 60 × 40 | 70 × 55 | 90 × 60 | 120 × 60 |
|---|---|---|---|---|
| Through the listening zone (ear heights, > 1 m from the stack) | 68 % | 63 % | 60 % | 56 % |
| Soffit + ceiling | 16 % | 21 % | 22 % | 21 % |
| Rear wall (above ear height) | 9 % | 8 % | 7 % | 6 % |
| Front wall + own side wall | 2 % | 3 % | 5 % | 11 % |
| Far side wall | 3 % | 3 % | 3 % | 2 % |
| Floor within 1 m | 1 % | 2 % | 2 % | 2 % |
| Side openings | 0.9 % | 0.9 % | 0.9 % | 0.9 % |
| DI at 2–4 kHz | 14.3 dB | 12.5 dB | 11.1 dB | 9.9 dB |

- Each step wider lowers the DI, so the same driver is quieter on axis. Net of that, the mean floor level
  *per watt of sound* falls 0.5 dB from 70 × 55 to 90 × 60 and 1.1 dB to 120 × 60 [C]. The "+0.8 dB mean
  level" in the table above is relative to on-axis level and does not survive this correction.
- Direct-to-reflected ratio falls 0.6 dB (90 × 60) to 1.1 dB (120 × 60) [C].
- Side-opening level rises 0.7 dB (90 × 60) to 1.5 dB (120 × 60) relative to the floor average [C].

**If the walls are only moderately absorptive** (reflectance 0.5 instead of ~0.15): the level becomes more even
for every horn (70 × 55: 2.14 → 1.78 dB sd) and the ranking is unchanged, but the direct-to-reflected ratio
drops by about 4 dB for every horn (70 × 55: 8.6 → 4.4 dB; 90 × 60: 3.8; 120 × 60: 3.1; 60 × 40: 4.9) [C].
The price of a wide horn stays about the same in dB (0.6–1.3 dB) but is paid from a smaller reserve. In a
livelier room the argument tilts toward the narrower end of the tie band, i.e. toward keeping 70 × 55.

**Vertical angle.** Evenness is indifferent. What changes [C]:

| Vertical angle (70° horizontal) | Power to soffit + ceiling | Direct / ceiling reflections | Posture gap near stack at tilt −10° |
|---|---|---|---|
| 40° | 16 % | 16.0 dB | 4.8 dB |
| 55° | 21 % | 13.7 dB | 3.7 dB |
| 80° | 26 % | 10.1 dB | 2.4 dB |

A 40° horn must be tilted further (15–20°) to recover lying listeners, which costs standing listeners.
55–60° avoids both problems. **Negative result:** 90 × 40, a common "long-throw" pattern, is no better than
90 × 60 here and has a 1.1 dB larger posture gap.

**Alternative floor definition (check).** Counting only the central zone (≥ 1.5 m from the front wall, ≥ 0.5 m
from side walls, ≥ 0.8 m from the rear wall): 70 × 55 gives 1.94 dB sd, 90 × 60 1.74, 120 × 60 1.59 [C].
Same ranking, same size of differences.

---

## 5. (b) What does the big mouth buy?

Same 70° × 55° angles, toe-in 45°, tilt −10°, different mouth sizes [C] (`extras_out.txt` §3).

| Mouth (W × H, m) | Control from H / V | Evenness sd | Tonal balance spread* | Direct / (wall+ceiling), 500–1k | 1–2k | 2–4k | DI 500–1k | DI 1–2k |
|---|---|---|---|---|---|---|---|---|
| 0.27 × 0.27 (ME90 class) | 1320 / 1680 Hz | 1.88 dB | 3.6 dB | 4.9 dB | 7.2 | 8.3 | 7.4 dB | 10.9 |
| 0.38 × 0.30 (XT1464 class) | 940 / 1520 Hz | 2.02 | 2.8 | 5.5 | 7.6 | 8.4 | 8.8 | 11.5 |
| 0.45 × 0.40 | 790 / 1140 Hz | 2.09 | 2.2 | 6.6 | 8.2 | 8.5 | 9.9 | 12.0 |
| **0.575 × 0.505 (ME464)** | 620 / 900 Hz | 2.16 | **1.4** | **7.5** | 8.5 | 8.5 | **10.9** | 12.3 |
| 0.66 × 0.54 (largest inside the box) | 540 / 840 Hz | 2.18 | 1.1 | 7.8 | 8.5 | 8.5 | 11.2 | 12.3 |
| 0.70 × 0.54 (full box width) | 510 / 840 Hz | 2.19 | 1.1 | 7.8 | 8.5 | 8.5 | 11.2 | 12.3 |
| 0.40 × 0.54 (taller than wide) | 890 / 840 Hz | 2.08 | 2.1 | 7.5 | 8.5 | 8.5 | 10.2 | 12.2 |
| 0.66 × 0.30 (wider than tall) | 540 / 1520 Hz | 2.15 | 1.7 | 5.8 | 7.7 | 8.4 | 9.9 | 11.7 |

\* 10th–90th percentile spread across the floor of (500 Hz–1 kHz level minus 2–4 kHz level): how much the
tonal balance changes as you walk around.

Reading the table:

- **Evenness of overall level is not what the big mouth buys.** The small horn is nominally 0.28 dB *more*
  even, because below 1.3 kHz it sprays wide. That is a tie, and it is bought with the losses below.
- **Tonal consistency.** With a 270 mm horn the midrange (500 Hz–1 kHz) is wide while the presence band
  (2–4 kHz) is 70°, so off-axis listeners hear a mid-heavy balance: 3.6 dB spread, against 1.4 dB for the
  ME464 size. The 2.2 dB difference is at the edge of the ±2 dB uncertainty, but it follows directly from
  mouth size (the mechanism is not in doubt; the size is).
- **Reflected energy at 500 Hz–2 kHz.** 2.6 dB better direct-to-reflected ratio at 500 Hz–1 kHz, 1.3 dB at
  1–2 kHz, nothing above. At 500 Hz–1 kHz the small horn sends 29 % of its power at the soffit and ceiling and
  45 % through the listening zone; the ME464 size sends 25 % and 57 % [C].
- **Height matters more than width for reflections.** The ceiling is the most reflective surface the horn can
  hit (0.5 against 0.15 for the walls). A wide-but-short mouth (0.66 × 0.30) loses 1.7 dB of direct-to-reflected
  ratio at 500 Hz–1 kHz; a tall-but-narrow one (0.40 × 0.54) loses none, but loses tonal consistency.
  The ME464's near-square mouth is the right proportion.
- **Bigger than the ME464 is not worth it**: the largest mouth that fits the box adds 0.3 dB at 500 Hz–1 kHz.
  **Negative result** for a custom "fill the box" horn on coverage grounds.
- **Depth.** A straight-sided horn of ME464 mouth size needs about 0.45 m for 70 × 55 (actual 0.46 m [DS]),
  0.41 m for 90 × 60 and 0.64 m for 60 × 40 [E]. A narrow horn with a large mouth does not fit the 0.72 m box
  with the driver behind it; wide ones do.
- Not a coverage matter, but decisive: a 270–380 mm horn cannot be crossed at 400 Hz at all (report 20 lists
  their crossovers at 0.8–1.2 kHz). The ME464's 300 Hz cut-off [DS] is what lets the coaxial driver's mid
  section start at 400 Hz. Mouth size and low cut-off come together.

---

## 6. (c) Sensitivity to toe-in and tilt

**Toe-in**, ME464 mouth, best tilt [C] (`tables_out.txt` §3, `extras_out.txt` §2 and §6).

| Toe-in | 20° | 30° | 35° | 40° | **45°** | 50° | 55° | 60° |
|---|---|---|---|---|---|---|---|---|
| 70 × 55: sd, whole floor (dB) | 2.46 | 2.24 | 2.19 | 2.16 | **2.14** | 2.17 | 2.26 | 2.44 |
| 70 × 55: sd, central zone (dB) | 1.59 | 1.65 | 1.75 | 1.85 | 1.94 | 2.01 | 2.10 | 2.21 |
| 70 × 55: stereo overlap | 0.22 | 0.39 | 0.48 | 0.60 | **0.65** | 0.63 | 0.58 | 0.54 |
| 90 × 60: sd, whole floor (dB) | 1.93 | 1.81 | 1.80 | 1.81 | 1.87 | 1.96 | 2.09 | 2.27 |
| 90 × 60: stereo overlap | 0.26 | 0.41 | 0.54 | 0.63 | 0.70 | 0.77 | 0.74 | 0.71 |

- For 70 × 55, **45° is the best toe-in for whole-floor evenness and for stereo overlap at once**, and 40–50°
  is flat (± 0.03 dB). Building tolerance of ± 5° does not matter.
- Wider horns prefer less toe-in for evenness (90°: 35°; 120°: 30°) but then lose stereo overlap.
- If only the central zone counts, less toe-in looks more even (1.94 → 1.65 dB at 30°), because each top then
  covers its own half. But stereo overlap falls from 0.65 to 0.39: most people would hear one top. That trade
  is not worth making for a stereo system. **Negative result** for reducing toe-in.
- Side-opening level changes by ≤ 0.7 dB over toe-in 30–55° (−4.8 to −5.5 dB re floor average).
- The best horizontal angle depends on toe-in (table 3b in `tables_out.txt`): 70° goes with 45°, 60° with 50°,
  90° with 35–40°. This is one more reason the 70–90° range is a tie.

**Tilt**, 70 × 55, toe-in 45° [C] (`tables_out.txt` §4, §6).

| Tilt down | 0° | 5° | **10°** | 15° | 20° | 25° |
|---|---|---|---|---|---|---|
| Evenness sd (dB) | 2.32 | 2.23 | **2.16** | 2.14 | 2.17 | 2.23 |
| Lying mean level (dB) | −12.5 | −11.6 | −10.8 | −10.1 | −9.5 | −9.2 |
| Standing mean level (dB) | −9.0 | −9.0 | −9.3 | −9.7 | −10.2 | −10.6 |
| Posture gap 1–2 m from a stack (dB) | 5.6 | 4.7 | 3.7 | 2.6 | 1.9 | 1.9 |
| Power to soffit + ceiling | 34 % | — | 21 % | — | 12 % | — |
| Direct / (wall + ceiling) (dB) | 7.2 | 8.0 | 8.4 | 8.6 | 8.7 | 8.5 |

- Evenness is flat from 10° to 20° (0.03 dB). This agrees with reports 26/30 (about 10°, 8–13° equivalent).
- This two-top model leans slightly toward 15° (posture gap −1.1 dB, standing level −0.4 dB against 10°).
  Both are inside the uncertainty; it is not a reason to change the 10° decision, but 12–15° would not be wrong.
- **Tilt moves more ceiling energy than any choice of horn angle**: 0° → 10° takes soffit + ceiling from 34 %
  to 21 % of the power; changing the vertical angle from 80° to 40° takes it from 26 % to 16 %.

---

## 7. (d) If rear tops are added later

Four identical tops, one per corner, same toe-in and tilt, floor ≥ 1 m from all four stacks [C]
(`tables_out.txt` §8).

| Horn | Front pair only (same floor) | + rear pair at −6 dB | + rear pair at 0 dB |
|---|---|---|---|
| 60 × 40 | 2.45 dB sd | 2.22 | 2.11 |
| **70 × 55** | 2.12 | 1.95 | 1.87 |
| 90 × 40 | 1.89 | 1.63 | 1.51 |
| 90 × 60 | 1.77 | 1.57 | 1.46 |
| 120 × 60 | 1.59 | 1.30 | 1.12 |

- **The ranking does not change.** Rear tops improve evenness by 0.17–0.3 dB for every pattern; they do not
  rescue a narrow horn and they do not make a narrow horn preferable.
- So the coverage wanted with rear tops is the same as without: 70–100° horizontal, 50–60° vertical.
  There is no case for buying a narrower "long-throw" horn now on the grounds that rears will fill in later,
  and no need to change the front horn when rears arrive.
- Rear tops at −6 dB add about 1 dB to the mean level (0.8–1.1 dB across patterns).
- Not tested: small-mouth horns at the rear with large ones at the front. With small horns in all four corners
  the sd is 1.62 dB (70 × 55) against 1.95 dB, at 1.4 dB lower direct-to-reflected ratio — the same trade as
  section 5.
- Localisation and time-of-arrival with four tops are covered in report 18; this model only counts level.

---

## 8. How sure is this?

One assumption changed at a time, toe-in 45°, best tilt [C] (`tables_out.txt` §7).

| Assumption | sd 60 × 40 | sd 70 × 55 | sd 90 × 60 | sd 120 × 60 | 90 × 60 minus 70 × 55 |
|---|---|---|---|---|---|
| Baseline (p = 1.3) | 2.40 | 2.14 | 1.87 | 1.73 | −0.27 |
| Bell-shaped lobe (p = 2), same −6 dB angles | 3.32 | 2.83 | 2.22 | 1.86 | −0.61 |
| Pointed lobe (p = 1.0) | 2.00 | 1.86 | 1.73 | 1.66 | −0.13 |
| No narrowing above 8 kHz | 2.39 | 2.13 | 1.86 | 1.72 | −0.27 |
| Mouth 0.55 m from the walls (was 0.76) | 2.20 | 1.98 | 1.78 | 1.68 | −0.20 |
| Horn centre at 1.50 m | 2.38 | 2.14 | 1.86 | 1.70 | −0.28 |
| Ceiling reflectance 0.8 | 2.36 | 2.09 | 1.81 | 1.66 | −0.28 |
| Floor reflectance 0.5 (people, mats) | 2.56 | 2.31 | 2.05 | 1.92 | −0.26 |
| Keele constant 20,000 / 30,000 | 2.49 / 2.30 | 2.17 / 2.10 | 1.88 / 1.86 | 1.73 / 1.72 | −0.29 / −0.24 |
| Walls reflectance 0.5 | 2.05 | 1.78 | 1.50 | 1.36 | −0.28 |

- **Direction is robust:** wider horizontal is more even under every assumption; 70 × 55 ranks 21st–23rd of
  35 patterns in all of them, and the widest horn always wins.
- **Size is not:** the unknown lobe shape alone moves the 70 × 55 figure between 1.86 and 2.83 dB — more than
  the gap between 70 × 55 and any wider horn. Two real horns with the same catalogue angles can differ this much.
- **Tie rule used in this report:** a difference is called real only if the quiet-tenth level differs by more
  than 2 dB, or the sd by more than about 0.5 dB. By that rule only 50 × 40 (and 50° horns generally) are
  worse than 70 × 55, and only 120 × 60, 120 × 80 and 100 × 80 are (just) better.

**What the model leaves out.**
- People. A standing crowd blocks high frequencies to the rear (not modelled anywhere; see Addendum 4).
- The soffits, cross beam and openings as reflectors (the openings and soffits are in the power budget only).
- Late reverberation: reflections stop at one wall bounce. With moderately absorptive walls the real
  direct-to-reflected ratio will be lower than shown, and the DI differences (1.4 dB between 70 × 55 and
  90 × 60) will matter proportionally more.
- Real horns' irregularities (the ME464's vertical waist at 1 kHz; lobes near crossover).
- The 12-inch pair below 400 Hz.
- A-weights and air absorption are from memory [M]; they shift all horns together.

---

## 9. Negative results, with the mechanism

| Tried | Result | Why |
|---|---|---|
| Narrower horn (60 × 40, 50 × 40) to keep sound off the walls | +0.8 to +1.0 dB direct-to-reflected, but 0.3–0.6 dB less even and the quiet tenth 1.6–2.5 dB lower | The floor spans ±70° from a corner; walls are already absorptive, so there is little reflected energy to save |
| Narrower vertical (40°) | No evenness gain; posture gap +1.2 dB | Lying listeners near a stack are 38–54° below the horn; a 40° horn cannot reach them and standing listeners at once |
| Wider vertical (80°) | No evenness gain; 5 points more power on the ceiling | Standing listeners are within 6° of horizontal; extra vertical angle goes up as well as down |
| Mouth larger than the ME464 | ≤ 0.3 dB on any measure | Control already starts at 620 / 900 Hz, close to the 400 Hz crossover; little band left to gain |
| Small mouth (270 mm) | Level evenness the same or 0.3 dB better; tonal spread +2.2 dB, direct-to-reflected −2.6 dB at 500 Hz–1 kHz | Below ~1.3 kHz it is nearly omnidirectional |
| Less toe-in (30°) | Central-zone evenness −0.3 dB, stereo overlap 0.65 → 0.39 | Each top covers its own half |
| Choosing a pattern to suit future rear tops | No pattern becomes better or worse with rears | Rear pair adds a similar 0.2–0.3 dB to all |
| Bell-shaped lobe from the earlier reports | 6.0 dB rms error at the −12 dB contour | Real horn has wide skirts; old form exaggerated differences between patterns about twofold |

The earlier statement (Addendum 4, finding 4) "ME464 is 70° × 55°: ≈ +0.2 dB std … accepted" is **reproduced**
with the better lobe shape (+0.27 dB against 90 × 60). Its companion "+0.9 dB mid/high demand" is relative to
on-axis level; per watt of sound the 70 × 55 is 0.5 dB *more* efficient than 90 × 60, because of its higher DI.
"60° × 40° rejected" also stands.

---

## 10. What to measure on the prototype

1. Horizontal polar of the ME464 + DCX464 at ±35°, ±45°, ±60° in the 1–2, 2–4 and 4–8 kHz bands. This fixes
   the lobe shape, which is the largest uncertainty here. If −6 dB really is at ±35° with −12 dB at ±60°,
   this report's baseline holds.
2. Level at five floor positions per posture with both tops running, including one 1.2 m from a side wall next
   to a stack and one 1.5 m from the front wall on the centre line. These are the positions a 70° horn serves
   least; if they are more than about 4 dB below the centre, try toe-in 40° before considering another horn.
3. Tonal balance (500 Hz–1 kHz against 2–4 kHz) at the same positions; expect about 1.5 dB spread.

## 11. Files

`scripts/followup5/coverage/`:
`hmodel.py` (model) · `control.py`, `control_out.txt` · `validate_me464.py`, `validate_out.txt`, `validate.json` ·
`run_sweep.py`, `run_sweep_out.txt`, `sweep_results.json` (12 MB, every case and tilt) ·
`tables.py`, `tables_out.txt` · `extras.py`, `extras_out.txt`, `extras.json` ·
`chart_data.json` (13 series with units and notes: H × V grids for 16 metrics, toe-in, tilt, mouth size,
power budget, sensitivity, four-top grids, ME464 validation curve).
Re-run order: `control.py`, `validate_me464.py`, `run_sweep.py` (≈ 3.5 min), `extras.py`, `tables.py` (python3 + numpy).
