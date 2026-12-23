# Fabric skin: physics by calculation (role: calc)

Author: Claude Fable 5.2, 2026-12-23. Desk calculation only; nothing was measured. No git was used and no existing file was touched.

Labels: **[P]** read on a primary page I opened, **[S]** search summary only, **[C]** my calculation, **[I]** inference, **[R]** read in this repo.

## Headline numbers

| Use | Optimum Rs (Pa·s/m) | Acceptable | Reject | Basis |
|---|---|---|---|---|
| Over horn and 12-inch fronts | ≤ 25 (≤ 0.26 dB) | ≤ 50 (≤ 0.51 dB) | > 100 (> 1 dB) | [C] |
| Over the 21-inch cone | ≤ 50 (≤ 0.2 dB) | ≤ 100 (≤ 0.4 dB) | > 200 | [C] |
| Over a sub port | no cloth at all | ≤ 2–5, i.e. open mesh or grille | ≥ 10 (≥ 1.1 dB lost at tuning) | [C] |
| Wall absorber facing | 50–200 | up to 300–400 | > 400 | [C] |
| One fabric for walls and speaker fronts | 25–50 | — | — | [I] |

- **Speaker covers:** the loss limit is Rs ≤ 49 Pa·s/m for 0.5 dB and ≤ 101 Pa·s/m for 1 dB.
- **Ports:** cloth across the sub port is the one place the fabric does real damage; 50 Pa·s/m costs 4.6 dB at the 34 Hz tuning.
- **Walls:** the facing is forgiving. In a diffuse field no third-octave band loses more than 0.05 until Rs passes 400–500 Pa·s/m.
- **Areal mass:** 100–400 g/m² barely matters at Rs ≤ 100 (under 0.02 in absorption coefficient, under 0.3 dB on a speaker below 100 Hz).

## (A) Loudspeaker cover

**Model [C].** Limp porous sheet, Zs = Rs ∥ jωm, plane wave at normal incidence, air both sides. IL = 20·log10|1 + Zs/(2ρc)|, with ρc = 413 Pa·s/m.

**Controls [C].**
- Rs → 0 gives 0.000 dB.
- Impervious sheet, 0.3 kg/m²: 0.221 / 7.930 / 27.175 dB at 100 Hz / 1 kHz / 10 kHz, identical to the mass law 20·log|1 + jωm/2ρc|.
- Clamped cloth (m → ∞) gives 20·log(1 + Rs/2ρc) at every frequency, matching to three decimals.
- **Published data point: not found.** Two searches returned no measured insertion loss paired with a measured flow resistance.

**Insertion loss, dB, m = 300 g/m² [C]**

| Rs | 20 Hz | 50 | 100 | 200 | 500 | 1k | 5k | 20k | clamped limit |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |
| 25 | 0.18 | 0.24 | 0.25 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 |
| 50 | 0.19 | 0.40 | 0.48 | 0.50 | 0.51 | 0.51 | 0.51 | 0.51 | 0.51 |
| 100 | 0.14 | 0.50 | 0.79 | 0.93 | 0.98 | 0.99 | 0.99 | 0.99 | 0.99 |
| 200 | 0.08 | 0.41 | 0.99 | 1.53 | 1.82 | 1.87 | 1.88 | 1.88 | 1.88 |
| 400 | 0.05 | 0.27 | 0.86 | 1.95 | 3.05 | 3.33 | 3.43 | 3.43 | 3.43 |
| 1000 | 0.02 | 0.15 | 0.54 | 1.71 | 4.52 | 6.06 | 6.85 | 6.89 | 6.89 |

**Effect of mass [C].** Mass only sets where the cloth stops riding with the air, f_t = Rs/(2πm). Lighter cloth loses less in the bass.

| Rs | Loss at 100 Hz, 100 g/m² | 200 g | 300 g | 400 g | f_t at 300 g |
|---|---|---|---|---|---|
| 50 | 0.32 | 0.44 | 0.48 | 0.49 | 27 Hz |
| 100 | 0.30 | 0.63 | 0.79 | 0.87 | 53 Hz |
| 400 | 0.12 | 0.45 | 0.86 | 1.27 | 212 Hz |

A cloth stretched tight on a frame is restrained, so the clamped limit is the safe design figure at all frequencies [I].

**Rs for a given maximum loss [C]**, Rs = 2ρc·(10^(L/20) − 1):

| Max loss | 0.25 dB | 0.5 dB | 1 dB | 2 dB | 3 dB |
|---|---|---|---|---|---|
| Rs ≤ (Pa·s/m) | 24 | 49 | 101 | 214 | 341 |

