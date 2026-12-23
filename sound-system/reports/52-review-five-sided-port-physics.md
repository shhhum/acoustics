# 52 — Physics review of the five-sided corner sub port design (reports 49, 50, 51)

Date: 2026-12-11. Author: Claude (adversarial physics reviewer, follow-up 8). Reviews report 51 (the design) and
the two reports it rests on (49 envelope, 50 layouts). Scripts and raw output: `scripts/followup8/review/`
(results in `results/`; the files `builder_fit.py` / `results/builder_fit.txt` in that folder are another
reviewer's, not mine). **Nothing here is measured.** Everything is modelled with code written from scratch for
this review, from the driver's datasheet (re-fetched) and the dimensions printed in report 51. This review has
not itself been reviewed.

Jargon: *tuning* = the frequency at which the air in the port and the air in the box resonate together (target
34 Hz); *end correction* = the extra air just outside each end of a port that moves with it, so the port acts
longer than it is; *effective length* = port length plus both end corrections; *pair* = both mirror-image
halves standing in the corner and driven together.

## 1. Verdict

**The design survives; its length does not.** Two stacked ports on the end face (P-128S) is the right
answer to "can it be two ports?", the geometry fits as drawn, the air speed is no worse than the rectangular
box, and the two-port rule is right. But **built at the stated 490 mm it will tune to about 35–36 Hz, not
34.0 Hz**, because the report over-counts the air outside the mouth. The same error puts the fallback at
35–36 Hz at its stated 420 mm. Both are cured by a longer partition, inside the adjustable range the report
already provides — but the report tells the builder to start at 550 mm, and that is too short to be a
"start long" length.

## 2. Corrections (numbered; the right number is given)

1. **Primary tuning at 490 mm — CORRECTED: 35.0 Hz (static estimate) to 36.0 Hz (with the distant-wall
   estimate of correction 3), not 34.0 Hz.** Report 51's expected range "33.7–35.0 Hz" becomes 35.0–36.0 Hz,
   and 37.1 Hz if the rockwool is acoustically air with the hard wall 160 mm behind it.
2. **Why — the outside end correction — CORRECTED: 233 mm, not 269–291 mm.** Report 51 treats the 231 mm
   wide end face as (half-way to) an endless flat wall. A single 3-D flow solve of the real shape (box air,
   port, end face, the front face falling away at 45°, floor, both room walls, the other half) gives 233 mm.
   The inside part agrees almost exactly (mine 608 mm for a 490 mm port; report 610 mm).
3. **Distant mirrors — CORRECTED (estimate): another 20–40 mm less at 34 Hz.** Report 51 adds the other
   half's mouths (1.6 m away) and images in the far wall (2.5 m away) as if they were next door. The pull of
   an in-phase source at distance R falls as cos(2πR/λ)/R, not 1/R; at 34 Hz (wavelength 10 m) the 1.6 m
   term is halved and the 2.5 m term vanishes. In the real room, modes at 29.6 and 40.5 Hz make this part
   uncertain in either direction by roughly ±0.5 Hz. Report 51's list of images is also incomplete.
4. **Primary length for 34 Hz — CORRECTED: 555–615 mm (hard walls), up to about 675 mm (rockwool as air),
   not 490 mm.** Net air then **296–304 L, not 313 L**.
5. **Build instruction — CORRECTED: start at 650–700 mm and trim down, not at 550 mm.** At 550 mm the
   first reading would be about 34–35 Hz, already at or above target, with nothing left to cut. Make the
   strips reach 750 mm (the inner end is then still 200 mm from the dividing wall).
6. **Primary air speed at the corrected length — CORRECTED slightly: 15.6–15.8 m/s (box end), 17.6 m/s
   (mouth), not 16.2–16.6 / 17.9–18.4.** Against 17.0 / 18.7 for the rectangular box on the same basis: 7–8 %
   slower. Report 51's conclusion ("no worse") holds. (The two stacked openings are counted here as one
   radiating mouth; counted as two separate ones the figure reads about 3 % higher.) If left at 490 mm:
   16.7–17.3 m/s, cone travel 14.6–15.0 mm (limit 15), and −1.0 to −2.0 dB at 30 Hz.
