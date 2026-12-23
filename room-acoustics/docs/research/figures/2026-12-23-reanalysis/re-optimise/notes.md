# Wall re-optimisation, assuming the simulator is correct (2026-12-23, Claude Opus 5.6 sub-agent)

Scripts: `scripts/reanalysis-2026-12-23/re-optimise/` (00 control, 01 grid, 02 explore, 03 Pareto, 04 fabric, 05 finalists, 06 figures).
01, 02, 03 and 07 (dominators) take a cache folder as argument. Nothing in `soundroom` was changed.
**Status of every number here: output of the project's own model. Nothing is measured or independently verified.**

## Control and method
- Control reproduced: reflected 50-300 Hz = 0.270, TL 125 Hz octave = 22.52 dB. Presented wall reproduced (0.562 at 30-50 Hz, 0.159 at 1-4 kHz).
- Fast path (closed-form fabric screen) equals `compute_wall` to 1e-15 in reflection, 0.001 dB in TL. The 150/32 ranking grid differs from 400/64 by at most 0.006 and 0.18 dB.
- Band values are means over the log-frequency grid, field incidence to 78 deg, venue-backed. 3 mm of depth is reserved for cloth, so the presented wall is exactly 234 mm. The saved winner is 235 mm as filed.
- Grid: main 30/40/50/60/80/100 kg/m3; cap none or 60/80/100/130/160 x 12.5/25/37.5/50/75 mm; both orders; gaps 0/25/50/100 mm at front, middle, back (sum <= 100); ply 6/9/12/18; Rs 13 values 0-2000; mass 0.1-1.0. About 2.0 M designs per depth and sigma case. The main layer fills the remaining depth. This is a grid, not a continuous optimiser.
- Rs is an independent variable here. Cloth thickness has no other role.

## Layer order
`layers[0]` is the room side. Both the saved file and the presented wall have the light layer to the room and the dense cap on the plywood.
Reversing the presented 160 wall raises 100-300 Hz reflection 0.144 -> 0.460; reversing the saved winner, 0.126 -> 0.465. Order is the largest single effect in the study.

## Pareto set, 234 mm (tolerance 0.01 / 0.5 dB, six objectives)
1428 designs. With six objectives almost any compromise can be on the front, so membership says little.
Of the 665 with 50-300 Hz reflection <= 0.27: light side to room 100 %, 30 kg/m3 main 91 % (the lower bound of the range), no middle or back gap 98-99 %, 6 mm ply 88 %, some cap 96 %, front gap split (43 % none, 32 % 25 mm).

| wall (400/64) | 30-50 | 50-100 | 100-300 | 300-1k | 1-4k | TL 31.5-125 |
|---|---|---|---|---|---|---|
| presented, 160 cap, Rs 900 | .562 | .401 | .144 | .111 | .159 | 16.7 |
| presented, 100 cap, Rs 900 | .544 | .420 | .145 | .111 | .159 | 14.0 |
| 160 cap, Rs 400 | .562 | .403 | .170 | .090 | .064 | 16.8 |
| 100 cap, Rs 400 | .544 | .422 | .172 | .090 | .064 | 14.1 |
| saved winner (30x200, 160x25, ply 9, Rs 300) | .550 | .397 | .126 | .062 | .044 | 15.5 |
| T1 30x200, 160x25, ply 6, Rs 400 | .532 | .380 | .118 | .067 | .061 | 15.1 |
| T2 30x187.5, 160x37.5, ply 6, Rs 400 | .565 | .388 | .118 | .067 | .061 | 16.8 |
| B1 40x175, 160x50, ply 6, Rs 400 | .597 | .408 | .169 | .090 | .064 | 19.4 |
| 40x225 no cap, Rs 400 | .523 | .452 | .173 | .090 | .064 | 11.6 |
| 200 mm: 40x166, 160x25, Rs 400 | .578 | .448 | .176 | .090 | .064 | 15.3 |
| 300 mm: 40x266, 160x25, Rs 400 | .521 | .352 | .175 | .090 | .064 | 19.8 |

- **Presented, 160 cap: dominated, narrowly.** 9 other grid designs are no worse on all six; largest uniform reflection margin 0.007. All 9 use 30 kg/m3 wool, cloth of 0.5 kg/m2 or more and Rs 300-600 (dominators.log). At 0.3 kg/m2 (T2) 30-50 Hz is 0.003 worse: a tie, not dominance. Largest single gains without loss elsewhere: 1-4 kHz 0.115, 50-100 Hz 0.07, TL 1.7 dB.
- **Presented, 100 cap: dominated by 130 grid designs (all 30 kg/m3)**, uniform margin 0.020, up to 3.2 dB TL.
- **Saved winner: not dominated on this grid.** Its 6 mm version is within 0.01 / 0.5 dB on most objectives: 9 mm ply buys nothing below 125 Hz at fixed depth.
- **With 40 kg/m3 as the only main wool and 100/160 caps, neither presented wall is strictly dominated.** Lowering Rs is a trade: it always gives back some 100-300 Hz.
(Dominator counts in dominance.csv include the reference itself where it lies on the grid.)

