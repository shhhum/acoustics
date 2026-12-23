# Provenance of the "optimum wall" — re-analysis notes

2026-12-23, Claude Opus 5.6 (sub-agent). Scripts: `scripts/reanalysis-2026-12-23/provenance/01..05`, logs `01.log`..`05.log` here.
Everything below is model output; no wall, wool or fabric was measured. "Reflected" = 1 - alpha, field incidence to 78 deg,
venue (air) behind, mean over a log-spaced grid 50-300 Hz unless another band is stated.

Control: wall A 0.2700 / TL125 22.52 dB, PASS. A separate TMM+JCA written from the equations, without soundroom, gives the same
reflected fraction to 4 decimals for walls A, saved and presented. This checks the implementation, not the physics or the inputs.

## 1. How the wall was derived

| step (record) | objective | space | fixed | result | script committed? |
|---|---|---|---|---|---|
| 1. 2026-09-01 main sweep | a_lo + 0.5 a_mean (absorption, 63-250 and 63-2k octaves) | 20-100 kg/m3, 1-2 **equal** layers (3 at 400 mm), gaps 0/25/50/100; 213/213/354 stacks | fabric 1 mm Rs 300, ply 12 | 20 kg/m3 full depth | yes, `sweep_wall.py`; reproduces |
| 2. grading re-check | reflected 50-300 | 4 hand-picked stacks | ply 12 | thin dense back is cheap | no; numbers reproduce |
| 3. reflection-first | reflected 50-300, TL secondary | fronts 20/30, backs 60/100/140 x 40-100, gap 0-60; 122 stacks | ply 9, 250 mm | 20x200 + 140x40, 0.204 | no; count and ranking reproduce |
| 4. buildable | same | {30,40,60,80,100,160}, 25 mm panels, forced 15 mm gap; 1244/322/9566 | ply 9 | 30x200 + 160x25 + g15, 0.229 | no; count not reconstructible, result reproduces |
| 5. saved wall file, same day | - | - | gap dropped, 235 mm | 30x200 + 160x25 | run 20260831-204154 matches to 2e-16 |
| 6. 2026-09-03 supplier limit | same | {40,160} only | ply 9 | 40x175 + g15 + 160x50, 0.265 | no; reproduces |
| 7. 2026-09-03 gap dropped | subs as tie-break | A 40x200+160x25 vs B 40x175+160x50 | ply 9 | A | no; reproduces |
| 8. 2026-12-06 presentation | none (a comparison of two caps) | - | fabric 3, ply 6 | the slide | yes; reproduces |

`sweep_wall.py` could not have produced the winner: it has no 160 kg/m3, no unequal layers, and a different objective and plywood.
Never varied in any composition sweep: fabric Rs and mass, plywood thickness (stepped 12 -> 9 -> 6 by decision), wool model, incidence limit, backing.

**Layer order:** room | fabric | light wool | 160 kg/m3 | plywood. File order reproduces the stored run to 2e-16; reversed differs by up
to 0.37 in alpha and reflects 0.499 instead of 0.232.

## 2. Margins against uncertainty (225 mm wool, no gap, 686 light-first stacks)

- Saved wall is rank 1 at 0.230 (coarse grid). 7 stacks are within 0.005, 14 within 0.01, 50 within 0.02. Second: 30x175|40x25|160x25, +0.0003.
- All 4446 orders searched: same winner. Best non-light-to-dense stack +0.004.
- With 15 mm gap (1926 stacks): the doc's winner with the gap at the ply is rank 12, +0.004; gap in front of the cap is +0.0003 from best.
- Wall A in the 686: rank 117, +0.038. In the 40/160 set: rank 1 of 10, +0.0006 ahead of B (a tie).
- Presented fabric and ply (Rs 900, ply 6) do not change either ranking: saved wool rank 1, A rank 1 of 10.

Monte Carlo, sigma factor uniform 0.5-1.5, N = 400 (an assumed distribution):

| | common factor | independent per density |
|---|---|---|
| saved wool is best of 686 | 100 % | 70 % (15 different winners; 95th pct. regret 0.021) |
| 30 front beats 40 front | 100 %, median 0.039 | 82 %, 5-95 %: -0.090..+0.021 |
| A beats B | 58 % | 58 % |
| 160 cap beats 100 cap (40 front) | 100 %, 0.008 | 92 % |
| cap beats no cap (40 front) | 100 %, 0.021 | 100 %, 0.020 |

Absolute value of wall A moves 0.234-0.315 (5-95 %, common), about 0.08: far larger than the margins between neighbouring stacks.
Miki instead of JCA: same winner. So the *architecture* is robust in the model; the exact panel split and cap density are not resolved.

## 3. What the search left out

- **The band.** 20-50 Hz is not in the objective. There the cap costs reflection: 40/160 set, no cap 0.553, A 0.599, B 0.640.
  For 20-300 Hz the no-cap wall ties A (0.381 vs 0.384); with six densities the best is 30x200|60x25 (0.337 vs saved 0.348).
