# Code review of the wall path (2026-12-23)
*Claude Opus 5.6 sub-agent. Scripts: `scripts/reanalysis-2026-12-23/code-review/01..06`; logs and CSVs in this folder. Control reproduced before every run: 0.2700 / 22.52 dB.*

## Verdict
The arithmetic is right: the engine agrees with an independently written solver to about 1e-13. What is not sound is (1) the fabric input, (2) the assumption that the wool cannot move, which the bass results depend on, and (3) the provenance of the word "optimum". Light wool in front of a thin dense layer at the plywood survives. The exact cap (160 or 100, 25 or 50 mm) is not resolved by this model. The bass isolation curve shown to the agency is probably optimistic.

## Verified by independent calculation (01)
- Wool model retyped from memory and a separate wave-amplitude solver (no transfer matrices): |R|^2 and TL agree for both presented walls and the saved wall, 0-77 deg.
- Rigid-backed layer, field mass law (closed-form integral), coincidence transparency, power flux per layer, lossless conservation, subdivision, TL reciprocity and quasi-static limit all pass.
- Order: `layers[0]` touches the fabric, `layers[-1]` touches the plywood. Dense layer at the fabric gives refl 50-300 = 0.501 against 0.244.
- No mm/m, kPa/Pa or rayl error found.

## Findings
1. **Fabric trap.** Rs = 3e5 x thickness, so 1 -> 3 mm gave 300 -> 900 Pa.s/m; mass stayed 0.3 kg/m2. Presented wall, Rs 300 -> 900: refl 50-300 0.269 -> 0.244; 1-4 kHz 0.049 -> 0.159. At 900 the fabric absorbs 0.51 of incident energy at 1-4 kHz, more than the wool (0.33). No fabric warning fires: threshold 1032 Pa.s/m = 3.44 mm.
2. **Fabric mass is a hidden second variable.** Not shown in the UI. At Rs 900, refl 50-300 is 0.280 (0.1 kg/m2), 0.244 (0.3), 0.351 (cloth unable to move). 300-1k: 0.053 / 0.111 / 0.211.
3. **Rigid-frame wool.** The fabric may move but the wool may not. Frame decoupling estimate: 54 Hz (40K), 103 Hz (160K), inside the design band. Free-moving (limp) wool, presented 160 wall: TL 20-30 Hz 14.5 -> 5.7 dB, 50-100 Hz 16.8 -> 10.4, 100-150 Hz 20.5 -> 17.0; refl 50-300 0.244 -> 0.204; refl 30-50 0.562 -> 0.611. The advantage of 160 over 100 in TL at 50-100 Hz falls from 2.8 to 1.1 dB. Real wool lies between, depending on fixing. Limp formula is Panneton 2007 from memory; only its two limits were checked. Elastic frame and panel modes are not modelled.
4. **The winner cannot be regenerated.** `sweep_wall.py` has ply 12, no 160 kg/m3, equal splits only and a different objective. It does reproduce its own 250 mm table. The 1244/322/9566-stack sweep and the 40/160-only sweep were not committed.
5. **Winner label.** The documented 250 mm winner has a 15 mm gap; the saved "winner" has none (0.232 against 0.231, no acoustic consequence). The document's own finding 2 prefers the gap in front of the cap (0.227).
6. **Choice robustness (04).** 225 mm wool, Rs 300/900, rigid/limp, sigma x0.5-1.5. Among 40K fronts, 160x25 is within 0.007 of the best in all 20 cases. 100x25 is within 0.017. Leaving the cap out (40K x 225) changes 50-300 by -0.004 to +0.028 and reflects 0.01-0.20 less at 20-50 Hz. 30K front beats 40K by 0.037-0.041 (rigid, nominal), 0.004-0.010 (limp, nominal). So the cap is a weak preference on reflection.
7. **Chart labels.** "Fabric 3 mm" hides Rs 900. "Diffuse-field" is a 0-78 deg average, no openings, no flanking; the 120 dB axis is not achievable in a building. Docs give a 10.3 dB cap with the default doorways. UI "heat in wool" includes fabric heat.
8. **TL band means average dB.** 1-4 kHz 83.4 against 76.5 dB energy-averaged; 300-1k 50.7 against 43.3; 50-100 Hz 16.8 in both.
9. **`compare_caps_presentation.control()` never aborts,** though its docstring says so; shown with a broken engine.
10. **Warnings.** Presented walls give only "sigma d/rc = 13.9 (10.3) - the face will reflect". It fires for every candidate here including the control and the saved wall, sums the whole stack while naming the face, omits the fabric, and is absent from the chart.
11. **TL uses 256 angles, energy.transmitted 64:** up to 1.6 dB apart near 9.5 kHz.
12. **Sigma at 160 kg/m3 (117 kPa.s/m2) is an extrapolation** beyond the 40-100 calibration. The +-50 % band moves presented refl 50-300 from 0.204 to 0.297 and TL125 from 15.6 to 25.4 dB: larger than any cap difference.

## Convergence (02)
n_theta 16-128: <= 0.0004 in reflected, no effect on TL (fixed 256). n_freq 100-1600: <= 0.003 and <= 0.2 dB. The 50-300 metric is a log-frequency mean: 0.244, against 0.180 for a linear-frequency mean. Upper angle 60/78/90 deg: 0.275/0.244/0.246.

## Tests
44 pass. Mutation test, 19 deliberate faults (06): 11 survive the full suite, including default fabric sigma x10, Rs ignoring thickness, plate bending sign, oblique kz, the 1/cos in oblique TL, the 78 deg limit, sigma at 160 halved, octave averaging and both warnings. Three of the 8 catches (fabric mass, fabric dropped, Lambda ratio) came from `test_openings_dominate_over_heavy_wall`; the Lambda case was inspected and tripped a 10 dB threshold at 9.5 dB, so it is incidental. The Bies-Hansen test is circular: d = 8 um was fitted to the same three points. Script 01 covers the analytic gaps.

## Defaults that look like design decisions
| default | value | effect on presented wall |
|---|---|---|
| fabric sigma | 3e5 | sets Rs; large (finding 1) |
| fabric mass | 0.3 kg/m2 | large (finding 2); not in UI |
| fabric free to move | yes | large |
| wool frame | rigid | large in bass (finding 3); not stated in UI |
| fibre diameter, sigma fit | 8 um | large (finding 12) |
| ply density | 600 | TL125 +-0.4 dB for +-100 |
| ply E, loss, nu, plate/limp | 8 GPa, .03, .3, plate | E, loss, plate/limp: none below 300 Hz, <= 0.4 dB at 1 kHz; nu not run |
| alpha_inf step at 90 kg/m3 | 1 -> 1.05 | none |
| angle limit | 78 deg | small |
| venue side | open air, anechoic | not tested here; brick section differs (docs) |
| ply default | 9 mm | presented wall uses 6: TL125 -1.3 dB |

## Not verified
No measurement of any material or wall. External sources in the repo docs were not re-fetched. UI reviewed by reading, not run.