## Best designs at 200 and 300 mm (full grid, 150/32)
- 200 mm, equal weight, TL >= 16.7: 30x141, 160x50, ply 6, Rs 400: .607 .427 .164 .082 .063, 17.2 dB.
- 300 mm, same rule: gap 25, 30x241, 160x25, ply 6, Rs 400: .477 .289 .128 .066 .055, 16.9 dB.
- Depth is what moves 30-100 Hz.

## Plywood at fixed 234 mm (ply.csv)
6 -> 18 mm: TL 31.5-125 16.8 -> 17.9 dB, 125 Hz octave 21.1 -> 26.0, 250 Hz octave 31.6 -> 39.7; reflection 30-50 Hz .562 -> .629. The six objectives stop TL at 125 Hz and so understate thicker ply.

## Robustness (sigma x0.5, x1, x2 together; and main/cap opposed)
Absolute values do not survive: for the presented 160 wall 100-300 Hz spans 0.08-0.27, and low TL 11.6-24.2 dB.

Survive all five cases:
1. Light layer to the room, dense cap at the plywood.
2. Rs 900 -> 400 on the presented wall: 1-4 kHz falls 0.082-0.103; 100-300 Hz rises 0.016-0.028; below 100 Hz changes <= 0.003.
3. 160 cap isolates 1.6-3.9 dB more than 100 cap at 31.5-125 Hz (rigid frame). Removing the cap costs 1.5-9.6 dB (40x225).
4. 30 kg/m3 instead of 40 lowers 100 Hz-4 kHz reflection (100-300 Hz by 0.010-0.083 at Rs 400) and costs 0.8-2.8 dB low TL.
5. 300 mm beats 234 mm below 100 Hz.

Do not survive (sign changes): 160 vs 100 cap for reflection below 100 Hz; 25 vs 50 mm cap for 50-300 Hz reflection; front gap vs none; any one "best" cap thickness; T2 dominating the presented wall.

## Side probe outside the brief: limp wool frame (limp_probe.csv)
The model treats wool as immovable. Its own parameters give decoupling frequencies of about 54 Hz (40 kg/m3) and 103 Hz (160 kg/m3), so the frame can move in the band where TL and the cap are judged. Limp density formula: Panneton 2007, from memory, not fetched.
- Presented 160 wall: TL 31.5-125 falls 16.7 -> 10.2 dB. The 160-over-100 cap advantage falls 2.7 -> 1.0 dB.
- TL order of saved winner and presented 160 wall flips (10.9 vs 10.2). The 30 kg/m3 advantage at 50-100 Hz also flips (T1 .399 vs .363).
- The fabric result is unchanged: equal-weight optimum Rs 200-300; Rs 900 -> 400 gives 1-4 kHz .160 -> .065.
Real boards held by studs lie between the two limits.

## Fabric recommendation (fabric_rs.csv, 0.3 kg/m2, 40x200, 160x25, ply 6)
**Target Rs 300-500 Pa.s/m; accept 200-600.** Change in reflected fraction relative to Rs 400:

| Rs | 30-50 | 50-100 | 100-300 | 300-1k | 1-4k |
|---|---|---|---|---|---|
| 0 | +.013 | +.039 | +.056 | +.010 | -.027 |
| 100 | +.003 | +.020 | +.043 | +.003 | -.032 |
| 200 | +.001 | +.008 | +.026 | -.001 | -.027 |
| 600 | .000 | -.002 | -.015 | +.007 | +.037 |
| 900 | .000 | -.002 | -.027 | +.021 | +.095 |
| 1500 | .000 | -.002 | -.037 | +.049 | +.200 |
| 2000 | .000 | -.002 | -.040 | +.069 | +.271 |

- The range is a judgement: it weights the five bands equally, where the mean is flat (0.257-0.263 for Rs 200-600). Equal-weight optimum: 300 at sigma x0.5 and x1, 400 at x2.
- If only 50-300 Hz counted, more Rs would keep helping: .261 at 400, .244 at 900, .236 at 2000. That gain is smaller than the sigma uncertainty in the same band.
- Rs 900 is not a mistake in the bass; its cost is above 300 Hz. The earlier 600-1200 window matches the slide, it is not an optimum.
- Mass: 0.3-0.5 kg/m2 is fine. At Rs 400, 1.0 kg/m2 gives 50-100 Hz .378 vs .403 but 100-300 Hz .201 vs .170.