7. **Fallback tuning at 420 mm — CORRECTED: 35.2–35.9 Hz, not 34.1 Hz.** Outside end correction 216 mm, not
   252–273 mm. Length for 34 Hz: **470–500 mm**; net air **280–283 L, not 288 L**; speed **18.2–18.4 m/s
   (box end), 19.9–20.0 (mouth): 7–8 % above the rectangular box, not 13 %.** The inner end is then 258–280 mm
   from the wall-side panel and 199–230 mm from the corner panel (rule: at least 106) — still fits.
8. **Impedance test target — CORRECTED: aim for a dip at 33.7 Hz, not 34.0 Hz.** With this driver's
   voice-coil inductance and the assumed box loss, the impedance dip sits 0.3–0.45 Hz below the box tuning.
   Report 51's own output file prints "dip … at 33.7 Hz" for its 34.0 Hz design.
9. **One half tested alone — CORRECTED: reads 0.3–0.8 Hz high (primary), not "about 1 Hz".** Same conclusion:
   trim with both halves in place and both driven.
10. **First pipe resonance of the port — CORRECTED: about 225–245 Hz, not "about 190 Hz".** The bare-length
    figure (350 Hz at 490 mm) is right; so is the conclusion (well above a 100–120 Hz crossover). At the
    corrected 555–615 mm the bare figure is 280–310 Hz. Fallback: 250 Hz (bare 408 Hz).
11. **Partition without the shelf — CORRECTED: first resonance about 50–60 Hz or higher, not 35 Hz.** The
    report's figure is for a strip held only top and bottom; the partition is also held along the end-face
    edge. Still inside the working band, so the shelf is still worth having.
12. **Motor clearance with a 300 mm motor — CORRECTED: 37 mm, not 30 mm** (the motor edge moves along the
    45° face). With the guessed 250 mm motor: 55 mm, confirmed.
13. **Report 50's 5a as dimensioned (669 mm) — CORRECTED: 31.0–31.7 Hz, not 30.5 Hz.** Direction confirmed:
    report 50's lengths are too long by roughly 60–110 mm, not by 180–250 mm.
14. **Net volume — CORRECTED (small): the strap, glue block and cleats (5 L) are not in the 313 L** unless
    taken from the 2.5 % bracing allowance.

## 3. Claim-by-claim

