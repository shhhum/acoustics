# Fabric skin: literature findings for the specification template (role: literature)

Date: 2026-12-23. Labels: **[P]** read on a primary page/paper I opened, **[S]** search summary only (page not opened or blocked), **[C]** my calculation (formula given), **[I]** inference.

Files (new, nothing else touched, no git):
- `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/fabric-spec/literature/fabric_lit_calcs.py`
- `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/fabric-spec/literature/fabric_lit_calcs_output.txt`

## 0. Headline

- **The governing parameter is specific airflow resistance Rs (Pa·s/m = MKS rayl).** A thin cloth in free air costs about 20·log10(1 + Rs/826) dB at mid and high frequencies [C]. That is 0.5 dB at about 50 Pa·s/m, 1 dB at about 100, 2 dB at about 215 and 3 dB at about 340.
- **I found no published numeric limit for either use in a textbook or standard.** The Cox & D'Antonio, Bies & Hansen and Ingard passages and the BBC report could not be opened. The limits in section 6 are therefore my inferences from the calculations and the measured data below.
- **Air permeability (ISO 9237) does not convert linearly to Rs for open fabrics.** In the one dataset with both measurements (24 wovens), Δp/v at 100 Pa read a median 3.3 times the ISO 9053 value (range 1.5 to 4.6) [C from P].
- **Level dependence at the horn looks small but is not zero.** My estimate is about +0.2 dB at 130 dB peak and about +0.7 dB at 142 dB peak for a spun-yarn woven; monofilament mesh is roughly ten times more linear [C/I].
- **Independent insertion-loss curves for real cloths are thin.** I opened no primary dataset; what exists is in search summaries only.

## 1. Specific airflow resistance: what the sources say

| Item | Value | Source | Label |
|---|---|---|---|
| ISO 9053-1 method | Static airflow; result extrapolated to u = 0.5 mm/s; reproducibility about 15 % (round robin, open foams) | Müller-BBM report M104146/62 for Gabriel, https://gabrielfabrics.com/productmedia/tuvksyqa/focus-royal-airflow-resistance-en-iso-9053-1-200722.pdf | [P] |
| ISO 9053 accuracy at low Rs | "imprecise ... when it is lower than 50 Pa s/m" (low signal-to-noise) | Tang, Jeong & Yan, JASA 144(2) EL100 (2018), https://backend.orbit.dtu.dk/ws/files/152225525/1.5049708.pdf | [P] |
| ASTM C522 scope | 100 to 10,000 mks rayl | https://store.astm.org/c0522-03r22.html | [S] |
| Commercial acoustic cloths | About 5 to 4000 Pa·s/m available | US patent 12114144 | [S] |
| "Dust scrim" kept transparent | Typically below 100 Pa·s/m | US patent 12652487 | [S] |
| Absorber facings in patents (facing used as a tuned resistive layer, not a transparent one) | 200 to 1210 rayl; 80 to 3000 rayl; peak near 500 rayl | Patents listed in search | [S] |
| Optimum Rs of a whole porous absorber | 1 to 3 kPa·s/m | https://www.baunetzwissen.de/akustik/fachwissen/schallabsorption/optimaler-stroemungswiderstand-von-poroesen-schallabsorbern-147723 | [P] |
| Vendor blog thresholds | "below 1,000 rayl = transparent for panels"; "50 to 150 for speaker covers" | acousticfields.com and similar | [S], uncited and low quality |

Measured Rs of real fabrics:

| Fabric | Composition | Mass g/m² | Thickness mm | Rs Pa·s/m | Label |
|---|---|---|---|---|---|
| Gabriel Design Focus Royal | 100 % wool | 464 | 1.61 | 166 (157/170/171) | [P] |
| Gabriel Focus / Focus Melange | 100 % wool | 444 | 1.20 | 498 (475/518/501) | [P] |
| Gabriel Lamina, unlaminated | 58 % recycled PES / 42 % PES | 146 | 0.60 | 134 (127/132/142) | [P] |
| Gabriel Lamina, laminated | same plus backing | 314 | 2.01 | about 206 (208/210/200) | [P] |
| Gabriel Mica | not read | not read | not read | 348 | [S] |
| Trevira CS drapery (Carnegie/Munzert) | Trevira CS | 249 | not read | 386 | [S] |
| 24 cross-stitch wovens (Tang et al.) | not stated | 228 to 373 | not stated | 28.6 to 172 | [P] |