**Reflection back into the speaker [C].** |R| = Rs/(2ρc + Rs). If all of it returns from a rigid baffle, the worst-case ripple is ±0.25 dB at Rs 25, ±0.5 dB at 50, +0.9/−1.0 dB at 100, and +1.6/−1.9 dB at 200.

**Horn level [C].** 130 dB peak at 1 m is 63 Pa, so particle velocity is 0.15 m/s peak at 1 m. Scaled 1/r, that is about 0.5–1.5 m/s at 0.3–0.1 m from the mouth, an upper bound. Fabric flow is not linear at those speeds, so the real loss at full level will be somewhat higher than the small-signal figure. I cannot put a number on it without a fabric's pressure-versus-flow curve [I].

### Sub port and cone

**Model [C].** Lumped vented box in the same form as `sound-system/scripts/vent.py`: 21SW152-4, 300 L, 34 Hz, port area 0.1156 m², loss Q 10, 90 V. Cloth is treated as clamped with linear Rs.

**Control [C]/[R].** With no cloth the model gives 16.7 m/s peak port speed at 30 Hz and 19.0 m/s at 34 Hz. The project record is 17.0–17.7 m/s at a true 90 V (report 51), so this simpler model is within about 10 %.

**Cloth across the port mouth [C]**

| Rs | Port Q from cloth | 28 Hz | 30 Hz | 34 Hz | 40 Hz | 50 Hz | Peak speed at 30 Hz | Pressure drop |
|---|---|---|---|---|---|---|---|---|
| 2 | 128 | −0.13 | −0.18 | −0.23 | −0.08 | −0.01 | 16.4 m/s | 33 Pa |
| 5 | 51 | −0.33 | −0.45 | −0.57 | −0.20 | −0.04 | 15.9 | 80 Pa |
| 10 | 26 | −0.65 | −0.88 | −1.11 | −0.40 | −0.08 | 15.1 | 151 Pa |
| 25 | 10 | −1.57 | −2.07 | −2.57 | −1.06 | −0.23 | 13.2 | 330 Pa |
| 50 | 5.1 | −2.96 | −3.77 | −4.58 | −2.21 | −0.55 | 10.9 | 543 Pa |
| 100 | 2.6 | −5.28 | −6.45 | −7.60 | −4.42 | −1.43 | 8.0 | 797 Pa |

- The port's mass reactance per unit area at tuning is only 256 Pa·s/m, so any ordinary cloth is a large series loss.
- The port air stroke is ±89 mm at 30 Hz, so the cloth cannot ride with it; clamped is the right limit.
- The dynamic pressure at 16.7 m/s is 169 Pa. A quadratic loss of several times that adds on top and is not modelled, so the table is optimistic [I].
- 330–800 Pa of alternating pressure on the cloth (34–80 kgf/m²) will also flap it against the frame [I].

**Cloth in front of the cone [C]** (clamped, area equal to the cone area, the worst case)

| Rs | 28 Hz | 34 Hz | 50 Hz | 100 Hz |
|---|---|---|---|---|
| 25 | −0.09 | −0.04 | −0.11 | −0.08 |
| 50 | −0.18 | −0.08 | −0.21 | −0.17 |
| 100 | −0.36 | −0.15 | −0.42 | −0.33 |
| 200 | −0.70 | −0.30 | −0.81 | −0.65 |
| 400 | −1.35 | −0.59 | −1.56 | −1.27 |

If the cloth spans the whole cabinet front (about 4× the cone area), divide Rs by 4 before reading the table.

## (B) Absorber facing

**Model [C].** Miki (1990) equivalent fluid, bulk-reacting transfer matrix, facing Zs in series at the surface. Normal incidence, and diffuse field by Paris integration over 0–90°. Third-octave bands 50 Hz–8 kHz, seven frequencies per band. Johnson-Champoux-Allard with the project's parameter rules was run as a second model on the project wall.

**Controls.**
- [C] A zero-resistance facing changes nothing (2e-16); two 50 mm layers equal one 100 mm layer (2e-16).
- [C]/[R] My Miki and JCA impedance and wavenumber match the project's own `soundroom/porous.py` to better than 0.1 %.
- [P] Manufacturer data, ASTM C423, read from the two datasheets: this control only partly reproduces.

