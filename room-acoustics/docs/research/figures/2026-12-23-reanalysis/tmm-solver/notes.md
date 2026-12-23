# tmm-solver audit (2026-12-23, Claude Opus 5.6 sub-agent)

Scripts: `scripts/reanalysis-2026-12-23/tmm-solver/` (`indep.py`, `compare.py`, `frame.py`, `frame_checks.py`, `local_reaction.py`). Raw outputs: `*_output.txt` here. Control reproduced: refl 50-300 = 0.270, TL125 = 22.5 dB. Existing tests: 44 pass.

## 1. The solver solves its equations correctly (verified by own calculation)
The independent code uses a global wave-amplitude system, not transfer-matrix products, and computes the heat in each layer directly.
- Same angles: max |dR2| 1.7e-15, relative tau 1.6e-14 (winner, reversed winner, presented 160/100, plywood alone; 0-85 deg, 20 Hz-10 kHz).
- Field averages, multilayer walls: dR < 7e-6; dTL <= 0.07 dB (at 9.5 kHz). Rigid-backed 100 mm slab: d-alpha < 7e-6 field, < 5e-5 random.
- Reflected + transmitted + directly computed heat = 1 to 4e-16.
- Plywood alone: mass law to 1e-14 dB at normal incidence; dips at 3.1 / 2.05 / 1.54 kHz for 6 / 9 / 12 mm (fc 2824 / 1882 / 1412 Hz).
- Weight sin(2 theta) = 2 sin cos: correct. Limit 78 deg; going to 90 changes refl 50-300 by 0.002, 20-50 by 0.012. 64 angles suffice for walls with wool.
- 64 angles are not enough for `energy.transmitted` of bare plywood near coincidence (1.7 dB); `TL.field` uses 256 (0.009 dB). No effect on wool walls.
- JCA formulas match the Matelys APMR page (fetched).

## 2. Layer order: settled
config, wall.py, tmm.py, UI, drawing script and the JSON agree: room side first. The saved winner is fabric | 30K | 160K | plywood. Dense layer is AGAINST THE PLYWOOD. Reversed gives refl 50-300 = 0.499 instead of 0.232, so the earlier reviewer's remark simply confirms the convention.
The JSON omits the 15 mm gap of the documented sweep winner; effect 0.001-0.005, negligible.

## 3. Chart
"Reflected" is the field average of |R|^2 with air (venue) behind = 1 - alpha_air. CSV matches the independent solver to 1.1e-5. It is not a rigid-backed laboratory absorption coefficient.

## 4. Main defect: wool cannot move in the model
The JCA model holds the fibre frame still. The wool here weighs 12 kg/m2 against 3.6 kg/m2 of 6 mm plywood. At low frequency air drag (sigma*d = 5700 Pa.s/m) exceeds the wool's inertia, so the wool is carried along and stops resisting the flow. Coupling frequency sigma/(2 pi rho): 56 Hz (40K), 116 Hz (160K).

Derivation. u = frame displacement, r = relative flux displacement, rho_t = rho_1 + phi rho_0.
Air: p' = w^2(rho_0 u + rho_eq r). Whole medium, no frame stiffness: p' = w^2(rho_t u + rho_0 r). With w_tot = u + r:
rho_limp = (rho_t rho_eq - rho_0^2)/(rho_t + rho_eq - 2 rho_0). Same as Panneton 2007 (JASA 122 EL217; formula from memory. Its abstract, seen in search, says limp and rigid differ mainly at low frequency).

Real batts have stiffness, so a full Biot model was also run (oblique, isotropic). E = 398 kPa at 100 and 1375 kPa at 160 kg/m3, loss 0.3 (Ballesteros Villarreal et al. 2023, Forum Acusticum 0635, Table 2, fetched; printed as MPa, read as kPa). E at 30/40 kg/m3 is my extrapolation (17/35 kPa), varied by 3 each way. Checks: Biot -> rigid 3e-5; -> limp 0.001; -> thin plate 0.2-1.0 dB; passive.

Presented wall, 160 cap, infinite panel (tau-averaged octaves):
| model | TL 31.5 | 63 | 125 | 250 | refl 20-50 | refl 50-300 |
|---|---|---|---|---|---|---|
| simulator (rigid frame) | 14.8 | 16.3 | 20.5 | 29.7 | 0.588 | 0.244 |
| limp | 6.5 | 9.3 | 16.4 | 27.4 | 0.593 | 0.203 |
| Biot E/3 | 6.6 | 9.2 | 18.6 | 32.7 | 0.638 | 0.215 |
| Biot E | 7.4 | 9.0 | 17.0 | 32.5 | 0.587 | 0.235 |
| Biot 3E | 8.2 | 10.8 | 13.6 | 28.3 | 0.546 | 0.242 |

- TL is overstated by about 7-8 dB at 31.5 Hz, 5-7 dB at 63 Hz, 2-7 dB at 125 Hz.
- Band-mean reflection moves by -0.04 to 0. The curve changes shape: worse near 50-80 Hz (up to about +0.15), better at 100-150 Hz.
- 160 vs 100 cap: TL advantage drops from 2.4-2.8 dB to 0.4-0.9 dB at 31.5/63 Hz. The reason to prefer 160 for isolation largely disappears there.

## 5. Does the ranking survive? Yes, with smaller margins
Fabric Rs 300, 9 mm ply, 225 mm wool. 30x200|160x25 is best on refl 50-300 in all five frame models ranked (rigid, limp, Biot E/3, E, E unbonded; 3E was not ranked); reversed is worst; 30K beats 40K for the same build; 60K full depth is second worst.
But the cap's gain over plain 30x225 falls from 0.029 to 0.008-0.011, below the uncertainty from +-50 % flow resistivity, and plain 30x225 reflects 0.07-0.11 less at 20-50 Hz. The cap still adds about 2 dB TL at 50-100 Hz (5 dB in the simulator).

## 6. Local reaction
None in the wall chart: refraction in every layer is kept. The room FEM and the coupled isolation solver do freeze the wall at one angle (documented); reflection error <= 0.007 in band means; the normal-incidence 2-port gives TL 2-3.5 dB higher than field incidence below 300 Hz.

## 7. Finite wall with studs (estimate, not verified)
- A real 4 x 2.9 m panel radiates poorly at low frequency: TL up about +8 dB at 31.5, +3 at 63, 0 at 125 Hz (Davy 2009 form, from memory).
- Stud-bay resonance of 6 mm ply: 66 Hz (0.4 m bays) or 30 Hz (0.6 m), down to 32 / 14 Hz if it carries the wool. TL falls near resonance.
- Studs, leaks and openings bypass the wool: the 60-85 dB above 500 Hz is not achievable in a building. Sub-100 Hz TL carries roughly +-5-10 dB. Errors of opposite sign may partly cancel at 31.5 Hz; do not rely on it.

## 8. Small items
- Octave TL averages dB instead of transmitted energy: overstates by 0-0.7 dB up to 125 Hz, 1.5-1.8 at 250, 1.8-2.9 at 500-1000 Hz.
- Research doc says fc of 12 mm ply is about 2.0 kHz; code and hand calculation give 1.41 kHz.
- `total_sigma_d_over_rho_c` leaves out the fabric (900 Pa.s/m = 2.2 rho c).