- Gabriel reports: https://gabrielfabrics.com/productmedia/nmqi4ajn/focus-airflow-resistance-130821.pdf and https://gabrielfabrics.com/productmedia/ocvd13gj/lamina-laminated-airflow-resistance-210722.pdf
- Design Focus Royal was flat with velocity over the tested range: 161 to 165 Pa·s/m from 4.9 to 13.7 mm/s [P].
- Typical upholstery-weight "acoustic" fabrics therefore sit at about 130 to 500 Pa·s/m. That is 1.3 to 4 dB of loss if used as a loudspeaker cover [C].

Precision monofilament polyester mesh (Saatifil Acoustex data sheet 2018, https://marianinc.com/wp-content/uploads/2024/09/SAATIFIL-ACOUSTEX-RANGE_6.pdf) [P]:

| Rs (MKS rayl) | Open area % | Thickness µm | Mass g/m² | Pore µm |
|---|---|---|---|---|
| 3 | 44 | 255 | 110 | 285 |
| 6 | 60 | 40 | 12 | not given |
| 8 | 34 | 120 | 77 | 147 |
| 10 | 50 | 52 | 19 | 78 |
| 20 | 38 | 62 | 32 | 68 |
| 32 | 31 | 48 | 25 | 38 |
| 45 | 18 | 108 | 68 | 51 |
| 75 | 20 | 52 | 33 | 25 |
| 90 | 14 | 125 | 86 | 41 |
| 160 | 15 | 58 | 45 | 21 |
| 260 | 13 | 60 | 48 | 18 |

- Open area alone does not fix Rs; pore size matters as much. The 3-rayl grade has 44 % open area with 285 µm pores, while the 10-rayl grade needs 50 % with 78 µm pores [I].
- Gore's comparison lists woven meshes at 45, 90, 105 and 240 rayl [S].

## 2. Converting air permeability to Rs

**Definition.** Rs = Δp / v, with v the face velocity in m/s. ISO 9237 reports v in mm/s, which is numerically the same as l/m²/s.
- Rs = 1000·Δp / Q(mm/s) [C; consistent with Tang Eq. 3–4, P].
- ASCEE gives the same relation as Rs = 1.96×10⁵ / q (q in l/m²/s at 20 mm water gauge, 196 Pa) and Rs = 4.2×10⁷ / q (q in ml/cm²/min at 70 mbar). Source: https://acme.ascee.nl/muz/analysis/output/conversion.html [P; I checked both constants, C].
- 1 cfm/ft² = 5.08 mm/s [C]. I did not open ASTM D737 to confirm its 125 Pa test pressure; it is taken from the task brief.

Linear equivalents [C]:

| Rs Pa·s/m | ISO 9237 at 100 Pa, mm/s | ISO 9237 at 200 Pa, mm/s | ASTM D737 at 125 Pa, cfm/ft² |
|---|---|---|---|
| 25 | 4000 | 8000 | 984 |
| 50 | 2000 | 4000 | 492 |
| 100 | 1000 | 2000 | 246 |
| 200 | 500 | 1000 | 123 |
| 400 | 250 | 500 | 62 |
| 1000 | 100 | 200 | 25 |

**Caveats.**
1. **The flow is not laminar at textile test pressures.** ASCEE says not to use the formulas above 2,000 l/m²/s at 20 mm water gauge or 12,000 ml/cm²/min at 70 mbar [P]. Tang et al. note their permeabilities (200 to 1400 mm/s) are far above the 0.5 mm/s linear limit and that Rs depends on velocity above it [P].
2. **Size of the error.** For the 24 fabrics, (Δp/Q) divided by the ISO 9053 Rs had a median of 2.6 at 50 Pa, 3.3 at 100 Pa and 4.2 at 200 Pa (overall range 1.2 to 6.3) [C from P]. Example: the most open fabric measured 28.6 Pa·s/m by ISO 9053 but reads 133 at 100 Pa and 180 at 200 Pa.
3. **Which number is acoustically right is unresolved.** Tang et al. found absorption was predicted better from permeability-derived Rs (R² above 0.91, slope near 1 at 100 to 150 Pa) than from ISO 9053 values (R² 0.85) [P]. They attribute this to ISO 9053 being inaccurate at low Rs. If the permeability-derived values are the effective ones, those "29 to 35 Pa·s/m" fabrics would cost about 1.2 to 1.8 dB, not 0.3 dB [C]. This is one paper on one fabric family, so treat it as an open conflict.
4. **Empirical mapping from the same dataset** [C from P]:
   - Fabrics with ISO 9053 Rs of 29 to 35 gave 750 to 890 mm/s at 100 Pa and 1110 to 1350 mm/s at 200 Pa.
   - Fabrics with Rs of 114 to 172 gave 400 to 555 mm/s at 100 Pa and 665 to 900 mm/s at 200 Pa.
5. **Mass and membrane behaviour.** Permeability says nothing about the fabric's mass or membrane behaviour [P, ASCEE]. Coated, laminated or film-backed cloths cannot be judged by it.

A two-term fit Δp = a·u + b·u² to each fabric gave a median a of 82 Pa·s/m (range 39 to 181) and b of 137 Pa·s²/m² (range 72 to 257) [C]. It rests on four pressure points per fabric with no repeats, so it is rough.

## 3. Published insertion loss of fabrics in front of loudspeakers

**Calculated.** For a thin limp sheet in free air at normal incidence, IL = 20·log10|1 + Zs/(2ρc)|, with Zs = Rs in parallel with jωm (Pieren's fabric impedance as given in Tang Eq. 5 [P]) and ρc = 413 [C]:

| Rs Pa·s/m | 30 Hz | 100 Hz | 400 Hz | 1 kHz and above |
|---|---|---|---|---|
| 25 | 0.20 | 0.25 | 0.26 | 0.26 |
| 50 | 0.25 | 0.47 | 0.51 | 0.51 |
| 100 | 0.20 | 0.73 | 0.97 | 0.99 |
| 200 | 0.12 | 0.82 | 1.74 | 1.88 |
| 400 | 0.07 | 0.65 | 2.69 | 3.4 |
| 1000 | 0.04 | 0.39 | 3.22 | 6.9 |

(250 g/m² cloth, values in dB.)

- The loss is broadband and flat above a few hundred hertz. At sub frequencies the cloth moves with the air and the loss falls away, so the 28 to 100 Hz subs are the least sensitive [C].
- The model omits scattering and comb filtering from yarn and frame geometry and the standing wave between cloth and baffle. Those add ripple at high frequency [I].

**Measured (none opened as a primary source):**

| Source | Finding | Label |
|---|---|---|
| Audioholics 2010 speaker comparison, https://audioholics.com/tower-speaker-reviews/2010-1k-faceoff/1k-faceoff-methodology (403) | One production grille cloth: about 2 dB loss at 6 to 7 kHz and above 10 kHz; about 1 dB on its frame | [S] |
| Cineak / Chesapeake Acoustics Research Institute report (connection failed twice) | Fabrics under 1 dB at 5 kHz; 1 dB barely audible, 3 dB perceptible, 6 dB very perceptible | [S] |
| Home Theater Forum hobby test (403) | Most fabrics no measurable change to 20 kHz; one dense thin fabric 4 to 5 dB deviations by 16 kHz | [S] |
| Fabric supplier figure quoted on diyAudio | 0.5 to 1 dB at 20 kHz depending on cloth | [S] |
| Vehicle grille patent | Nonwoven lowered level 1 to 2 dB over 3 to 20 kHz | [S] |
| Screen patent | Woven-knit screen about −0.96 dB average against −3.71 dB for perforated vinyl | [S] |
| Akustikstoff, https://www.akustikstoff.com/en/What-does-sound-transparent-actually-mean:_:2116.html | "typically well below 1 dB"; 1 dB as the audibility threshold; "most fabrics exceed 8,000 L/min·m²" with no test pressure given | [P], vendor claim, no curves |
| Guilford FR701 data sheet (403) | "Acoustic transparency 95 %"; brochure quotes NRC 0.95 for fabric in front of an anechoic termination | [S], the two figures conflict |

- Camira states only its method: ISO 10534-2 on 100 mm foam with and without fabric, no numbers [P]. https://camirafabrics.com/en/applications/acoustically-transparent-fabrics
- If Akustikstoff's 8,000 l/min/m² (133 mm/s) were measured at 100 Pa it would imply about 750 Pa·s/m, which contradicts "well below 1 dB". The pressure is unstated, so the figure is unusable as given [C].
- A Japanese patent describes the usual method: swept sine with and without the sample, difference in 1/3-octave bands to 16 kHz [S].
- **Not found:** an AES paper or BBC report with insertion loss against frequency for named cloths. AES e-lib 19738 returned 403 and I do not know its title.

## 4. Open area, weight, thickness, yarn and weave

- **Open area versus Rs.** In the monofilament mesh table, 30 to 60 % open area gives 6 to 32 rayl and 13 to 20 % gives 45 to 260 rayl [P]. A woven-wire liner patent cites 27 to 35 % open area for low mass reactance and low non-linearity [S].
- **Yarn type.** Smooth monofilament gives low, repeatable Rs for its open area [P, Saati]. The spun-yarn wovens in Tang reach only 29 to 172 Pa·s/m at 230 to 370 g/m² and show strong non-linearity [P/C]. Forum guidance that "fuzziness" hurts transmission is consistent with this [S].
- **Weight.** Fabrics measured at 146 to 464 g/m² span 134 to 498 Pa·s/m with no clean relation to weight [P]. Weight is therefore not a usable proxy for Rs; it matters for sag, durability and the low-frequency mass term only [I].
- **Thickness.** Laminating a foam or scrim backing raised Lamina from 134 to about 206 Pa·s/m and from 0.6 to 2.0 mm [P]. Avoid backed, laminated or coated versions for transparent use [I].
- **Woven versus knit.** I found no primary acoustic comparison. Knits stretch, so tension changes pore size and Rs; that supports testing at the installed stretch [I].
- **Vendor figure, uncited:** 30 to 55 g/m² and 75 to 85 % open area for speaker mesh [S].
- **Not found:** cover-factor limits in any standard or textbook.

## 5. Level dependence near the horn

- **Mechanism.** Above a few mm/s the pressure drop gains a velocity-squared term, so effective resistance rises with particle velocity. Ingard & Ising observed flow separation at orifices each cycle at high level (cited in an arXiv micro-perforate paper) [S].
- **Woven wire mesh is nearly linear.** NASA Langley measured three meshes of 150, 270 and 570 rayl from 0.03 to 2.0 m/s. The non-linearity factor Rf(2.0 m/s)/Rf(0.2 m/s) was 1.16, 1.13 and 1.11, against "typically greater than 2.0" for perforates [P]. Jones & Watson, https://ntrs.nasa.gov/api/citations/20110012672/downloads/20110012672.pdf
- That implies b of roughly 13 Pa·s²/m² for the 150-rayl mesh (150 × 0.16 / 1.8), about a tenth of the spun-yarn fabric value of 137 [C].
- **Particle velocity** for a plane wave, u = p/ρc [C]: 130 dB peak gives 0.15 m/s, 136 dB gives 0.31 m/s, 142 dB gives 0.61 m/s.
- **Estimated extra resistance** for a sine, ΔR = (8/3π)·b·u_peak with b = 137 [C; the use of a steady-flow b for oscillating flow is I]:

| Peak level at the cloth | ΔR Pa·s/m | Extra loss on a 50 Pa·s/m cloth |
|---|---|---|
| 120 dB | 6 | 0.06 dB |
| 130 dB | 18 | 0.17 dB |
| 136 dB | 36 | 0.35 dB |
| 142 dB | 71 | 0.68 dB |

- 130 dB peak at 1 m means more at a cloth close to the mouth. A spherical extrapolation (+6 dB per halving) overstates this for a large horn mouth [I].
- The effect is a level-dependent compression and distortion source. One diyAudio test reported raised third harmonic through thin polyester cloth [S].
- For the subs, velocity in front of a port is flow rather than plane-wave sound; a forum source warns against cloth over ports at high level [S]. Keep cloth off port mouths or use the most open mesh [I].
- **Not found:** a measured insertion-loss-against-level curve for any loudspeaker cloth.

## 6. Inputs for the template (all [I] unless marked)

| Parameter | Loudspeaker cover | Absorber facing over rockwool | Basis |
|---|---|---|---|
| Rs, ISO 9053-1 at 0.5 mm/s | Optimum 25 or less; accept up to 50; reject above 100 | Optimum 100 or less; accept up to 200; reject above 400 | Section 3 table; absorber table below |
| ISO 9237 at 100 Pa (20 cm²) | At least 750 mm/s, preferably above 1000 | At least 400 mm/s | Empirical mapping, section 2 item 4 |
| ISO 9237 at 200 Pa | At least 1100 mm/s | At least 650 mm/s | Same |
| Insertion loss, swept sine with and without, 1/3 octave | 0.5 dB or less 100 Hz to 10 kHz; 1.0 dB or less to 18 kHz | Not needed | 1 dB audibility figure [S/P vendor] |
| Level linearity | Insertion loss change 0.5 dB or less between 100 and 130 dB at the cloth | Not needed | Section 5 |
| Construction | Monofilament or filament polyester, open weave or mesh, no backing, coating or lamination | Unbacked; filament or spun acceptable | Section 4 |
| Open area | About 30 % or more as a guide; verify by Rs | No requirement | Saati table |
| Tolerance | Rs within ±15 % lot to lot (the method's own reproducibility) | Same | Müller-BBM [P] |

Absorber check: 100 mm rockwool at 10 kPa·s/m², rigid backing, normal incidence, Miki model, 250 g/m² facing [C]:

| Facing Rs | 125 Hz | 250 Hz | 1 kHz | 4 kHz | 8 kHz |
|---|---|---|---|---|---|
| none | 0.26 | 0.62 | 0.95 | 0.99 | 0.99 |
| 100 | 0.31 | 0.69 | 0.92 | 0.97 | 0.98 |
| 200 | 0.34 | 0.74 | 0.89 | 0.94 | 0.95 |
| 400 | 0.35 | 0.82 | 0.83 | 0.87 | 0.88 |
| 800 | 0.35 | 0.89 | 0.74 | 0.74 | 0.75 |

- A facing up to about 200 Pa·s/m costs 0.05 or less in high-frequency absorption and slightly helps at 125 to 250 Hz. Above 400 it trades high-frequency absorption away.
- The model is outside its validated range below about 100 Hz, and it is normal incidence only.

**Supplier request.** Ask for both an ISO 9053-1 report and an ISO 9237 value with the pressure and test area stated. Below about 50 Pa·s/m the ISO 9053 number is unreliable, so the loudspeaker-cover acceptance test should be a direct insertion-loss measurement on a tensioned sample.

## 7. Not found or not verified

- Cox & D'Antonio, Bies & Hansen and Ingard: no passage on facing or grille-cloth limits could be opened. Searches returned only tables of contents and second-hand citations.
- BBC RD 1981/8, "The effect of fabric coverings on the acoustic performance of modular absorbers": title confirmed in a forum list only [S]. The BBC sites could not be fetched.
- AES papers on grille cloth: none identified.
- Pieren 2012 was read only as quoted in Tang et al.; the Empa curtain poster returned 403.
- Blocked or failed pages: Guilford and Duvaltex data sheets, Audioholics, Home Theater Forum, ResearchGate, core.ac.uk, the Cineak report and innovasia.com (429).
- The non-linear coefficients come from one paper's 24 fabrics with four points each. The level-dependence figures in section 5 are order-of-magnitude estimates, not measurements.