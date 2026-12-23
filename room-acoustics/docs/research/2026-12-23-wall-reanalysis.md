# Re-analysis of the wall simulator and the chosen wall build

Date: 2026-12-23. Asked by Andrew Shum ("how did we come up with that material choice and thickness … run a
full re-analysis of the wall simulator code and the solution we found; use Opus 5.6 sub-agents").
Six audits and six adversarial verifiers, all Claude Opus 5.6; orchestration and this synthesis by Claude
Fable 5.2. Scripts: `scripts/reanalysis-2026-12-23/<key>/` (verifiers in `…/verify/`); outputs, logs and
long-form notes: `docs/research/figures/2026-12-23-reanalysis/<key>/`; all twelve structured results:
`…/workflow-results.json`. Absolute paths in copied files were replaced with `<repo>`.
**Everything here is model output. No wall, wool or fabric has been measured.**

## 1. How the presented wall came about (provenance audit, verified)

| Element | Origin | Optimised? |
|---|---|---|
| Light wool to the room, thin dense layer at the plywood | 2026-09-01 sweeps, objective = mean reflected energy 50–300 Hz | Yes, within the model |
| 30 kg/m³ × 200 + 160 kg/m³ × 25 (saved "winner") | Rank 1 of 686 light-first stacks (1 of 4,446 any order), rigid-frame model | Yes, but by a 0.0003 margin; 14 stacks within 0.01 |
| 40 kg/m³ instead of 30 | Supplier has no 30 kg/m³ stone wool (recorded 2026-09-01); best of the 40/160 set, tied with 40×175 + 160×50 | Constrained choice |
| 160 vs 100 kg/m³ cap | 2026-12-06 comparison | Not decidable on reflection (≤ 0.01) |
| Fabric 1 mm → Rs 300 Pa·s/m | Simulator default, fixed in every sweep | **Never a variable** |
| Fabric 3 mm → Rs 900 Pa·s/m | Thickness entered for the presentation; Rs = default resistivity × thickness | **Artefact** |
| Fabric mass 0.3 kg/m², free to move | Hidden defaults | Never a variable |
| Plywood 6 mm (was 9 mm) | Entered for the presentation; no reason in the record (the sound-system folder treats 6 mm ply and 3 mm fabric as given facts of the room) | Not optimised |

The sweeps that selected the wall were never committed as a script; `scripts/sweep_wall.py` could not have
produced the winner. 103 of 115 documented numbers reproduce at strict tolerance, the rest within 0.005 or
0.6 dB. `scripts/reanalysis-2026-12-23/provenance/02_sweeps.py` is now the reproducible record.

One change at a time, reflected 50–300 Hz: saved wall 0.232 → front 40K 0.270 → fabric Rs 900 0.245 →
ply 6 mm 0.244. Reflected 1–4 kHz: 0.044 → 0.159, all from the fabric.

## 2. Is the code right? Yes. (three independent re-implementations)

- An independently written solver matches the simulator to 7e-6 in reflection and 0.07 dB in TL after angle
  averaging; a second and a third (different method) agree to 0.001 and 0.1 dB.
- Porous formulas (JCA, Miki, Delany–Bazley, resistivity fits) match published equations to rounding error.
- Layer order is unambiguous and correct: `layers[0]` faces the room. Dense layer at the fabric gives 0.50
  reflected instead of 0.23. "Reflected" on the chart is 1 − absorption with the venue behind.
- Units, energy conservation, frequency and angle grid convergence check out. Tests pass, but a mutation test
  shows the suite misses 11 of 19 deliberate faults (fabric, oblique incidence, plate stiffness, averaging).

## 3. What is wrong: assumptions and inputs, not arithmetic

1. **Fabric resistance is tied to thickness** (`config.py` Fabric: Rs = 3e5 × thickness). Changing 1 mm to
   3 mm tripled Rs silently. The 2026-12-06 decision entry flagged it, but the flag never reached the chart.
2. **The wool is assumed unable to move.** 12 kg/m² of wool sits in front of 3.6 kg/m² of plywood; below
   roughly 50–100 Hz the wool moves with the air. Limp-frame and elastic (Biot) checks, by four agents with
   two methods, lower the infinite-panel TL of the presented wall from 14.8 / 16.3 / 20.5 dB at
   31.5 / 63 / 125 Hz to about 6.5–8 / 9–11 / 13.5–18.5 dB. Finite panel size works the other way
   (about +6 / +3 / +1.6 dB). Net: the presented curve is perhaps 1–2 dB high at 31.5 Hz, 4 dB at 63 Hz,
   2 dB at 125 Hz, and how the batts are held could move it much further either way.
   **Treat TL below about 125 Hz as unknown to roughly ±5–10 dB.** Rigid and limp do not bracket reality:
   elastic wool has its own resonance in the band (refuted claim, see verifier of code-review).
3. **Wool flow resistivity is an estimate.** Against published stone-wool data the simulator's values scatter
   0.75–1.9× with both signs (an auditor's "biased high" was corrected: several reference values are
   declared minimums). One published value at 160 kg/m³ exists (88 kPa·s/m², simulator 117). Within the
   stated ±50 %: reflected 50–300 Hz 0.20–0.30, TL 125 Hz 15.6–25.4 dB.
4. **The objective left out 20–50 Hz and everything above 300 Hz.** The dense cap raises 20–50 Hz reflection
   by about 0.05–0.09 in every model; over 20–300 Hz, no cap beats the 160 cap on the presented wall
   (0.349 vs 0.360 rigid; 0.316 vs 0.334 limp).
5. **Infinite unsupported panel.** 6 mm plywood between studs has a first panel mode near 65 Hz (400 mm
   bays) or 29 Hz (600 mm), lower with wool attached. Stud spacing is not an input anywhere.
6. Minor: band TL averages decibels, not energy; log-frequency band means (0.244) differ from linear (0.180);
   plywood E = 8 GPa is on the stiff side; `control()` in the presentation script never aborts;
   8 µm "fibre diameter" is a fit constant, not a fibre size (entering 4 µm would double reflection).

## 4. What survives, what does not

**Robust in every model and input set tested**
- Light, low-resistivity wool facing the room; never the dense layer at the fabric.
- Deeper wool is better (175 / 225 / 275 mm: 0.290 / 0.230 / 0.199 reflected 50–300 Hz).
- The useful specification for the main layer is low airflow resistivity (about 8–12 kPa·s/m²), not a density
  label. 40 kg/m³ costs 0.005–0.038 against 30 at 50–300 Hz depending on the frame model, and is *better*
  at 50–100 Hz in the elastic runs. 40 kg/m³ is a defensible choice.
- The presented wall is close to the best that 40 and 160 kg/m³ wool allow.

**Not established**
- That the dense cap improves absorption. Its 50–300 Hz gain (0.021–0.029 rigid) falls to about 0.01 with a
  moving frame and vanishes with stiffer wool; it costs 20–50 Hz. Its case is isolation (about 1.5–4.6 dB at
  125 Hz over plain wool), which open doorways would largely cancel (earlier project finding, not recomputed).
- 160 vs 100 kg/m³ cap: ≤ 0.01 on reflection; TL advantage 2.4–2.8 dB rigid, 0.4–0.9 dB with free wool.
- Any low-frequency TL figure, and any absolute reflection figure below about 200 Hz at this depth.
- Validation: against nine ISO 354 tests the model fits 25 mm slabs within 0.05 rms and 100 mm slabs within
  0.15–0.23 rms (100–630 Hz) after a finite-patch correction; nothing validates it below 100 Hz, and no
  measurement of a fabric/wool/plywood wall was found.

## 5. Fabric: the one specification that changes

Fabric Rs is a trade, and the answer depends on which band counts (re-optimise audit and verifier,
about 2 million designs at 234 mm, confirmed off-grid by a continuous search):

| Fabric Rs (Pa·s/m), 0.3 kg/m² | 50–300 Hz | 300 Hz–1 kHz | 1–4 kHz |
|---|---|---|---|
| 300 | 0.269 | 0.089 | 0.049 |
| 400 | 0.260 | 0.090 | 0.064 |
| 900 (as presented) | 0.244 | 0.111 | 0.159 |

- Weighted equally across bands the optimum is **about 250–450, accept 200–600**; stable under σ ×0.5/×2 and
  with a limp frame.
- On the project's recorded objective alone (50–300 Hz), 900 is better than 400 by about 0.017, which is
  smaller than the wool-resistivity uncertainty.
- Areal mass and mounting are hidden second variables: at Rs 900, 0.1 / 0.3 / 0.9 kg/m² gives 0.053 / 0.111
  / 0.176 at 300 Hz–1 kHz, and 0.351 at 50–300 Hz if the cloth cannot move. A cloth pressed against wool
  may not behave as the free sheet the model assumes.
- Consequence for `sound-system/reports/61`: its 600–1,200 window is "reproduces the slide", not an optimum.
  The fabric target needs the owner's band weighting; see open decisions.

## 6. Open decisions for the owner

1. How much do 20–50 Hz and the range above 300 Hz count against 50–300 Hz? This sets the fabric target
   (≈ 250–450 vs ≈ 900) and whether to keep the cap.
2. Where did 6 mm plywood and 3 mm fabric come from, and is 9 mm still possible?
3. Supplier data: airflow resistivity (EN 29053 / ISO 9053, through the thickness) of the actual 40 and
   100/160 kg/m³ boards; how the batts are held; stud spacing.
4. Will the doorways be closed? If not, wall TL is largely irrelevant and the cap has little to justify it.

## 7. Recommended fixes (not applied; the audit was read-only)

- Make fabric Rs and areal mass explicit inputs; thickness as geometry only; print both on every chart.
- Add a limp/elastic frame option and show low-frequency results as a range; add uncertainty bands to plots.
- Commit the sweep script; fix `control()` to abort; energy-average band TL; add tests for the gaps.
- Restate to the agency: the bass isolation curve is not an expected performance; the fabric is unspecified.
- Cheapest way to settle the physics: a test panel, or an impedance-tube / flow-resistivity test of the wool
  and fabric.