- **The winner sits on both edges of the density grid** (30 lightest, 160 densest). Front optimum in a finer scan is about 20 kg/m3
  (0.213 vs 0.230 at 30). Cap still improves past 160, by 0.006 at 250.
- **Fabric.** Wall A: Rs 0 / 300 / 600 / 900 / 1500 = 0.310 / 0.268 / 0.251 / 0.243 / 0.237. A larger lever than the cap or the split; paid for above 1 kHz.
- **Depth.** 30 front + 160x25: 175 / 225 / 275 mm wool = 0.290 / 0.230 / 0.199. Larger than every composition choice.

## 4. Saved winner -> presented wall

| change | source in the record | effect on reflected 50-300 | other effect |
|---|---|---|---|
| 15 mm gap removed | research doc, 2026-09-03 (already absent from the saved file, 2026-09-01) | 0.227 -> 0.232 | - |
| front 30 -> 40 kg/m3 | research doc, 2026-09-03: supplier has no 30 | 0.232 -> 0.270 | TL +2.0 dB at 125 octave |
| fabric 1 -> 3 mm (Rs 300 -> 900) | only `compare_caps_presentation.py` docstring and decisions 2026-12-06; **no reason recorded** | 0.270 -> 0.245 | reflected 1-4 kHz 0.049 -> 0.159 |
| ply 9 -> 6 mm | same; **no reason recorded**, contradicts "ply fixed at 9 mm" | 0.245 -> 0.244 | TL -1.3 dB at 125 octave |
| cap 160 or 100 | decisions 2026-12-06, comparison | 100 cap: 0.252 | TL -2.2 dB at 125 octave |

| band Hz | saved refl. | presented refl. | diff | saved TL | presented TL |
|---|---|---|---|---|---|
| 20-30 | 0.591 | 0.620 | +0.029 | 13.2 | 14.5 |
| 30-50 | 0.550 | 0.562 | +0.011 | 13.6 | 15.1 |
| 50-100 | 0.396 | 0.401 | +0.004 | 15.5 | 16.8 |
| 100-150 | 0.182 | 0.207 | +0.024 | 20.1 | 20.5 |
| 150-300 | 0.092 | 0.106 | +0.014 | 28.6 | 28.2 |
| 300-1k | 0.062 | 0.111 | +0.048 | 47.5 | 50.7 |
| 1k-4k | 0.044 | 0.159 | +0.115 | 70.5 | 83.4 |
| 4k-10k | 0.042 | 0.170 | +0.128 | 95.5 | 107.6 |

Below 300 Hz the two differ by less than the sigma uncertainty. Above 300 Hz the difference is the fabric. The low-frequency
similarity is partly luck: the extra fabric resistance recovers about two thirds of the loss from the 40 kg/m3 front.
If the real fabric is Rs 300, the presented wall is 0.269 (50-300) and 0.049 (1-4 kHz). TL above about 60 dB is a plane-wave
number for a perfect panel; do not quote it.

## 5. Documented statements

103 of 115 checked numbers reproduce at strict tolerance. Of the 12 misses, 3 are the taper stacks (splits not recorded; my guesses), and
the rest are at most 0.005 in reflected fraction or 0.6 dB (averaging grid, gap position or rounding).

Supported by a committed script: step 1 tables; the 2026-12-06 table; the 2026-12-23 fabric table (its controls; I did not re-run the script).
Reproduced here but with no script until now: steps 2, 3, 4 (winners), 6, 7; cap sub-band table; stone/glass substitution; the near-brick
table (within 0.02); the 2026-08-30 absorption table.

Not supported, or needing correction:
- Counts 1244 / 322 / 9566: enumeration not recorded.
- Buildable winner printed as "160x25 -> gap -> ply" while finding 2 in the same section says the gap is better in front of the cap; it is, by 0.004.
- "Smooth gradient is monotonically worse": true for the best splits, but the best 3-step taper loses by 0.002 (50-150 Hz), a tie, not 0.010.
- "sigma d / rho c = 2-4 is the optimum": true for single-density walls. The chosen walls are at 11.5 and 13.9; the UI warning "the face will reflect" is misleading for a buried cap.
- "8-9 dB round trip at 20-30 Hz": I get 8.1-10.0 dB.
- sigma accuracy is "+-10 %" in decisions.md and "+-50 %" in materials.json. Measured values in the same file: 50 kg/m3 14.4k vs fit 19.8k; 23 kg/m3 8.0k vs 6.0k.
- `decisions.md` has no entry for: ply 9 mm, the switch to reflection-first, the 30 -> 40 substitution, dropping the gap, choosing A. They are only in the research doc.
- Not checked: Wuppertal candidates, 400 mm PET table, literature and patent statements, thin-screen glass variants.