| Bare stone wool | 125 | 250 | 500 | 1k | 2k | 4k |
|---|---|---|---|---|---|---|
| 96 kg/m³, 50.8 mm, measured [P] | 0.28 | 0.75 | 1.11 | 1.08 | 1.05 | 1.07 |
| Miki diffuse [C] | 0.25 | 0.50 | 0.73 | 0.85 | 0.89 | 0.93 |
| JCA diffuse [C] | 0.27 | 0.53 | 0.73 | 0.83 | 0.89 | 0.93 |
| 96 kg/m³, 76.2 mm, measured [P] | 0.85 | 0.96 | 1.05 | 1.01 | 1.04 | 0.98 |
| Miki diffuse [C] | 0.41 | 0.61 | 0.74 | 0.83 | 0.89 | 0.93 |
| 128 kg/m³, 50.8 mm, measured [P] | 0.43 | 0.78 | 0.90 | 0.97 | 0.97 | 1.00 |
| Miki diffuse [C] | 0.29 | 0.49 | 0.67 | 0.78 | 0.86 | 0.91 |
| 128 kg/m³, 76.2 mm, measured [P] | 0.75 | 0.82 | 0.89 | 0.94 | 1.00 | 1.00 |
| Miki diffuse [C] | 0.38 | 0.53 | 0.66 | 0.77 | 0.86 | 0.91 |

The model matches the 50 mm, 125 Hz value and the shape, but sits 0.1–0.45 below the reverberation-room figures elsewhere. Those figures exceed 1.0, which an infinite-area model cannot produce; finite-sample edge effects are the usual explanation [I]. Flow resistivity here is the repo's density-based estimate (53.6 and 83.1 kPa·s/m², ±50 % [R]). Treat absolute absorption as unvalidated; the facing results below are differences against the same model. The 101.6 mm row is in `results.txt`.

**Project wall [R].** `room-acoustics/data/walls/30x200|160x25 winner.json`: 200 mm of 30 kg/m³ (9.0 kPa·s/m²), a 25 mm cap of 160 kg/m³ (117 kPa·s/m²), 9 mm plywood, no air gap. I treated the plywood as a 5.4 kg/m² limp plate with air behind. The file's own fabric is 300 Pa·s/m at 0.3 kg/m². A 40 kg/m³ variant from the 2026-12-06 decision was also run.

**Change in diffuse-field absorption versus no facing, m = 300 g/m² [C]**

100 mm, 20 kPa·s/m², rigid backing:

| Rs | 50 | 63 | 80 | 100 | 125 | 160 | 200 | 250 | 315 | 500 | 1k | 2k | 4k | 8k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bare α | 0.15 | 0.21 | 0.28 | 0.37 | 0.46 | 0.57 | 0.66 | 0.74 | 0.81 | 0.88 | 0.91 | 0.94 | 0.95 | 0.96 |
| 50 | +0.01 | +0.01 | +0.02 | +0.02 | +0.02 | +0.02 | +0.02 | +0.01 | +0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 100 | +0.01 | +0.02 | +0.03 | +0.03 | +0.04 | +0.04 | +0.04 | +0.03 | +0.02 | +0.01 | 0.00 | 0.00 | 0.00 | 0.00 |
| 200 | +0.01 | +0.02 | +0.04 | +0.05 | +0.07 | +0.08 | +0.07 | +0.06 | +0.04 | +0.01 | 0.00 | 0.00 | 0.00 | 0.00 |
| 400 | +0.01 | +0.02 | +0.04 | +0.06 | +0.09 | +0.12 | +0.12 | +0.10 | +0.07 | +0.01 | −0.02 | −0.02 | −0.03 | −0.03 |
| 1000 | +0.01 | +0.02 | +0.03 | +0.06 | +0.10 | +0.14 | +0.16 | +0.16 | +0.11 | 0.00 | −0.09 | −0.12 | −0.14 | −0.15 |

Project wall (Miki):

| Rs | 50 | 63 | 80 | 100 | 125 | 160 | 200 | 250 | 315 | 500 | 1k | 2k | 4k | 8k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bare α | 0.48 | 0.53 | 0.59 | 0.66 | 0.74 | 0.82 | 0.87 | 0.89 | 0.91 | 0.92 | 0.94 | 0.95 | 0.96 | 0.97 |
| 50 | +0.01 | +0.01 | +0.02 | +0.02 | +0.02 | +0.01 | +0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 100 | +0.02 | +0.03 | +0.03 | +0.04 | +0.03 | +0.02 | +0.01 | +0.01 | 0.00 | 0.00 | +0.01 | +0.01 | 0.00 | 0.00 |
| 200 | +0.03 | +0.04 | +0.05 | +0.06 | +0.06 | +0.05 | +0.03 | +0.02 | +0.01 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 400 | +0.03 | +0.04 | +0.06 | +0.08 | +0.09 | +0.08 | +0.05 | +0.03 | +0.01 | 0.00 | −0.02 | −0.03 | −0.03 | −0.03 |
| 1000 | +0.03 | +0.04 | +0.06 | +0.09 | +0.11 | +0.10 | +0.07 | +0.04 | +0.01 | −0.04 | −0.11 | −0.13 | −0.15 | −0.15 |

