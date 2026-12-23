# Fabric skin: adversarial physics review (role: review-physics)

Date 2026-12-23. Desk calculation only; nothing was measured. I re-derived the numbers with my own code and did not import the calc study's scripts. I did not re-open any web source, so "supported by a source" below means "as the study reports it", not re-verified by me. No git, no other files touched.

Labels: **[C]** my calculation, **[I]** my inference. Verdicts: CONFIRMED / CORRECTED / UNSUPPORTED.

Files:
- `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/fabric-spec/review-physics/review_physics.py`
- `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/fabric-spec/review-physics/review_physics_output.txt`

## 1. Verdict in brief

- **The core numbers reproduce.** Insertion loss, facing deltas, unit conversions, the level-dependence arithmetic and the sub tables all match my independent code, mostly to the last printed digit.
- **Four corrections**, none of which loosens a limit:
  1. Calc's statement that off-axis loss through the cloth is higher is the wrong way round in this model.
  2. Calc's "0.10 absorption loss at Rs 600" is a sweep-grid artefact; I get 725-825.
  3. Products' "Lamina laminated 134" conflicts with the literature study's primary reading (unlaminated 134, laminated about 206).
  4. The two permeability thresholds for speaker cloth (calc: at least 2000 mm/s; literature: at least 750 mm/s) cannot both be used as written; each is right for a different fabric type.
- **Three limits are unsupported as written:** a minimum Rs of 50 for the wall facing, a ±15 % lot tolerance on Rs, and any permeability figure used as an acceptance test for speaker cloth.

## 2. Control reproduction [C]

Formulas: Zs = Rs ∥ jωm; IL = 20·log10|1 + Zs·cosθ/(2ρc)|, ρc = 413 Pa·s/m. Absorber: Miki equivalent fluid, bulk-reacting layers, facing impedance in series, Paris integration in 1° steps, 7 frequencies per third-octave band.

| Control | Calc study | Mine | Verdict |
|---|---|---|---|
| Rs → 0 | 0.000 dB | 0.000 | CONFIRMED |
| Impervious 0.3 kg/m², 100 Hz / 1 kHz / 10 kHz | 0.221 / 7.930 / 27.175 | 0.220 / 7.929 / 27.175 | CONFIRMED |
| Clamped, Rs 100 | 0.99 | 0.993 | CONFIRMED |
| Zero-Rs facing; 2 × 50 mm vs 100 mm | 2e-16 | 0.0 | CONFIRMED |
| Port speed, no cloth, 30 / 34 Hz | 16.7 / 19.0 m/s | 16.7 / 19.0 | CONFIRMED |
| Port reactance per area at 34 Hz | 256 Pa·s/m | 256 | CONFIRMED |

## 3. Insertion loss versus Rs and mass [C]

- **Calc table (300 g/m², 7 Rs × 8 frequencies):** all 56 cells and the clamped column match. CONFIRMED.
- **Literature table (250 g/m²):** all cells at 30, 100 and 400 Hz match. CONFIRMED. The "1 kHz and above" column is the high-frequency limit, not the 1 kHz value: at 1 kHz I get 3.28 dB for Rs 400 (table 3.4) and 5.76 dB for Rs 1000 (table 6.9). Minor labelling point; it does not matter at Rs ≤ 200.
- **Mass table at 100 Hz and f_t = Rs/(2πm):** all 12 cells and 27 / 53 / 212 Hz match. CONFIRMED.
- **Rs for a loss ceiling:** 24.1 / 48.9 / 100.8 / 213.9 / 340.8 Pa·s/m for 0.25 / 0.5 / 1 / 2 / 3 dB. CONFIRMED (all three reports).
- **Products "IL max" column:** 8 rows spot-checked (11 → 0.11 … 2241 → 11.39 dB), all match. CONFIRMED.
- **Reflection ripple:** +0.25/−0.26, +0.48/−0.51, +0.89/−0.99, +1.55/−1.88 dB at Rs 25 / 50 / 100 / 200. CONFIRMED.
- **"95 % transparency" → about 240 Pa·s/m:** I get 238. Arithmetic CONFIRMED; the reading of the 95 % figure remains the calc study's assumption.
- **Off-axis loss (calc, Limits): CORRECTED.** The pressure drop is Rs times the normal velocity, so the loss is 20·log10(1 + Rs·cosθ/2ρc) and falls off-axis: Rs 100 gives 0.99 / 0.87 / 0.51 dB at 0° / 30° / 60°. On-axis is the worst case in this model. Yarn shadowing at high frequency is not in the model [I].

