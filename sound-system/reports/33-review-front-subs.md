# 33 — Adversarial review of report 29 (all four subs at the front vs the rear canceller)

Date: 2026-12-09. Reviewer: sub-agent "frontsubs review" (Claude Fable 5.2).
Reviewed: `reports/29-subs-front-consolidated.md`, `scripts/followup4/frontsubs/` (scripts, `out/`, `chart_data.json`).
Review scripts and outputs: `scripts/followup4/frontsubs/review/` (`rv_independent.py`, `rv_model_checks.py`, `out/*.txt`).
Labels: **[S]** simulated/computed here, **[D]** drawing/datasheet figure already in the study, **[E]** estimate. Nothing is measured.
The specialist's files were not edited. Their scripts were re-run in a scratch copy, not in place.

## Verdict

**The recommendation stands, with corrections.** The evenness result is solid: it reproduces, and an independent
model gives the same numbers. Three things must change before it reaches the owner:

1. **The decay claim is wrong as stated.** "Bass rings twice as long with everything at the front (0.50 vs 0.26 s)"
   compares an un-equalised front layout with a canceller that acts as a notch on the 29.5 Hz resonance. One ordinary
   EQ cut at that resonance, which the all-front layout needs anyway, gives the same 0.26 s in the specialist's own model.
2. **The size of the rear pair's advantage depends on how absorptive the real walls are**, more than the ±30 % test shows.
   At 2× the modelled wall absorption the advantage is 4 dB at 28–35 Hz and nil above; at 3× it is gone.
3. **A1 was laid out square to the wall. The study's stack is toed in 45° with the sub rotated under the top.**
   That takes 1.71 m of front wall per side, not 1.56 m. Acoustically it changes nothing material.

## What was re-run and reproduced

| Check | Result |
|---|---|
| `step0_control.py`, study geometry and exact geometry | Byte-identical to `out/step0_control_*.txt`. Published chart values reproduced: a 10.0–10.5 / 11.3–12.5 / 12.6–13.7 / 11.7–11.8 dB, c 2.9–3.1 / 6.1–7.5 / 8.8–9.6 / 11.4–11.7 dB, decay 0.48 / 0.26 s, flat max 131.0 / 124.7 dB [S] |
| `step1_layouts.py` | txt and json byte-identical |
| `step2_dsp.py` (7 min) | txt byte-identical |
| `step3_robust.py`, `step4_crossover.py`, `step5_chart.py` | txt byte-identical; `chart_data.json` regenerates byte-identical |
| Report tables against script outputs | All table figures I checked match the outputs (sections 1–6). No transcription error found |

## Independent re-derivation (own code, `rv_independent.py`)

Own rigid-wall modal sum, one damping value for every mode, no code shared with the specialist. [S]

| Worst-tenth deficit, dB, 28 / 35 / 40 / 45 / 50 Hz (8×8 \| 16×16) | Specialist | Mine, all modes T60 0.5 s |
|---|---|---|
| A1 two per front corner | 9.9–11.1 / 11.1–12.4 / 10.7–12.4 / 12.7–13.2 / 11.4–11.5 | 9.8–11.3 / 11.4–13.6 / 11.2–12.8 / 13.3–13.9 / 12.4–12.5 |
| REF-A two boxes, front corners | 9.9–10.6 / 11.5–12.9 / 11.3–12.4 / 12.7–13.5 / 11.6–11.7 | 9.8–10.9 / 11.7–14.0 / 11.9–12.8 / 13.6–13.8 / 11.9–12.9 |
| REF-C rear canceller | 3.0–3.1 / 4.0–4.9 / 6.2–7.4 / 8.9–9.8 / 12.0–12.2 | 2.8–2.9 / 4.2–4.4 / 6.3–6.6 / 8.8–9.8 / 12.6–12.8 |

- **Confirmed:** 2 vs 4 boxes in the front corners makes no difference to evenness (≤ 0.5 dB in both models).
- **Confirmed:** the rear pair cuts the worst-tenth deficit by 7–8 dB at 28–35 Hz, 4–6 dB at 40 Hz, 3–4 dB at 45 Hz, nothing at 50 Hz.
- **Confirmed:** the quiet stripe is the front-to-back standing wave. The 29.5 Hz depth mode has its null 2.90 m from the front wall; the specialist's 28 Hz stripe is at 2.5–3.0 m.
- **Not confirmed: decay.** In my model, where every mode decays at the same rate, A1 and REF-C have the same decay (0.49 vs 0.48 s). See error 1.
- Other own checks (`rv_model_checks.py`): hand-over share 14 % (sub under top) and 16 % (A1) against the specialist's 14 % and 18 %. Headroom gap A1 over REF-C: 6.7 dB with a simple "weakest band at the limit" rule against the specialist's 4.1 dB with their EQ designer; "at least 4 dB" is safe.

