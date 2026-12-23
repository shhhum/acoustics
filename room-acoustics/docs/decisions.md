# Decision log

Dated, append-only. Each entry: decision, evidence/mechanism, who. Negative results go here too.

## 2026-08-30 — Project kickoff (Andrew Shum + Claude Fable 5)

**Scope.** Acoustical simulator for a sound room inside a venue (8 × 15.5 × 2.9 m). Outputs: wall flow resistivity / impedance / absorption / TL; room modes, frequency response at listener, T60(f); inside→outside level difference.

**Constants confirmed by Andrew.**
- Sound-room walls run to the venue ceiling (no separate ceiling); H = 2.9 m.
- Two sources in the corners of one face, aimed at the room centre (monopoles in the FEM; aim used for drawing/statistical direct field only).
- Openings on the other three faces are open apertures centred on the face; height/width adjustable, 0 × 0 = closed. No doors in v1.
- Venue surfaces: hard shell with per-octave α editable in the UI.
- Timber frame ignored.

**Architecture.** Python engine (uv, Python 3.12, numpy/scipy/scikit-fem, FastAPI) + React/Vite/TS/recharts UI in the design language of `soundsystem-designer.jsx`. Chosen over an all-Python UI for chart quality and reuse of the existing look.

**Physics choices (evidence in `docs/research/2026-08-30-*.md`).**
- Wall: TMM with JCA per rockwool layer (JCAL optional; for fibrous wool the difference is negligible). Parameters from bulk density via Bies–Hansen σ(ρ) with d = 8 µm (calibrated ±10 % against manufacturer σ), φ = 1 − ρ/2600, α∞ = 1, Λ = √(8α∞η/(σφ)), Λ′ = 2Λ. All overridable. Miki retained as oracle.
- Surface impedance via the stable impedance recursion, with both rigid-backed and venue-backed terminations; TL via the four-pole formula; field incidence = Paris integral to 78°.
- Room FEM: trilinear hex on a structured grid (scikit-fem), Robin BC β = ρc/Zs from the TMM (locally-reacting approximation — known to misestimate for thick wool; a volumetric-JCA arm is scheduled as M6 to quantify the error), modal projection onto Neumann modes for dense sweeps, T60 from IFFT → Schroeder integration. Statistical Sabine/Eyring alongside.
- Coupled venue + room: single structured mesh with the wall volume removed and the wall applied as a 2-port interface from the TMM; openings meshed as air; direct per-frequency sparse solves at 1/12-octave to a 200 Hz default cap; statistical (composite TL + power route) above.
- FEM cap defaults: 300 Hz (room), 200 Hz (coupled). Schroeder frequency of the treated room is ~150–250 Hz so statistical methods are valid above.

**Findings already known before writing code (from the literature; to be verified numerically here).**
- The wall as specified is single-leaf: TL ≈ plywood mass law. No mass-air-mass resonance inside the wall.
- Open apertures cap isolation at TL_max = −10 log10(open fraction); this will be the binding constraint.
- Grading: low σ facing the room; grading helps modestly; total σd/ρc ≈ 2–4 dominates → 35–50 kg/m³ average for ~100 mm builds.
- The suggested air gap improves absorption (quarter-wave) but not isolation for a single-skin wall.

**Process.** Branch → PR → merge per milestone; research memorialized in-repo the day it lands; runs are append-only on disk with provenance; golden-baseline first (reproduce the existing JSX Miki curve before trusting the JCA implementation).

**Not accessible.** LinkedIn patents page (HTTP 999); patents recovered from Google Patents instead. Rod Gervais book not accessible; its numbers are not used.

## 2026-08-30 — Room solver (M3): what worked and what didn't (Claude Fable 5)