## 4. Absorber facing versus Rs [C]

- **Literature table (100 mm, 10 kPa·s/m², normal, 250 g/m²):** all 25 cells match. CONFIRMED.
- **Calc table (100 mm, 20 kPa·s/m², diffuse):** bare row and all five Rs rows match to ±0.01. CONFIRMED.
- **Project wall:** calc's bare row (0.48 at 50 Hz … 0.97 at 8 kHz) and deltas reproduce only with the 160 kg/m³ cap against the plywood and the 30 kg/m³ wool facing the room. CONFIRMED on that reading.
  - With the cap on the room side the bare wall is very different (0.31 at 50 Hz, 0.53 at 250 Hz, 0.93 at 8 kHz) and the facing gives almost no bass gain (+0.01 at Rs 200).
  - The treble-loss thresholds are the same either way, so the fabric limits do not depend on it. The layer order should still be confirmed by whoever owns the wall file.

Largest Rs before any third-octave band loses more than the stated amount (my sweep, 25 Pa·s/m steps):

| Case | Diffuse 0.02 | Diffuse 0.05 | Diffuse 0.10 | Normal 0.02 | Normal 0.05 | Normal 0.10 |
|---|---|---|---|---|---|---|
| 50 mm, 10 kPa·s/m² | 325 | 500 | 725 | 75 | 175 | 300 |
| 100 mm, 10 | 300 | 475 | 725 | 50 | 150 | 325 |
| 100 mm, 20 | 325 | 500 | 750 | 75 | 200 | 350 |
| 150 mm, 40 | 350 | 525 | 775 | 75 | 200 | 350 |
| Project wall, cap at plywood | 300 | 475 | 725 | 100 | 200 | 350 |
| Project wall, cap room side | 350 | 550 | 825 | 100 | 200 | 375 |

- Calc's diffuse 0.02 and 0.05 columns and all normal-incidence columns: CONFIRMED within one sweep step (calc is 0-100 lower, i.e. conservative).
- **Calc's diffuse 0.10 column (600 everywhere): CORRECTED to 725-825.** The identical value in every row is the sweep grid, not physics.
- "No band loses more than 0.05 until Rs passes 400-500": CONFIRMED (475-550).
- "The file's 300 Pa·s/m costs about 0.02 diffuse and about 0.08 normal": CONFIRMED (0.012-0.018 and 0.074).
- Mass sensitivity: spread 0.016 at Rs 100 and 0.082 at Rs 400. CONFIRMED.

## 5. Level dependence [C]

- 130 dB peak = 63.2 Pa, u = 0.153 m/s; 136 dB = 0.306 m/s; 142 dB = 0.610 m/s. CONFIRMED (literature, products, calc).
- ΔR = (8/3π)·b·u_peak with b = 137: 5.6 / 17.8 / 35.5 / 70.9 Pa·s/m and +0.06 / 0.17 / 0.35 / 0.68 dB on a 50 Pa·s/m cloth. CONFIRMED.
- NASA mesh b ≈ 13 Pa·s²/m²: CONFIRMED (13.3). With that b the extra loss is 0.02 dB at 130 dB and 0.07 dB at 142 dB.
- Calc's 0.5-1.5 m/s at 0.3-0.1 m is 1/r scaling. At 1.5 m/s a spun-yarn cloth would add about 1.6 dB; that is an upper bound [C].
- The steady-flow b probably overstates the effect in the horn band: at 1 kHz and 0.15 m/s the air moves only about 24 µm, less than a pore [I]. No measurement exists in any report, so the level test stays in the specification.

## 6. Sub port and cone [C]

- Port table: Q column, peak speeds, pressure drops and losses at Rs 2-10 match. At Rs 25-100 my loss at 34 Hz is −2.53 / −4.41 / −6.98 dB against calc's −2.57 / −4.58 / −7.60. The 0.2-0.6 dB gap is unexplained (probably how the leak and port flows are summed). CONFIRMED in substance: Rs 10 costs 1.1 dB at tuning, Rs 50 over 4 dB.
- Cone table: all 20 cells match. CONFIRMED.
- Stroke ±89 mm at 30 Hz and dynamic pressure 168 Pa: CONFIRMED.
- The headline "≤ 50 gives ≤ 0.2 dB over the 21-inch cone" comes from the lumped model. The plane-wave model in the same report gives 0.40-0.48 dB at 50-100 Hz for the same cloth. Quote it as 0.2-0.5 dB [I].

