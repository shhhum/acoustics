# External validation of the wall simulator against published data

2026-12-23. Written by Claude (audit subagent, key `external-validation`). Scripts: `scripts/reanalysis-2026-12-23/external-validation/01..05`. Logs and CSVs are in this folder.
Control reproduced: reflected 50-300 Hz 0.270, TL 125 Hz octave 22.5 dB.

## Result
- The light-front, thin-dense-back design survives. With three of four resistivity laws, 30x200 | 160x25 stays rank 1 of 4446 stacks (225 mm wool, ply 9, fabric Rs 300). With the fourth (an extrapolated university fit) it is rank 43, 0.025 behind the best.
- Absolute numbers are softer than the plots suggest: reflected 50-300 Hz of the presented wall 0.244, range 0.20-0.30; TL 63 Hz 16.3 dB, range about 11-21 dB (measured/catalogue laws only: 12-19).
- Below 100 Hz nothing here validates the model. No measured data for the complete wall was found.

## 1. Absorption, rigid backing (SRL 82289, ISO 354, nine samples)
Bias / rms over 100-630 Hz third octaves, predicted minus measured:

| | infinite wall | with finite-patch correction (Thomasson) |
|---|---|---|
| 25 mm slabs (3) | -0.12 to -0.13 / 0.15-0.17 | -0.01 to -0.02 / 0.03-0.05 |
| 100 mm slabs (5) | -0.30 to -0.36 / 0.34-0.40 | -0.11 to +0.09 / 0.15-0.23 |
| 180 mm roll, density not stated (30 assumed) | -0.25 / 0.31 | +0.24 / 0.41 |

The infinite-wall gap is mostly the test method (coefficients above 1), not a simulator error. The correction was coded here from memory of Thomasson's theory and checked only against its large-patch limit; exposed slab edges are not included. The room is not diffuse below about 280 Hz.
63 Hz octave (outside accreditation): measured 0.13-0.21 for 100 mm slabs, simulator infinite 0.21-0.34; 180 mm roll 0.48 against 0.43. For 100 mm slabs the simulator may be optimistic in the bass; the lab uncertainty there (k=2) is about half the value.
ASTM C423 Rockboard (`absorption_C423.csv`): finite-patch prediction within about 0.2 at 125-500 Hz; the patch area (6.7 m2) is assumed.
Density trend agrees: the 140 kg/m3 slab is measured and predicted worse than 45 kg/m3 at 250 Hz (0.87 v 1.16 measured; 0.76 v 1.23 predicted).
Negative results: inverting the 100 mm tests for resistivity is not identifiable for 45-100 kg/m3 (it runs to 4-12k); for 140 kg/m3 it gives 56-86k against 95k in the simulator. A limp-frame variant fits the rigid-backed slabs worse (rms 0.31 v 0.20).

## 2. Airflow resistivity (kPa.s/m2)
| kg/m3 | simulator | Komatsu fit (measured, ISO 9053) | catalogue fit | datasheet minimum |
|---|---|---|---|---|
| 30 | 9.0 | 11.1 | 8.1 | 5 |
| 40 | 14.0 | 17.4 | 11.9 | 10 (45 kg/m3) |
| 100 | 57 | 74 | 40 | 60 (2011-12 sheet; the current UK sheet lists none) |
| 160 | 117 | 154 (extrapolated from 97) | 73 (extrapolated from 150) | 40 (150 kg/m3), 60 (140 kg/m3) |

The simulator is 9-30 % below all nine Komatsu rock wools and a median 30 % above the catalogue values (range 0.75-1.94x). The repo's "within 10 % of manufacturer data" holds for the three points it was tuned on, not in general.
The catalogue list gives no measurement method, although the repo calls it "verified measured values". Its 120 and 150 kg/m3 points come from a forum search snippet.
The UTS fit uses K = 0.164, m = 2.748; the symbols were lost in text extraction, so that reading is an inference, and its density range is unknown.

## 3. Effect on the walls (`sigma_sensitivity.csv`)
| wall | set | refl 20-50 | 50-300 | 300-1k | 1-4k | TL 63/125/250 |
|---|---|---|---|---|---|---|
| presented, 160 cap | simulator | 0.588 | 0.244 | 0.111 | 0.159 | 16.3/20.8/31.4 |
| | Komatsu | 0.616 | 0.269 | 0.117 | 0.159 | 18.7/23.4/33.7 |
| | catalogue fit | 0.547 | 0.233 | 0.108 | 0.160 | 13.7/18.4/29.6 |
| | Knauf points | 0.514 | 0.225 | 0.107 | 0.161 | 12.1/17.0/28.4 |
| saved winner | simulator | 0.569 | 0.232 | 0.062 | 0.044 | 15.0/20.5/31.6 |
| | Komatsu | 0.598 | 0.243 | 0.073 | 0.046 | 16.9/22.2/33.3 |
| | catalogue fit | 0.529 | 0.233 | 0.058 | 0.044 | 12.8/19.1/30.6 |
| | Knauf points | 0.530 | 0.245 | 0.065 | 0.045 | 12.3/19.3/31.5 |