- **Modal projection works.** Analytic rigid-box cosine modes sampled on the FEM mesh (Rayleigh–Ritz on the assembled K, M, B) give a 970-mode reduced model for the default room at a 300 Hz cap; the full sweep (0–300 Hz at 0.5 Hz) takes ~25 s. FEM `eigsh` eigenfrequencies match the analytic ones to 0.1 % (0.14 m mesh). A direct complex sparse solve costs 17 s *per frequency* at 29k DOF (SuperLU fill-in) — sweeps must use the reduced model; M4 will need a better sparse solver or a reduced basis of its own.
- **Basis truncation:** listener pressure error vs. the direct FEM solve is 10–27 % with modes retained to 1× the cap and 3–4 % at 2×; default `basis_margin` = 1.6.
- **Modal damping via QEP:** with the reduced FEM matrices, K̃a = k²M̃a (k = ω/c), so the ω-QEP needs M̃/c². With that fix the modal T60s (0.4–0.55 s) agree with Eyring (0.47 s) for the default stack.
- **Negative result — zero-phase band windows for T60.** A frequency-domain 1/3-octave window (brick-wall with soft edges, then a Butterworth-magnitude |H|²) rings for ~0.1 s and, being symmetric in time, wraps into the periodic IR; the Schroeder curve floors at −10 dB and T60 comes out at 30–200 s even for a synthetic single mode with a known 0.5 s. Fix: causal Butterworth band-pass applied to the time-reversed IR (ISO 3382 practice).
- **Negative result — zero-phase high-pass.** The volume-velocity impulse leaves a 1/ω compliance drift ((0,0,0) mode) that never decays; removing it with a real spectral window put ~2 % of the energy at negative time (same wrap). Fix: shape the spectrum with *minimum-phase* analog Butterworth transfer functions (HP 2nd order at 16 Hz, LP 4th order at 0.9 f_max). Synthetic check now returns 0.50 s; room bands give 0.33–0.37 s at 63–100 Hz vs Eyring 0.46 s.
- Fit range is adaptive (T20 → T10 when the late floor is within 10 dB); bands with < 10 dB of range report no value rather than a wrong one.

## 2026-08-30 — Coupled isolation solver (M4) (Claude Fable 5)

- Direct sparse LU per frequency is the pragmatic choice at venue scale: 2.5–3.8 s at 16.6k DOF and 8.6 s at 38.8k (SuperLU; MMD_AT_PLUS_A vs COLAMD within 1.5×). GMRES+ILU was 10× slower (43 s) and `python-mumps` had no installable wheel. Frequencies are solved in parallel processes (spawn context; matrices pickled once per worker).
- The wall enters the coupled model as a normal-incidence 2-port from the same TMM used for the Wall page; openings are meshed as air through the wall thickness; the mesh's wall band is a hole (probe points inside it are masked).
- First statistical result for the default scene (9.3 % open area, hard venue): the venue-average level is within ±3 dB of the room level at low frequency — the venue's own absorption, not the wall, sets the outside level once openings exist. TL_max from the openings is 10.3 dB.

## 2026-08-30 — First numerical results on the design questions (TMM, `sim/soundroom`, this commit)

Field-incidence absorption (venue-backed), band means:

| stack (150 mm wool + 12 mm ply) | σd/ρc | 63–125 Hz | 125–250 | 250–1k | 1k–4k |
|---|---|---|---|---|---|
| 40 → 100 kg/m³ (50 + 100 mm), light first | 15.5 | 0.45 | 0.71 | 0.89 | 0.95 |
| 100 → 40 kg/m³, dense first (control) | 15.5 | 0.43 | 0.57 | 0.73 | 0.88 |
| uniform 60 kg/m³ | 9.5 | 0.48 | 0.73 | 0.84 | 0.93 |

- **Ordering matters** (light layer facing the room): the reversed control loses 0.14–0.16 in the 125 Hz–1 kHz range — the face reflects. Confirms the literature.
- **Grading vs uniform**: the graded stack wins only above ~250 Hz (0.89 vs 0.84); the uniform 60 kg/m³ slab is as good or better below, because its total resistance (σd/ρc = 9.5) is closer to the 2–4 optimum than the graded stack's 15.5. Total σd matters more than the profile — also as predicted.
- **Air gap** (100 mm of 45 kg/m³): 63–125 Hz 0.29 → 0.40 and 125–250 Hz 0.66 → 0.77 with a 100 mm gap behind the wool; no change above 250 Hz. The quarter-wave mechanism, quantified.
- **Isolation (coupled FEM, default scene)**: with three 0.9 × 2 m open doorways (9.3 % of the wall area) and a hard venue, the venue-average level is only 3–6 dB below the room level between 25 and 200 Hz; the statistical model gives −2…+3 dB. The opening cap (TL_max = 10.3 dB) and the venue's own absorption dominate; the wall build is nearly irrelevant to the outside level until the openings are closed.

## 2026-12-06 — 160K vs 100K cap behind 40×200, fabric 3 mm / ply 6 mm (Andrew Shum asked; Claude Fable 5.2 computed)