## 7. Unit conversions [C]

| Claim | Check | Verdict |
|---|---|---|
| Pa·s/m = MKS rayl; mm/s = l/m²/s | Definitional | CONFIRMED |
| Rs = 1000·Δp / v(mm/s) | Rs 25-1000 table at 100 and 200 Pa matches in both reports | CONFIRMED |
| 1 cfm/ft² = 5.08 mm/s; 1 m/s = 196.85 cfm/ft² | 5.080 and 196.85 | CONFIRMED |
| cfm/ft² at 125 Pa: 984 / 492 / 246 / 123 / 62 / 25 | Same | CONFIRMED (the 125 Pa test pressure itself was not verified by anyone) |
| ASCEE constants 1.96×10⁵ and 4.2×10⁷ | 20 mm water = 196.1 Pa; both constants reproduce | CONFIRMED |
| 8000 l/min/m² = 133 mm/s → 750 Pa·s/m at 100 Pa | Same | CONFIRMED |
| Texaa 2096 / 6596 l/m²/s → 48 / 15 (100 Pa) or 95 / 30 (200 Pa) | 47.7 / 15.2 and 95.4 / 30.3 | CONFIRMED |
| 16.0 and 15.2 oz/lin yd at 66 in → 296 and 281 g/m² | Same | CONFIRMED |
| Pore Reynolds number about 90 | 89 | CONFIRMED |

## 8. Contradictions between the reports

- **Permeability threshold for speaker cloth.** Calc says at least 2000 mm/s at 100 Pa (linear conversion of Rs 50). Literature says at least 750 mm/s (empirical, spun-yarn wovens). I solved Δp = a·u + b·u² for the flow at 100 Pa [C]:

| True low-speed Rs | Monofilament mesh (b = 13) | Spun-yarn woven (b = 137) | Linear conversion |
|---|---|---|---|
| 25 | 1974 mm/s | 768 | 4000 |
| 50 | 1452 | 691 | 2000 |
| 100 | 896 | 564 | 1000 |
| 200 | 485 | 394 | 500 |

  - Calc's 2000 mm/s would reject every fabric in this table that actually meets Rs ≤ 50.
  - Literature's 750 mm/s would pass a monofilament mesh of about 125 Pa·s/m (about 1.2 dB).
  - The only rigorous statement is one-sided: a reading of v mm/s at 100 Pa guarantees Rs ≤ 10⁵/v. So 750 mm/s guarantees ≤ 133, 1000 guarantees ≤ 100, 2000 guarantees ≤ 50.
- **Which Rs is acoustically right.** Calc calls the permeability error "safe side"; literature reports one paper where permeability-derived Rs predicted absorption better than ISO 9053. Not resolved by any report. I side with calc on the physics [I], but it means the speaker cloth must be accepted on a direct insertion-loss test, not on either number.
- **Literature's "3.3×" ratio.** That is against the ISO 9053 values. Against the same study's own fitted low-speed term (median a = 82, b = 137) the ratio at 100 Pa is 2.0 [C]. This suggests the ISO 9053 values in that dataset read low, as the paper itself warns below 50 Pa·s/m [I].
- **Lamina laminated.** Products 134 [S] against literature about 206 with 134 for the unlaminated cloth [P as reported]. CORRECTED to the literature reading.
- **Wall facing accept band.** Literature: accept ≤ 200, reject > 400. Calc: optimum 50-200, accept 300-400. They differ because literature used normal incidence and calc diffuse. Both are right for their incidence; see sign-off.

## 9. Recommended limits, one by one