- Dense layer at the plywood is right under every law: reversed order gives 0.36-0.60 against 0.23-0.26.
- 160 v 100 cap: 50-300 Hz differs by 0.004-0.009, below the uncertainty. TL at 63 Hz is +2.8 dB in the simulator but +0.9 dB with Knauf-type values. A 160 label does not guarantee the gain; the airflow resistivity does.
- 40 v 30 front (ply 9, fabric 1): +0.038 in the simulator, +0.051 Komatsu, +0.026 catalogue, +0.006 Knauf points. Buy on resistivity, not density.
- Model form at fixed resistivity: replacing JCA with Komatsu's regression lowers 50-300 Hz reflection by 0.03-0.06 and TL 63 Hz by 3.5-5 dB for the dense-back walls. That regression is out of its data range in the 160 layer below about 400 Hz, so this is a spread, not a correction. A limp frame (Panneton formula, from memory) moves 50-300 Hz by -0.02 to -0.05 and TL 63 Hz by -5 to -7 dB. The simulator omits frame motion, and this check says its 63 Hz TL could be optimistic.

## 4. Plywood
- 21 mm birch, 14.5 kg/m2, ISO 10140 (curve read by eye, +-0.5 dB): simulator bias -1.3 dB, rms 3.4 dB over 100-630 Hz; 5-8 dB low at 100-125 Hz (2.6 m2 specimen). Critical frequency 865 Hz predicted, 1250 Hz reported.
- 6.5 / 18 / 24 mm birch, mean 100-3200 Hz: 20.0 / 23.8 / 25.3 dB published; simulator 17.3 / 22.9 / 24.9 at 600 kg/m3, 18.8 / 24.1 / 26.1 at 690.
- US design table (origin of values not stated): simulator 2-3 dB higher at 63-500 Hz for 6.4 mm, 7-10 dB higher at 1-2 kHz.
- fc x thickness: simulator 16 900 Hz.mm; NRC 21 700; 21 mm birch 26 250. E = 8 GPa is too stiff. On the presented wall, E = 3.8 GPa changes nothing below 1 kHz.
- No third-octave test of 6 or 9 mm plywood was found.

## Sources
Read = PDF or page text opened. Snippet = search result only.
1. SRL 82289-SRL-RP-XT-001-P1, 8 May 2025. https://brandcommunity.rockwool.com/asset/JSlivcd-rDKGAgUHkAamZg/asset.pdf?quality=10 (read)
2. RW slabs datasheet, densities. https://www.rockwool.com/syssiteassets/rw-uk/downloads/datasheets/rw-slabs.pdf (read)
3. Cladding Roll datasheet, no density given. https://www.rockwool.com/syssiteassets/rw-uk/downloads/datasheets/cladding-roll.pdf (read)
4. Rockboard 40/60 brochure. https://www.rockwool.com/siteassets/o2-rockwool/documentation/brochures/commercial/rockboard-40-60-multi-purpose-board-insulation-brochure.pdf (read)
5. Komatsu 2008, Acoust. Sci. Tech. 29(2). https://www.jstage.jst.go.jp/article/ast/29/2/29_2_121/_pdf (read)
6. UTS repository paper, Applied Acoustics 77 (2014). https://opus.lib.uts.edu.au/bitstream/10453/114502/1/AA%2077%202014.pdf (read, Table 1 symbols lost)
7. Schulz product list. https://www.jochenschulz.me/en/blog/rockwool-glasswool-hemp-best-absorber-material (fetched, extracted by a model)
8. Knauf KR T and KR Z, forum. https://gearspace.com/board/7861339-post43.html (snippet; page refused)
9. ProRox SL 980UK, 140 kg/m3, >60. https://brandcommunity.rockwool.com/asset/2EcKOML6z2nEr05DOxeh6A/asset.pdf?quality=10 (read)
10. ProRox SL 960, 100 kg/m3, >60, older sheet. http://www.tekniskisolering.no/Media/Multicase/Documents/Dokumentasjon%20NO_DK_SE/Rockwool/ProRox%20SL%20960/Datasheet%20ProRox_sl_960.pdf (read); current sheet without the value: https://rti.rockwool.com/syssiteassets/tools--documentation/products-industrial/product-data-sheets/uk/rti-prorox-sl-960_uk.pdf (read)
11. Rocksol-E 525, 150 kg/m3, >=40. https://www.rockwool.com/siteassets/rw-es/herramientas/fichas-tecnicas/edificacion-tecnica/ft_rocksol-e-525_es.pdf?f=20261112102258 (read)
12. 30 kg/m3 >=5: https://www.rockwool.com/siteassets/rw-es/herramientas/fichas-tecnicas/edificacion-estandar/ft_sonorock-kraft_es.pdf ; 45 kg/m3 >=10 (Ventirock Eco): https://www.rockwool.com/siteassets/rw-es/herramientas/fichas-tecnicas/gama-ventirock---sistema-redair/ft_ventirock-eco_es.pdf?f=20261112112552 ; 50 kg/m3 >15 (Rocktop Plus): https://www.rockwool.com/siteassets/rw-es/herramientas/fichas-tecnicas/edificacion-tecnica/ft_rocktop-plus_es.pdf (snippets)
13. Kinnari, Inter-Noise 2014 p824. https://www.acoustics.asn.au/conference_proceedings/INTERNOISE2014/papers/p824.pdf (read)
14. Birch plywood properties. https://www.eximcorp.co.in/birchply/pdf/birchply--exterior-special-technical-properties.pdf (read)
15. UFC 3-450-01 (2022), Table C-13. https://www.wbdg.org/FFC/DOD/UFC/ufc_3_450_01_2022.pdf (read)
16. NRC CBD-239. https://web.mit.edu/parmstr/Public/NRCan/CanBldgDigests/cbd239_e.html (fetched, extracted by a model)
Safe'n'Sound absorption values were taken from the repo's own research doc, not re-verified.