Presentation curves, `scripts/compare_caps_presentation.py` → `docs/research/figures/2026-12-06-cap-160-vs-100/` (PNG + CSV). Control reproduced first: wall A at fabric 1 / ply 9 gives refl 50–300 = 0.270 (recorded 0.269), TL125 = 22.5 dB (recorded 22.6). Field incidence, venue-backed, band means:

| band (Hz) | refl 160 cap | refl 100 cap | TL 160 | TL 100 |
|---|---|---|---|---|
| 20–30 | 0.620 | 0.572 | 14.5 | 12.3 |
| 30–50 | 0.562 | 0.544 | 15.1 | 12.6 |
| 50–100 | 0.401 | 0.420 | 16.8 | 14.0 |
| 100–150 | 0.207 | 0.211 | 20.5 | 18.2 |
| 150–300 | 0.106 | 0.106 | 28.2 | 27.4 |
| 300–1k | 0.111 | 0.111 | 50.7 | 49.4 |
| 1k–4k | 0.159 | 0.159 | 83.4 | 78.5 |

- Cap density is invisible from the room above ~150 Hz; the curves cross at ~50 Hz (100 cap reflects 0.05 less at 20–30 Hz, 160 cap 0.02 less at 50–100 Hz). 160 cap isolates 2–3 dB better below 150 Hz. Same trade as the 2026-09-01 sub-band finding.
- **Side effect of the 3 mm fabric (not asked, flagged):** with the fabric's σ unchanged, 3 mm means Rs = 900 Pa·s/m (was 300), and reflection above 300 Hz rises from ~0.05–0.09 to 0.11–0.16. Areal mass was left at 0.3 kg/m² as the Wall tab does. Whether the real fabric is 3× as resistive is unverified — needs its datasheet airflow resistance.
- 6 mm ply vs 9 mm lowers TL by ~2 dB in the low octaves (mass law).

## 2026-12-23 — Which fabric the slide-06C wall assumes; fabric sweep on that wall (Andrew Shum asked; Claude Fable 5.2 computed)

`scripts/sweep_fabric_presentation_wall.py` → `docs/research/figures/2026-12-23-fabric-on-presentation-wall/fabric_sweep.csv`. Both controls reproduced first (wall A 0.270 / 22.5 dB; slide wall band means to three decimals).

- The slide's curves assume a facing of **Rs = 900 Pa·s/m, 0.3 kg/m²** (3 mm × default 300 kPa·s/m²).
- Fabric Rs is irrelevant below 100 Hz and to TL (≤ 0.3 dB). Between Rs 200 and 900, reflection falls at 150–300 Hz (0.166 → 0.106) and rises at 1–4 kHz (0.037 → 0.159): a trade, not a monotonic rule.
- Matching window Rs 600–1200 at 0.25–0.35 kg/m². At Rs 900 areal mass matters (0.1 → 1.0 kg/m²: 300–1k band 0.053 → 0.179).
- Thickness has no role beyond Rs and mass. Model only; nothing measured. Sourcing consequences in `sound-system/reports/61-fabric-matching-presentation-wall.md`.

## 2026-12-23 — Full re-analysis of the wall simulator and the chosen build (Andrew Shum asked; six Opus 5.6 audits + six verifiers; synthesis Claude Fable 5.2)

Record: `docs/research/2026-12-23-wall-reanalysis.md`. Model output only; nothing measured.

- **Code is correct** (three independent re-implementations agree to rounding error; layer order confirmed: `layers[0]` faces the room).
- **The fabric was never optimised.** Rs 300 was a default; Rs 900 on the slide is default resistivity x 3 mm. Plywood 6 mm has no recorded reason. The selecting sweep was never committed; `scripts/reanalysis-2026-12-23/provenance/02_sweeps.py` now reproduces it.
- **Robust:** light low-resistivity wool to the room, dense layer never at the fabric, deeper is better; the presented wall is near the best possible with 40/160 kg/m3 wool.
- **Not established:** the dense cap as an absorption gain (it costs 20-50 Hz; its case is isolation); 160 vs 100; any TL below ~125 Hz (rigid-frame assumption; treat as +-5-10 dB).
- **Retraction:** the low-frequency TL values in the 2026-12-06 entry and on the presentation chart must not be quoted as expected performance. The 2026-12-23 entry's "matching window Rs 600-1200" reproduces the slide and is not an optimum; equal band weighting gives about 250-450 (accept 200-600).
- Open: owner's band weighting, origin of 6 mm ply / 3 mm fabric, supplier airflow resistivity, batt fixing, stud spacing, whether doorways close.