| Limit as recommended | Verdict | Note |
|---|---|---|
| Horn and 12-inch cover: Rs ≤ 25 optimum, ≤ 50 accept, > 100 reject | CONFIRMED [C] | 0.26 / 0.51 / 0.99 dB |
| 21-inch cone cover: ≤ 50 optimum, ≤ 100 accept, > 200 reject | CONFIRMED [C] | 0.2-0.5 dB and 0.4-1.0 dB depending on model |
| No cloth over the sub port; ≤ 2-5 if unavoidable; ≥ 10 reject | CONFIRMED [C] | Linear model, optimistic |
| Wall facing reject > 400 | CONFIRMED [C] | Diffuse loss about 0.03, normal about 0.11 |
| Wall facing accept ≤ 200 (literature) / ≤ 300-400 (calc) | CONFIRMED each for its incidence | I sign ≤ 300 |
| Wall facing minimum Rs 50 ("optimum 50-200") | UNSUPPORTED as a limit | Bass gain is +0.01 to +0.04 at best and about zero if the dense cap faces the room; no minimum is needed |
| One fabric for both: 25-50 | CORRECTED to ≤ 50 | No lower bound is needed |
| ISO 9237 ≥ 2000 mm/s at 100 Pa for speaker cloth (calc) | CORRECTED | Sufficient but rejects compliant fabrics |
| ISO 9237 ≥ 750 mm/s at 100 Pa, ≥ 1100 at 200 Pa for speaker cloth (literature) | CORRECTED | Necessary screen only; guarantees only ≤ 133 Pa·s/m |
| ISO 9237 ≥ 400 mm/s at 100 Pa for walls (literature) | CONFIRMED [C] | Guarantees Rs ≤ 250 |
| ISO 9237 ≥ 250-330 mm/s at 100 Pa for walls (calc) | CONFIRMED [C] | Guarantees Rs ≤ 300-400 |
| Insertion loss ≤ 0.5 dB 100 Hz-10 kHz, ≤ 1.0 dB to 18 kHz | CONFIRMED as consistent with Rs ≤ 49 | The 1 dB audibility figure is a vendor or search-summary claim |
| Level linearity: change ≤ 0.5 dB between 100 and 130 dB at the cloth | CONFIRMED as achievable | Estimate is 0.17 dB (spun) or 0.02 dB (mesh); no measured data |
| Open area about 30 % or more | UNSUPPORTED as a limit | Guide only, monofilament only; the mesh table shows 18-20 % giving 45-75 rayl |
| Lot tolerance ±15 % on Rs | UNSUPPORTED | Equal to the method's reproducibility, and ISO 9053 is imprecise below 50 Pa·s/m; not verifiable |
| Unbacked, uncoated, unlaminated | CONFIRMED by cited data | Lamination raised 134 to about 206 |
| Mass 100-400 g/m² not acoustically controlling | CONFIRMED [C] | Under 0.02 absorption at Rs 100 |
| Fibre, width, Martindale, lightfastness, rubbing, fire, RH stability | Not physics; not checked | Rest on the products study's datasheet readings |

## 10. Parameter ranges I would sign off

| Parameter | Speaker fronts (horn, 12-inch, 21-inch cone) | Wall absorber facing |
|---|---|---|
| Specific airflow resistance, ISO 9053-1 at 0.5 mm/s | Optimum ≤ 25; accept ≤ 50; reject > 100 Pa·s/m | Optimum ≤ 200; accept ≤ 300; reject > 400 Pa·s/m; no minimum |
| Air permeability, ISO 9237 at 100 Pa (screen only) | ≥ 750 mm/s to be considered; ≥ 2000 mm/s passes without further Rs proof | ≥ 400 mm/s (≥ 79 cfm/ft² at 100 Pa equivalent) |
| Acceptance test | Insertion loss on a tensioned sample: ≤ 0.5 dB 100 Hz-10 kHz, ≤ 1.0 dB to 18 kHz, on-axis | ISO 9053-1 report is enough |
| Level linearity | Insertion loss change ≤ 0.5 dB from 100 to 130 dB peak at the cloth | Not needed |
| Lot consistency | Insertion loss within ±0.2 dB of the approved sample | Rs under the 300 ceiling for every lot; no percentage tolerance |
| Construction | Unbacked, uncoated, unlaminated; monofilament or filament polyester preferred | Unbacked, uncoated, unlaminated |
| Areal mass | 100-350 g/m²; no acoustic limit | 150-350 g/m²; no acoustic limit |
| Sub port | No cloth; open grille or mesh ≤ 5 Pa·s/m if a cover is required | — |

One fabric for both uses: Rs ≤ 50 Pa·s/m by ISO 9053-1, proven by the insertion-loss test.

## 11. Limits of this review

- Same model family as the calc study (linear, plane wave, infinite sheet), so agreement confirms the arithmetic, not the physics against measurement. No report has a measured insertion loss paired with a measured Rs.
- I did not run a Johnson-Champoux-Allard model; calc's "JCA agrees within 0.02" is unchecked.
- Flow resistivities of the project wall (9.0 and 117 kPa·s/m²) were taken from the calc report, not re-derived.
- The 0.2-0.6 dB port-table gap at Rs 25-100 is unexplained.
- The nonlinear coefficients (b = 137 and 13) are the literature study's; I only reused them.