## Problems found

### 1. [ERROR] "Bass rings about twice as long" with everything at the front

Claim: decay 25–50 Hz is 0.48–0.50 s for every all-front layout against 0.26 s with the rear pair; front-only DSP recovers "little of the decay".

What is wrong: the decay function has no room EQ in it. With left-right symmetric subs only one room resonance in 25–50 Hz is excited, the 29.5 Hz depth mode. The canceller's 17.5 ms delay is half a period at 29.5 Hz, so it reduces the drive to that resonance by about 12 dB. That is what shortens the metric. A plain EQ cut at the same frequency does the same thing to the all-front layout. Same model, same decay method, one common filter added [S]:

| Case | Decay metric | Time to −20 dB |
|---|---|---|
| A1, no EQ (as reported) | 0.50 s | 0.23 s |
| A1 + the EQ the specialist's own headroom step designs (28.5 Hz, broad) | 0.44 s | 0.20 s |
| **A1 + one fitted cut: 29.75 Hz, −6 dB, Q 5.6** | **0.26 s** | 0.16 s |
| REF-C, no EQ (as reported) | 0.26 s | 0.13 s |
| REF-C + the EQ the headroom step designs for it (narrow cut at 34.5 Hz) | 0.47 s | 0.18 s |

Sensitivity [S]: cut mistuned by ±1 Hz, 0.38–0.44 s; walls 30 % harder / softer, 0.45 / 0.27 s (REF-C 0.35 / 0.23 s; REF-C with +1 ms delay error 0.34 s). Both fixes need tuning on site to about the same care. The fitted cut costs no headroom: it only removes the 28–30 Hz bump, and A1 stays limited at 45–80 Hz.

Corrected statement: *All-front bass rings longer only if the 29.5 Hz resonance is left un-equalised. With one measured EQ cut on that resonance the model gives the same decay as the rear pair (0.26 s). Decay is not a reason to choose the rear pair. The decay figure depends on the EQ in both layouts and should not be quoted as a fixed property.* The EQ cut does not move the quiet stripe: EQ changes all positions equally.

Negative result 5 in report 29 ("asymmetric front-only DSP … little of the decay") and the "0.37–0.46 s" DSP decay figures carry the same flaw.

### 2. [QUALIFIER MISSING] The advantage shrinks fast if the walls absorb more than modelled

The ±30 % test is narrow for a wall build-up that has never been measured (6 mm ply on rockwool, two open doorways). Same model, wall admittance scaled, canceller setting held fixed [S]:

| Walls | A1 deficit 28 / 35 / 40 / 45 Hz | REF-C | Gap | A1 decay (no EQ) |
|---|---|---|---|---|
| ×0.5 (harder) | 12.0 / 13.2 / 12.0 / 15.3 | 4.4 / 4.5 / 7.3 / 9.3 | 7.6 / 8.7 / 4.6 / 6.0 | 0.95 s |
| ×1.0 (as modelled) | 9.9 / 12.4 / 10.7 / 13.2 | 3.1 / 4.9 / 7.4 / 8.9 | 6.8 / 7.5 / 3.4 / 4.3 | 0.50 s |
| ×2.0 | 7.0 / 9.1 / 8.3 / 9.6 | 3.4 / 5.1 / 7.7 / 9.8 | 3.6 / 4.0 / 0.6 / −0.2 | 0.29 s |
| ×3.0 | 4.8 / 6.8 / 7.2 / 8.6 | 4.1 / 4.7 / 7.0 / 7.5 | 0.8 / 2.2 / 0.2 / 1.1 | 0.24 s |

Corrected statement: *The 4–8 dB advantage holds if the room rings for roughly 0.4 s or longer at 30 Hz. If the first single-box measurement shows the un-equalised 30 Hz decay is under about 0.3 s, the rear pair buys 0–4 dB and all-front is the better layout.* This makes the un-equalised decay of one box the cheapest first test.

### 3. [ERROR, practical] A1 footprint and wall length assume square-on boxes

README (Addendum 4 corrections): a toed-in top needs a 1.0 m square in the corner, overhangs a square-on sub by up to 0.30 m, and the sub should be rotated with it. With the corner box at 45° and the inner box flat against the wall:

| | Report 29 | Corrected |
|---|---|---|
| Front wall used per side | 1.56 m | 1.01 + 0.705 = **1.71 m** [D, geometry] |
| Free centre of the front wall | 3.1 m | **2.82 m** (recess 1.94 m still clear, 0.44 m each side) |
| Evenness, decay | — | unchanged within 0.6 dB, 0.50 s [S] |
| Flat max / headroom | 128.8 dB / +9.8 dB | 128.0 dB / +9.0 dB [S] |

The triangular dead space behind the rotated box is not counted in the 2.02 m² either; the floor taken is nearer 2.4 m² [E]. If the owner prefers the inner box also rotated, the wall length grows to about 2.0 m per side.

### 4. [QUALIFIER MISSING] "For lying listeners the rear pair helps only below about 35 Hz"

That line rests on the 10th percentile of 64 points. On the 16×16 grid the per-height figures move by up to 4.4 dB (REF-C lying 45 Hz 8.4 → 11.9; seated 50 Hz 8.5 → 12.9). The stated ±1.5 dB grid noise applies to the pooled figures only. Finer grid [S]:

| Deficit, 28 / 35 / 40 / 45 / 50 Hz, 16×16 | A1 | REF-C | Gap |
|---|---|---|---|
| Lying 0.3 m | 11.7 / 10.4 / 11.7 / 11.5 / 11.2 | 3.2 / 4.8 / 8.0 / 11.9 / 12.9 | 8.5 / 5.6 / 3.7 / −0.4 / −1.7 |
| Lying + seated pooled (ambient audience) | 11.5 / 10.7 / 12.1 / 11.8 / 10.9 | 2.9 / 4.7 / 7.4 / 10.3 / 13.0 | 8.6 / 6.0 / 4.7 / 1.5 / −2.1 |
| Standing 1.6 m | 10.4 / 11.9 / 12.2 / 13.0 / 11.6 | 2.0 / 2.6 / 3.8 / 5.7 / 8.9 | 8.4 / 9.3 / 8.4 / 7.3 / 2.7 |

Corrected statement: *For people lying or seated the rear pair helps up to about 40 Hz and does nothing at 45 Hz and above. For a standing crowd it helps up to 45 Hz.* The benefit is largest for the standing (club) audience, which is the opposite of the report's emphasis on the ambient session.

### 5. [UNSUPPORTED] "Ideal bound" for front-only DSP is not a bound

Section 3 (iii) is the best of 120 000 random draws, called an "optimistic bound". A random search can only overstate the minimum. Refining from the best draws with a local optimiser (A1, 28 / 35 / 40 / 45 / 50 Hz) [S]: 5.7 / 4.5 / 5.6 / 5.8 / 6.7 dB, against the reported 5.8 / 5.8 / 6.8 / 6.4 / 7.0 dB. So "cannot get below about 6–8 dB" should read "about 4.5–7 dB, found by search, not proven". The conclusion survives: the same boxes in four corners reach 1.9–4.2 dB, and the front-only optimum throws away 10–20 dB of level.

### 6. [QUALIFIER MISSING] "10–13 dB weaker" needs its reference

The deficit is measured against the position average, and at 28–30 Hz the all-front average sits on a +12 dB room resonance that the canceller removes. Per volt, the all-front weak spots at 28 Hz are not quieter than with the rear pair; the rest of the room is louder. At equal average level (which is how the system is run) the stripe is real. The report's own flat-max table already shows the weak spots are equal at full output. State it as: *at the same overall bass level, the stripe is 10–13 dB below the room average; with the rear pair the weakest tenth is 3–10 dB below.*

### 7. [QUALIFIER MISSING] The on-site decision rule

- "Decay differs by under 0.1 s" is not usable until both layouts carry their EQ (error 1). Replace with: measure the un-equalised 30 Hz decay of one front-corner box, then compare decay with the EQ cut applied.
- Can 25 positions resolve a 3 dB threshold? Drawing 25 random floor positions × 2 heights from the model 4 000 times [S]: the 28–40 Hz mean gap reads 6.2 ± 1.3 dB (5th–95th percentile 3.9–8.3 dB) for a model gap of 6.8 dB. Single-frequency gaps scatter by ±1.7 to ±2.5 dB. So: **judge on the mean of 28, 35 and 40 Hz, not on one frequency**, and treat a measured gap between 2 and 4 dB as undecided. Use the same microphone positions for every box position.
- Offline summation of single-box measurements is valid only at a level where the box is linear, and the summed boxes must be measured where they will stand (the inner A1 position included). The report says this; keep it.