JCA on the project wall agrees within 0.02 in every band. All nine grid cases, both incidences, are in `results.txt`.

**Largest Rs before any third-octave band loses more than the stated amount [C]** (fine sweep, 300 g/m²)

| Case | Diffuse 0.02 | Diffuse 0.05 | Diffuse 0.10 | Normal 0.02 | Normal 0.05 | Normal 0.10 |
|---|---|---|---|---|---|---|
| 50 mm, 10 kPa·s/m² | 250 | 400 | 600 | 50 | 125 | 250 |
| 50 mm, 20 | 250 | 400 | 600 | 50 | 150 | 300 |
| 50 mm, 40 | 350 | 500 | 600 | 75 | 200 | 350 |
| 100 mm, 10 | 300 | 400 | 600 | 50 | 150 | 300 |
| 100 mm, 20 | 300 | 500 | 600 | 75 | 200 | 350 |
| 100 mm, 40 | 350 | 500 | 600 | 75 | 200 | 350 |
| 150 mm, 10 | 300 | 400 | 600 | 75 | 200 | 350 |
| 150 mm, 20 | 300 | 500 | 600 | 75 | 200 | 350 |
| 150 mm, 40 | 350 | 500 | 600 | 75 | 200 | 350 |
| Project wall (Miki) | 300 | 400 | 600 | 100 | 200 | 350 |
| Project wall (JCA) | 250 | 400 | 600 | 100 | 200 | 350 |
| Project wall, 40 kg/m³ variant | 300 | 500 | 600 | 75 | 200 | 350 |

The sweep steps are 25–100 Pa·s/m, so each threshold is the last step that passed.

**Where it helps and where it hurts [C].**
- **Bass gain** grows with Rs and is largest on thin, light wool: at Rs 200 the best band gains +0.15 (50 mm, 10 kPa·s/m², at 500 Hz), +0.08 (100 mm, 20 kPa·s/m², at 160 Hz) and +0.06 (project wall, at 125 Hz).
- **On the project wall the gain is small**: mean change over 50–250 Hz is +0.012 at Rs 50, +0.025 at 100, +0.042 at 200, +0.058 at 400.
- **Treble loss** starts between 200 and 400 in a diffuse field: mean change over 2–8 kHz is 0.00 at 200, −0.03 at 400, −0.14 at 1000.
- **Normal incidence is stricter**: about −0.02 at Rs 100, −0.05 at 200, −0.11 at 400, −0.30 at 1000 above 1 kHz. This matters for sound hitting the wall head-on, such as the horn's first reflection.
- **The file's 300 Pa·s/m assumption** costs at most about 0.02 diffuse (interpolated between 200 and 400) and roughly 0.08 at normal incidence in the treble.

**Mass sensitivity [C]** (diffuse). At Rs 100 the spread across 100–400 g/m² and clamped is under 0.02 in every band. At Rs 400 it reaches about 0.08 at 100–125 Hz; heavier cloth gives more bass gain. Mass is not a controlling parameter at the recommended Rs.

## (C) Converting Rs to air permeability

**Formulas [C]**, assuming linear flow v = Δp/Rs:
- ISO 9237: mm/s = 1000·Δp/Rs, and 1 mm/s = 1 l/m²/s.
- ASTM D737 at 125 Pa: cfm/ft² = (125/Rs) × 196.85.

| Rs (Pa·s/m) | Rs/ρc | ISO 9237 at 100 Pa (mm/s = l/m²/s) | at 200 Pa | ASTM D737 at 125 Pa (cfm/ft²) | Speaker loss (dB) |
|---|---|---|---|---|---|
| 10 | 0.02 | 10 000 | 20 000 | 2 461 | 0.10 |
| 25 | 0.06 | 4 000 | 8 000 | 984 | 0.26 |
| 50 | 0.12 | 2 000 | 4 000 | 492 | 0.51 |
| 100 | 0.24 | 1 000 | 2 000 | 246 | 0.99 |
| 200 | 0.48 | 500 | 1 000 | 123 | 1.88 |
| 300 | 0.73 | 333 | 667 | 82 | 2.69 |
| 400 | 0.97 | 250 | 500 | 62 | 3.43 |
| 1000 | 2.42 | 100 | 200 | 25 | 6.89 |

