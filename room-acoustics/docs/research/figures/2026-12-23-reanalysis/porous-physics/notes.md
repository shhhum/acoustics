# Porous-physics audit (2026-12-23, Claude Opus 5.6 sub-agent)

Scripts: `scripts/reanalysis-2026-12-23/porous-physics/` (`indep.py`, `run.py`, `check_limp.py`). Raw output: `run.log`, `check_limp.log`, CSVs here.
All reflected values are field incidence, venue-backed, averaged on the 400-point log grid.

## Verdict
The formulas are coded correctly. The rockwool ranking (light front, thin dense back at the plywood) survives the sigma uncertainty.
The absolute numbers and the small margins (100 vs 160 cap; 40 vs 30 front if the wool frame moves) do not.

## Control
Code 0.270 / 22.5 dB (recorded 0.269-0.270 / 22.5-22.6). Independent TMM + JCA: 0.270; largest difference over the grid 3e-16 in reflection, 3e-14 dB in TL.

## Formulas
| item | check | result |
|---|---|---|
| JCA density, bulk modulus | own code in dynamic-tortuosity form; APMR page fetched | identical to 1e-15, 20 Hz-10 kHz, all four densities |
| JCA itself | exact circular-pore (Bessel) solution | within 2.4 % (Zc), 3.0 % (k). Tests the equations, not fibre geometry |
| Miki | APMR page fetched | within 0.09 % / 0.22 % (rounded coefficients) |
| Delany-Bazley | original 1970 coefficients, from memory | within 0.6 % / 0.9 % |
| Strutt mineral fibre 4.4 eta (1-eps)^1.59/a^2 | Strutt page fetched (cites Cox & D'Antonio) | matches |
| Bies-Hansen 3.18e-9 rho^1.53/d^2 | from memory only | matches; fitted to glass fibre, not stone wool |
| signs | e^{+jwt}; Im k < 0, Re Zc > 0 | consistent |
| JCAL | default k0' = phi L'^2/8 | identical to JCA by construction, so "JCAL agrees" is not evidence |

Miki/DB lower limit f/sigma > 0.01: 90, 140, 570, 1171 Hz at 30, 40, 100, 160 kg/m3. The code uses f/sigma, as APMR does; the 1970 form is rho0 f/sigma (75-973 Hz). Miki is therefore an extrapolation in much of the bass band and cannot validate JCA there.

phi, alpha_inf, Lambda and Lambda' defaults are plausible estimates, not measurements. Varying them (Lambda x0.67/x1.5, Lambda' = Lambda, alpha_inf 1.1, phi -0.01) moves R 50-300 by at most 0.004.

## Flow resistivity
19 stone-wool rows, 23-100 kg/m3, from jochenschulz.me (fetched through a page-summarising tool). The page names no test standard or direction, and appears to compile product data. These are published values, not verified measurements.
- Code / published: geometric mean 1.22, range 0.75-1.83. Strutt a = 3 um: 0.97, range 0.57-1.46.
- Four products at 40 kg/m3 are 10.0-10.8 kPa.s/m2; the code uses 14.0 (30-40 % high).
- Two products at 100 kg/m3 are 43 and 50; the code uses 57.
- NO data at 160. Code 117, Strutt 100, extrapolated refit 83.
- Refit: sigma = 66.2 rho^1.40, scatter x/1.23.

Fibre diameter: 3-6 um is stated by OEKOBAUDAT (fetched). 8 um is therefore not a physical diameter but a fitted constant; the best fit here is 8.8 um. Putting a real 4 um into this formula gives 56 kPa.s/m2 at 40 kg/m3, about 5x published. Do not "correct" d to the physical value. A likely reason is shot and diameter spread (not tested).

## Sensitivity, mean reflected fraction
`sigma_sensitivity.csv` has every case. Lambda is recomputed with sigma.

| wall | case | 50-100 | 100-300 | 300-1k | 1-4k | 50-300 | TL125 |
|---|---|---|---|---|---|---|---|
| saved 30/160, Rs 300, ply 9 | base | .397 | .126 | .062 | .044 | .232 | 20.5 |
| | front x0.5 / x2 | .394 / .427 | .101 / .221 | .044 / .109 | .042 / .054 | .216 / .302 | 18.3 / 24.1 |
| | cap x0.5 / x2 | .419 / .383 | .127 / .124 | .062 / .062 | .044 / .044 | .241 / .225 | 19.2 / 23.0 |
| presented 40/160, Rs 900, ply 6 | base | .401 | .144 | .111 | .159 | .244 | 20.9 |
| | front x0.5 / x2 | .374 / .475 | .086 / .265 | .111 / .145 | .163 / .163 | .199 / .347 | 17.7 / 25.8 |
| | cap x0.5 / x2 | .419 / .386 | .145 / .142 | .111 / .111 | .159 / .159 | .252 / .237 | 18.7 / 24.3 |
| presented 40/100, Rs 900, ply 6 | base | .420 | .145 | .111 | .159 | .253 | 18.7 |
| | front x0.5 / x2 | .382 / .487 | .090 / .265 | .111 / .145 | .164 / .163 | .204 / .352 | 15.6 / 23.5 |
| | cap x0.5 / x2 | .437 / .401 | .146 / .144 | .111 / .111 | .159 / .159 | .260 / .244 | 17.5 / 20.7 |

The front layer controls the result; the cap barely matters to reflection. x2 is outside the published range (worst product is 1.33x the code), so the realistic direction is towards lower sigma.

## Missing physics: the wool frame can move
The code holds the fibre skeleton still. Below roughly sigma phi^2/(2 pi rho) = 47, 54, 84, 103 Hz (30, 40, 100, 160) air drag can carry it. The limp model (frame has mass, no stiffness) is the opposite extreme. The formula was recalled, then re-derived from the momentum equations in `check_limp.py` (agreement 1e-15).
Presented 40/160: R 50-300 .244 -> .204; R 50-100 .401 -> .361; TL at 125 Hz 20.9 -> 17.3 dB. Saved wall: .232 -> .211; 20.5 -> 18.4 dB.
A real slab has stiffness and its own resonances (not modelled), so truth need not lie between the two.

## Does the ranking survive?
20 cases: 5 sigma laws x rigid/limp x two fabric/plywood sets; 19 stacks of 225 mm (`ranking.csv`). This is a small grid, not a repeat of the full sweep.
- Dense layer facing the room is much worse in every case (.278 or more, against .195-.411 for 30/160 in the same case).
- 30/160 is best or within .007 of best in every case.
- 40/160 beats 40 with no cap everywhere, but only by .001-.022.
- 160 vs 100 cap (40 front): .000-.010. Not distinguishable given the sigma uncertainty.
- 30 vs 40 front: .036-.038 better at nominal sigma, rigid; .005-.006 limp; reversed by .005-.007 at half sigma, limp.
- Gaps did not win any case; one gap stack comes within .002 of the best at sigma x4.

## Negative results / not verified
- The "manufacturer" 14.9 / 26.0 / 52.3 kPa.s/m2 calibration could not be checked (Gearspace returned 403).
- Bies-Hansen constant and DB 1970 coefficients are from memory.
- Through-plane versus in-plane sigma, frame elasticity: not modelled.
- No impedance-tube data on these products were found.