| # | Claim (report) | Verdict | My number |
|---|---|---|---|
| 1 | Control: 34 Hz / 651.2 mm / 263.4 Hz reproduce (51 §7) | CONFIRMED | 34.000 Hz, 651.2 mm, 263.4 Hz |
| 2 | Recorded 16.02 m/s is reproduced only at 81.75 V; true 90 V gives 17.68 m/s (49, 51) | CONFIRMED | 16.05 m/s at 81.75 V, 17.68 at 90 V; curves within 0.4 % (speed) and 0.2 % (cone travel) at 81.75 V, 10 % off at 90 V |
| 3 | The simulator "converts 2025 W to volts with 3.3 Ω" (49) | CONFIRMED, sharper | Its electrical outputs (current, apparent power) are at 90 V; its cone travel, port speed and level are at 81.75 V. The run is inconsistent with itself by √(3.3/4) |
| 4 | Box-loss Q 8.35 fits the recorded run (49, 51) | CONFIRMED | 8.35 fits; 7.0 does not |
| 5 | Two ports add as Σ(area ÷ effective length); air speed in each ∝ 1 ÷ its effective length (49) | CONFIRMED | re-derived; model ratios 1.500 and 2.000 for length ratios 1.5 and 2 |
| 6 | Stacked adjacent openings act as one port (50, 51) | CONFIRMED | the 3-D solve included the shelf |
| 7 | Speed ∝ volume^0.61; ±20 L is ±4 % (51 against 49's "under 1 %") | CONFIRMED | exponent 0.61; +4.0 / −4.2 % |
| 8 | Peak speed = 1.89 ÷ area at 90 V, 300 L (49) | CONFIRMED | exact at 0.07–0.12 m² |
| 9 | Report 50's 20.2 m/s control gap is an input difference (51) | CONFIRMED | 20.24 m/s with report 50's inputs; 19.25 with the 27 Hz filter |
| 10 | Inner outline, 402.6 L gross, 376.5 L for air + port (50) | CONFIRMED | (43.5,18) (1210,18) (1210,198.1) (716.8,691.3); 402.6 L; 376.5 L |
| 11 | Primary fits: closed strip 67, pocket 34, inner end 390 / 358 mm from the dividing wall / baffle, port 63.5 L, 313 L, 0.1156 m² (51 §3) | CONFIRMED (as drawn) | 67, 34.1, 388, 358, 63.5 L, 313.1 L, 0.1156 m² |
| 12 | Fallback fits: flange 10, cut-out 25.5 from the partition, 28 from the end-face panel, 314 / 278 mm, corner panel 290 closing 45 L, 288 L (51 §4) | CONFIRMED | 10.0, 25.5, 28.3, 314, 278, 290.2, 43.7 L, 288.9 L |
| 13 | Report 50's 11a mouth does not fit (51) | CONFIRMED | 79.5 mm clear at a 705 mm face |
| 14 | Inner end correction 114–135 mm, not 156–184 mm (51 against 49) | CONFIRMED | 118 mm at 496 mm, 123 mm at 592 mm |
| 15 | Outer end correction 269–291 mm per opening (51) | CORRECTED | 233 mm static; about 190–215 mm at 34 Hz |
| 16 | Tuning 34.0 Hz at 490 mm, range 33.7–35.0 (51) | CORRECTED | 35.0–36.0 Hz; 34 Hz at 555–615 mm |
| 17 | Worst case 37.4 Hz (51) | CONFIRMED | 37.1 Hz (pair, rockwool as air); 38.0 Hz for one half on an open floor |
| 18 | Net air 313 L (51) | CORRECTED | 296–304 L at the length that tunes 34 Hz |
| 19 | Peak speed 16.2 / 16.6 m/s vs 17.0 rectangular (51) | CORRECTED slightly | 15.6–15.8 vs 17.0; split between the two openings not recomputed |
| 20 | Response within −0.1 / +0.4 dB of the rectangular box (51) | CONFIRMED once trimmed | +0.1 / +0.2 / +0.1 dB at 30 / 34 / 40 Hz |
| 21 | Cone travel 14.3 mm (51) | CONFIRMED once trimmed | 14.1–14.2 mm; 14.6–15.0 mm if left at 490 mm |
| 22 | Fallback 34.1 Hz pair, 288 L, 18.7 / 19.2 m/s, +13 % (51) | CORRECTED | 35.2–35.9 Hz at 420 mm; at 470–500 mm: 34 Hz, 280–283 L, 18.2–18.4 m/s, +7–8 % |
| 23 | Fallback 36.7 Hz one half alone in the corner (51) | UNSUPPORTED (not recomputed) | one half on an open floor: 38.2 Hz at 420 mm (report 37.5) |
| 24 | Pair shift 1.0 Hz (end face), 2.6 Hz (front slots) (51) | CORRECTED / not recomputed | end face 0.3–0.8 Hz; front slots not separated |
| 25 | Trim sensitivity −0.15 Hz per 10 mm (51) | CONFIRMED | −0.14 to −0.18 Hz per 10 mm |
| 26 | Pipe resonance 350 Hz bare, 190 Hz with end air (51) | CORRECTED | 350 bare; 225–245 Hz with end air |
| 27 | Shelf needed: partition resonates at 35–80 Hz without it (51) | CORRECTED | about 50–60 Hz upward; shelf still justified |
| 28 | Report 50 as dimensioned: 5a/5b 30.5 Hz, 8a 29.9 Hz (51) | CORRECTED (5a); 8a not recomputed | 5a 31.0–31.7 Hz |
| 29 | Absolute air speed ±20 % (51) | CONFIRMED | 16.1–20.6 m/s for box-loss Q 7–15 (17.3 at 8.35); +6 % without the port's own radiation loss |
| 30 | 17 m/s = 5 % of the speed of sound, "Small 1973" (49, 50, 51) | CONFIRMED from a secondary source | see section 5 |
| 31 | 20–25 m/s "likely audible", 25–30 "chuffing"; Salvatti et al. 2002 (49, 50, 51) | UNSUPPORTED | hobby rules; not checked against a primary source by anyone, including me |
| 32 | Turbulence loss 0.9 dB (primary), 1.1 dB (fallback) (51) | UNSUPPORTED (not recomputed) | order-of-magnitude estimate, as the report says |
| 33 | "Block one opening: 24–25 Hz" (51 §8) | UNSUPPORTED (not recomputed) | plausible: 34 ÷ √2 = 24.0 Hz before end effects |
| 34 | Hard cheek panel cures the air blast along the wall (51) | UNSUPPORTED | a guess, as the report says |
| 35 | Datasheet values: 547 / 527 / 508 mm, 261 mm deep, 16 L, 18.5 kg (50) | CONFIRMED | re-fetched from the manufacturer's page; no motor diameter is given there |

## 4. Do the floor, a wall or the other half's port move the tuning by more than 1 Hz?

Primary at 490 mm, my 3-D flow solves, tuning of the box (all modelled):

| What is added | Outside end correction mm | Tuning Hz | Shift |
|---|---|---|---|
| One half standing on an open floor, no walls | 116 | 38.0 | — |
| The floor itself (slot 43 mm above it; closed form) | +23 | — | −0.5 Hz: **under 1 Hz** |
| Put that half in the hard room corner, mouth 18 mm from the wall | 200 | 35.8 | −2.2 Hz: **well over 1 Hz** |
| Drive the other half too | 233 (static); about 190 at 34 Hz | 35.1; 36.0 | −0.8 Hz static, −0.3 Hz with the wavelength estimate: **under 1 Hz** |
| Hard wall 160 mm further back (rockwool taken as air) | 193 | 36.0 | +1.0 Hz: **about 1 Hz** |
| Top speaker stack modelled as a 2 m prism | 237 | 35.0 | −0.1 Hz |

So the wall beside the mouth is the one that matters (2 Hz), which is why whether the rockwool wall mirrors is
the main unknown — report 51 said so and that stands. The floor and the other half are each worth less than
1 Hz. The fallback's mouths meet at the dividing wall: an open-floor half reads 38.2 Hz against 35.2 Hz for
the pair in the corner (3 Hz), so the fallback really must be trimmed as a pair, as report 51 says.

## 5. The air-speed criterion against a source

- **Found:** a secondary source (trueaudio.com, vent questions page, fetched 2026-12-11) states that R. H.
  Small, "Vented-Box Loudspeaker Systems Part II: Large-Signal Analysis", J. Audio Eng. Soc. vol. 21 no. 6
  (July/August 1973), found by listening tests that vent air speed should be kept to about 5 % of the speed
  of sound, for a smooth vent with well-rounded edges, and gave the design rule: vent area ≥ 0.8 × tuning
  frequency × cone displacement volume (SI units), said to hold the speed to about 4.5 %.
- **Not found:** the paper itself (paywalled). The citation is therefore confirmed at second hand only.
- **Applied here** [M]: cone displacement volume 2.52 L, 34 Hz → at least 0.0685 m². Primary 0.1156 m²
  (1.69 ×), fallback 0.0957 m² (1.40 ×), rectangular 0.1069 m² (1.56 ×). All three pass Small's own rule
  with margin; the 16–19 m/s figures are full-voltage sine-tone peaks at the worst frequency.
- **Caveat the reports missed:** the limit is quoted for rounded, smooth vents. These are plain plywood
  slots with a 9 mm radius; the cautious reading the reports already take is the right one.

## 6. Method

1. **Box model** (`rv_model.py`): the three coupled equations (voltage, cone force, box air) solved directly
   at each frequency; ports as ducts with end masses, or as slugs. Datasheet values: 3.3 Ω, 32 Hz, Qes 0.31,
   Qms 7, 200 L, 1680 cm², 460 g, 32.5 T·m, 1.5 mH. The datasheet is not self-consistent (460 g with the
   200 L compliance gives 32.9 Hz; 460 g, 32.5 T·m and 3.3 Ω give Qes 0.29); both readings were run and
   differ by under 1 % in port speed.
2. **Control first** (`01_control.py`): section 3 rows 1–4. My duct-form reference for the rectangular box
   gives 600 mm, 17.0 / 18.7 m/s, 14.1 mm — the same as report 51's, from different code.
3. **Geometry** (`02_geometry.py`): outline, volumes and every stated clearance recomputed by hand-built
   line intersections.
4. **Air mass of the port in one solve** (`flow3d.py`, `03_flow3d.py`): 3-D potential flow on a 16 mm grid
   (17.7 mm for the fallback) containing the box air, the channel with its shelf, and the outside air out to
   2.56 m from the room corner, plus the analytic remainder beyond. Check: a 128 × 928 mm slot in a plain
   wall gives 130.6 mm (16 mm grid) and 129.1 mm (8 mm grid) against 131.2 mm for the closed-form piston
   (a real duct end is slightly below the piston figure). Moving the outer boundary from 2.56 to 1.92 m
   changes the total by 7 mm.
5. **Distant mirrors** (`04_designs.py`): point sources at the image positions; loss = Σ area/(4πR) ×
   (1 − cos kR). An estimate, not a wave solve.
6. **Designs** (`04_designs.py`): true 90 V, 27 Hz high-pass, box-loss Q 8.35, 0.1 Ω cable, ports as ducts
   with their radiation resistance (as report 51's duct form), the stacked openings radiating as one mouth.
   Tuning = peak of the box's acoustic impedance.
7. One variable at a time: only the outside condition or the port length changes between rows.

## 7. Limits of this review

- **Nothing measured.** My tuning figures carry about ±0.5 Hz from the grid and the far-field treatment, on
  top of the 35.0–36.0 Hz spread between the two outside estimates. Only an impedance test settles it.
- The 3-D grid moves the mouth 2 mm, makes the panels 16 mm, and steps the 45° faces. The fallback's
  one-half-in-the-corner case and the split of speed between upper and lower openings were not solved.
- The driver body is not in the flow solve (nor in report 51's).
- **Not modelled by anyone:** at full power the air at the mouth travels ±85 mm past a 128 mm opening; the
  outside air then stops behaving as a tidy added mass and the tuning drifts upward with level. End air is
  about 39 % of the primary's effective length (about the same share as in the rectangular box), so a loss
  of a quarter of it would raise the tuning by roughly 1.5 Hz at full drive. From general knowledge of
  orifice behaviour at high amplitude, not from a source I re-read: UNSUPPORTED, flagged for the listening test.
- Rockwool was tried only as "air, hard wall 160 mm behind". Its thickness is not in the brief, and a porous
  face 18 mm from an 18 m/s air stream also adds loss, which lowers output at tuning; not modelled.
- Room modes near 34 Hz (the study lists 29.6 and 40.5 Hz) load the ports reactively; not modelled.

## 8. Recommendation

1. **Keep P-128S** (two stacked 128 × 451.5 mm openings on the end face, shelf at mid height). No physics
   objection to the concept, the fit, or the air speed.
2. **Change the port length: fixed partition 500 mm, strips to 750 mm, first trial at 650–700 mm**, trimming
   down. Expect 34 Hz at about 555–615 mm, or up to about 675 mm if the rockwool wall does not act as a
   mirror. Budget 296–304 L of air, not 313 L.
3. **Trim to an impedance dip at 33.7 Hz**, both halves in their final place against the real wall, both
   driven. Re-check after any change to the wall covering beside the mouth.
4. **Fallback F8-106S only if the end face cannot be used**: 470–500 mm, 280–283 L, 7–8 % faster air than
   the rectangular box; trim as a pair.
5. Before cutting: measure the real motor diameter (55 mm clearance rests on a guessed 250 mm).
6. Report 51 should be amended for corrections 1–10; reports 49 and 50 need no further change beyond what
   report 51 already withdrew.

## 9. Files

`scripts/followup8/review/`:

- `rv_model.py` — box model; `flow3d.py` — 3-D flow solver
- `01_control.py` → `results/01_control.txt`, `.json` — control, drive-voltage evidence, volume exponent,
  two-port rule, Small's rule
- `02_geometry.py` → `results/02_geometry.txt`
- `03_flow3d.py CASE` → `results/flow3d_CASE.json`, `.log` — cases val16, val8, P_pair, P_pair_top, P_alone,
  P_pair_setback, P_alone_free, F_pair, F_alone_nowall; extra runs P_pair_L592 (`NL=37 TAG=_L592`),
  P_pair_R192 (`RFAR=1.92 TAG=_R192`), F_pair_L530 (`NL=30 TAG=_L530`). One to three minutes each.
- `04_designs.py` → `results/04_designs.txt`, `.json` — every design number above
- `05_misc.py` → `results/05_misc.txt` — report 50's control gap, the 1.89 ÷ area rule, partition estimate

Run order: 01, 02, the 03 cases, 04, 05, from inside the folder. The recorded simulator run is read as data
from `../design/results/control_recorded_run3_final_COPY2.json`; no code is imported from the reviewed folders.

Sources: [B&C 21SW152 product page](https://www.bcspeakers.com/en/products/lf-driver/21-0/4/21sw152-4);
[trueaudio.com vent questions](https://trueaudio.com/st_ventq.htm).