So, as supplier language: speaker fronts need at least 2 000 mm/s at 100 Pa (about 490 cfm/ft²), preferably 4 000 mm/s (about 980 cfm/ft²). Walls need at least 250–330 mm/s at 100 Pa (about 60–80 cfm/ft²), and 500–2 000 mm/s is the optimum band.

**Caveats.**
- [C]/[I] The textile test runs at far higher air speed than sound does. For Rs 50 the test flow at 100 Pa is 2 m/s through the face, a pore Reynolds number near 90 for an assumed 0.2 mm pore and 30 % open area, well outside linear flow. Extra pressure loss at speed makes a fabric look more resistive in the textile test than it is acoustically.
- [I] The error is therefore on the safe side for a maximum-Rs limit: a fabric that meets the permeability minimum has an acoustic Rs at or below the target. It can wrongly reject a good fabric, and it is not safe for setting a minimum Rs.
- [P] A conversion page I opened (acme.ascee.nl) uses the constant 1.96 × 10⁵ for l/m²/s at 20 mm water gauge, which equals my Δp/v at 196 Pa. It warns the laminar assumption fails for very open materials and says not to use it above 2 000 l/m²/s. The fetched summary wrote the formula inverted, so I rely only on the constant and the stated limits.
- [I] The definitive figure is specific airflow resistance by ISO 9053-1 or ASTM C522 at low air speed; ask for that and treat permeability as a screening number.

## Other sourced points

- [S] One fabric datasheet lists "acoustic transparency 95 %" and a sister fabric "0.95 in front of anechoic termination". If that means 1 − |R|², then [C] Rs = 2ρc·√0.05/(1 − √0.05) ≈ 240 Pa·s/m. [I] That is fine for walls and about 2 dB lossy over a horn. The reading of the 95 % figure is my assumption.
- [S] A loudspeaker patent says dust scrim is usually kept below about 100 Pa·s/m to stay transparent, consistent with the 1 dB limit above.
- [R] The repo already records "purpose-made acoustic fabrics typically 200–600 rayls" from a trade page; that range passes for walls and fails for speaker fronts.

## Limits

- Linear, small-signal throughout. No fabric nonlinearity at horn or port levels; the port table is optimistic.
- Plane wave on an infinite sheet. No frame, no tension or membrane resonance, no near-field of the horn mouth, no flapping.
- Speaker-cover loss is for normal incidence. At oblique angles the effective Rs rises as 1/cos θ, so off-axis loss is higher [I].
- Wall model is infinite area. Absolute absorption did not reproduce the manufacturer's reverberation-room data above 125 Hz; only facing differences are relied on.
- Flow resistivity of the project's wool is a density-based estimate, ±50 % [R]. The Miki model is outside its fitted range below about 100–400 Hz for these resistivities; JCA agreed within 0.02 on the project wall.
- Plywood is a limp plate with free air behind; bending and the real venue behind are ignored.
- The sub model is a simple lumped box, about 10 % off the project's recorded port speed.
- No published insertion-loss measurement was found to anchor part (A).

## Sources

- [P] ROCKWOOL Rockboard 60 technical data sheet, issued 04-2026: https://d-cdn.rockwool.com/syssiteassets/o2-rockwool/documentation/technical-data-sheets/commercial/rockboard-60-multi-purpose-board-insulation-techdata.pdf
- [P] ROCKWOOL Rockboard 80 technical data sheet, issued 01-01-18: https://www.rockwool.com/syssiteassets/o2-rockwool/commerce-assets/roofs/commercial-rockboard-80_tech-data-sheet.pdf
- [P] Conversion between air permeability and specific acoustic resistance: https://acme.ascee.nl/muz/analysis/output/conversion.html
- [S] FR701 data sheet (95 % transparency): https://mage.acousticalsolutions.com/media/productattach/a/s/as-guilford-of-maine-fr701-acoustic-fabric-data-sheet.pdf
- [S] Guilford of Maine acoustic brochure: https://samplecenter.guilfordofmaine.com/system/res/18/original/Guilford_of_Maine_Acoustic_brochure_5-16.pdf
- [S] Loudspeaker patent (scrim below about 100 Pa·s/m): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12652487
- [R] `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/room-acoustics/data/walls/30x200|160x25 winner.json`
- [R] `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/room-acoustics/data/materials.json`
- [R] `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/room-acoustics/docs/decisions.md`
- [R] `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/vent.py`
- [R] `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/reports/51-five-sided-port-design.md`

## Files

All in `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/fabric-spec/calc/`:
- `fabric_calc.py`
- `results.txt`
- `chart_data.json`
- `crosscheck_project_sim.py`
- `crosscheck_out.txt`