### 8. [QUALIFIER MISSING] Practical points not in the report

- **DJ position.** At the front-wall centre, 0.9 m out, standing ears, level against the room average at 28 / 35 / 40 / 45 / 50 Hz [S]: A1 +2.5 / +7.0 / +8.3 / +8.6 / +8.0 dB, REF-C +0.7 / +4.4 / +5.4 / +6.4 / +7.1 dB. All-front makes the booth 2–3 dB louder in the bass than the floor average already is. With a 119 dB target that is a hearing-protection point for whoever works the booth.
- **The extra headroom is not a benefit to be used.** Both layouts pass the 119 dB target (+5.7 and about +9 dB). A1's extra 3–4 dB should be stated as "the boxes work less hard", not as "it can go louder". At 125 dB and above, the 6 mm ply wall lining and the FRP grating are likely to rattle [E]; not modelled.
- **A2 (stacked two high).** Two 88 kg boxes [D] to 1.95 m under a 2.13 m soffit leaves 0.18 m to lift into. It needs a mechanical lift and a wall strap. The report ranks it third; it should carry that warning explicitly.
- **C2/C1 lying plinth.** A box on its side has its 604 × 177 mm slot port vertical at one end or along the floor depending on which side it lies on; the drawing has not been checked for this orientation, nor the handles and feet. Treat 0.73 m plinth height as [E].
- **Sources.** Report 29 cites no external source; every [D] is an internal drawing figure (box size, 88 kg). Those match README lines 118–119. Nothing to fetch.

### 9. Minor

- Item 2 of the plain-language answer says "eight ways"; the table has nine four-box front layouts plus the two-box reference (ten rows). The DSP section says "all 9 front layouts". Use "nine layouts of four boxes".
- "The canceller costs 5.9 dB against the idealised four drivers in one spot" is on the exact geometry (130.6 dB). The published "−6 dB" tile came from the study geometry (131.0 − 124.7 = 6.3 dB). Both round to 6; say which.
- Section 6 (asymmetric four-corner setting) is correctly labelled an unreviewed lead. I did not review it beyond confirming the numbers re-run. It must not appear as a setting in the owner's report.

## Chart JSON against the report text

`chart_data.json` regenerates byte-identical from the step outputs, and the report tables match those outputs. Two things the chart data inherits from the errors above: the `decay` value per layout is the un-equalised figure (error 1), and A1's positions/footprint are the square-on ones (error 3). If the lead draws a decay bar, it needs the note "without EQ" or the corrected pair 0.26 / 0.26 s.

## Recommendation as it should be stated

1. Section 6 compared **one box per front corner (two boxes)** with **front corners plus the rear pair (four boxes)**. Putting two boxes in each front corner instead of one changes evenness by 0.5 dB or less. Only the "−6 dB headroom" tile is against four boxes at the front.
2. **Everything at the front is workable.** Use two boxes in each front corner, all in phase: the corner box turned 45° under the top as now, the second box beside it against the front wall. That takes 1.7 m of wall per side and leaves 2.8 m in the middle. Headroom is about 3–4 dB better than with the rear pair, 50–60 Hz is more even, and the hand-over to the tops is almost unchanged.
3. **What is given up is evenness below 45 Hz, not decay.** At the same overall level, the weakest tenth of positions is 10–13 dB below the room average from 28 to 45 Hz (a stripe across the room 2.5–4 m from the front wall that moves with the note), against 3 / 4–5 / 6–7 / 9–10 dB at 28 / 35 / 40 / 45 Hz with the rear pair. No placement along the front wall and no front-only delay or polarity setting fixes it. The longer ringing at 30 Hz is fixed by one measured EQ cut.
4. **How big that loss really is depends on the walls.** If they absorb twice what the model assumes, the rear pair is worth 4 dB at 28–35 Hz and nothing above; at three times, nothing.
5. **Decide with one box.** Run sub cables to the rear corners during fit-out regardless. Measure one box in the front corner: if the un-equalised decay at 30 Hz is under about 0.3 s, stay all-front. Otherwise measure the front-corner, front-inner and rear-corner positions at 25 or more fixed microphone positions and compare the mean worst-tenth deficit at 28, 35 and 40 Hz: under 2 dB apart, stay all-front; over 4 dB, the rear pair earns its floor space; in between, choose on footprint.
