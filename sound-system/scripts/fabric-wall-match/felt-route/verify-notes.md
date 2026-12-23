# Verification of felt-route notes (adversarial re-check)

Date: 2026-12-23. Author: verifier agent (Claude Fable 5.2). Desk check only: cited PDFs re-fetched and text extracted
with pdftotext; arithmetic recomputed in python. Nothing measured, no supplier contacted. Subject: `notes.md` in this folder.

## Confirmed against the source text
| Claim | Source re-read | Result |
|---|---|---|
| Fibertex FiberAcoustic 450: 450 g/m2, 2.5 mm, "Acoustic impedance 600 Ns/m3", no test standard, B-s1,d0 | PDS No. ME0174/001/20132101 dated 21 Jan 2013; 2024 sample book | confirmed. PDS is the WHITE grade, width 1150 mm +/-10. Sample book: black 600 and 1200 mm, white 1150 mm, 40 m rolls |
| Older brochure "FR PET 451": 450 g/m2, 2.5 mm, 800 Ns/m3 | Brochure_FA450z.pdf | confirmed; also says "Denmark, Malaysia and the Czech Republic" |
| FiberAcoustic 75: 75 g/m2, 0.3 mm, 250 Ns/m3, 100 m, 600/1200 mm | sample book | confirmed |
| Lantor AVA100: 50 g/m2, 0.15 mm, viscose + synthetic, 267 Pa.s/m (DIN EN 29053), ca. 850 l/m2/s (EN ISO 9237), 170 cm max, B-s1,d0, moisture warning | data sheet created 04.04.2014 | confirmed. Cross-check: 0.85 m/s and Rs 267 imply about 227 Pa test pressure, i.e. consistent with a 200 Pa EN ISO 9237 test |
| SoundTex 190 Ns/m3, 63 g/m2, 0.27 mm, cellulose/glass | Decorative Ceiling Tiles, Inc. sheet | confirmed, and confirmed that it is a distributor document |
| SoundTex TDS: C 1986 SP/WP, 63 g/m2, 0.27 mm, 1800 mm max, DIN 4102 B1, A1 possible, BS 476 / ASTM E84 / GB 8624 on request, avoid high humidity in storage, Rev. 08 - 07/2011, no Rs | Freudenberg Vliesstoffe TDS | confirmed (it also says moisture resistance classes A and B to EN 13964 in use; the humidity warning is for storage) |
| Kvadrat Divina 3: 380 Pa.s/m, 100 % new wool, 840 g/lin.m, 150 cm | kvadrat.dk/products/1200 and Innes PDF | confirmed. Product page cites EN ISO 9053-1, PDF cites EN 29053 |
| Kvadrat Twin Stripe: light band 172-174 g/m2, 0.58-0.59 mm = 11; heavy band 246-248 g/m2, 0.53-0.54 mm = 1116, 827 | Mueller-BBM B100827/277, 2023-06-05, DIN EN ISO 9053-1 at 0.5 mm/s | confirmed; the notes omit sample 6 = 924 |
| US 7,749,595 B2 examples 2-9, rayl values and web weights | Google Patents | confirmed (ex. 4 = 275-375; ex. 7 250 + 100 = 350 g/m2, 700-900; ex. 8 180 + 300, 900-1100; ex. 9 180 + 250, 700-900). No thickness in examples |
| Tran et al. PET felt B1: 141.0 kg/m3, 10.3 mm, 23.6 um, 52,018 +/- 4,732, ISO 9053-1 at 0.5 mm/s; cotton felts | ar5iv 2309.09388 | confirmed; B2 measured value again truncated |
| Yang et al. Eq. 10 sigma = 1.3395e-8 rho^1.565 / d^2, 6.8 % error, 15.94 um, 4,108 (16.93 kg/m3) to 20,474 (44.60 kg/m3) | White Rose accepted version | confirmed |
| Spacer mesh: fabric nos. 4, 5, 7, 8, 2.56-2.91 mm, 247-485 g/m2, 1,960-3,111 mm/s at 100 Pa, 20 cm2 (GB/T 5453) | PolyU repository PDF | confirmed |
| Spunbond table (177, 202, 336, 376, 528, 1350 Pa.s/m; KES-F8 at 4 cm/s) | PubMed full text, doi 10.3390/ma15113840 | confirmed |
| Freudenberg Taiwan: two companies, Yang-Mei and Dayuan; no product stated | freudenberg-pm.com Taiwan page | confirmed |
| 2025 SoundTex flyer lists Hong Kong, Incheon, Tan Son Nhat airports; no Rs | flyer PDF | confirmed |

## Arithmetic re-run (all reproduce)
- Eq. 10 at 3 mm, 0.3 kg/m2: 847 / 376 / 212 / 94 Pa.s/m for 8 / 12 / 16 / 24 um. B1 check: 55,545 vs 52,018 measured.
- FA450 anchor (180 kg/m3, 16 um, 2.5 mm): 443.
- Spacer mesh linear conversion 100 Pa / 1.960 m/s = 51; / 3.111 = 32.
- 52,018 x 0.003 = 156; 840 / 1.5 = 560 g/m2; ply sums 760 / 801 / 750 / 914.
- Corner frequency Rs / (2 pi m): 477 Hz (0.3 kg/m2) and 143 Hz (1.0 kg/m2) at Rs 900.

## Corrections
1. Wool felt estimate range. With the notes' own formula at 24 um, 0.9 kg/m2 gives 525 and 1.2 kg/m2 gives 824 Pa.s/m.
   The stated "range 450-800" should read about 525-825 (centre 620 at 1.0 kg/m2). Still an extrapolation, not a measurement.
2. Vibration-suppression evidence is quoted one-sidedly. The ">0.2 at the peak" gain from suppressing sheet vibration is for
   3501BD (Rs 202). For the only sheet in that paper near the target (RW2250, Rs 1350) the paper reports the OPPOSITE:
   the free sheet absorbed more than the framed one except at low frequency. So the paper does not support, for an
   Rs ~900 facing, the inference that restraint simply improves things; it supports only that sheet motion matters and
   that its sign depends on Rs. The mechanism and corner frequencies stand; the "nearer the heavy case" statement stays an inference.
3. Divina fire wording. Innes PDF: ASTM E84 Class B unadhered, Class A unadhered with treatment. The kvadrat page lists
   Class A adhered. Both exist; the candidate entry gives only one.
4. FiberAcoustic 450 data sheet width: the 2013 PDS that carries the 600 figure is the white 1150 mm grade; the black
   600/1200 mm widths come from the sample book.

## Unverified (source not reachable or not in extractable text)
- SoundTex contact address soundtex.building@freudenberg-pm.com: not found in the extractable text of the 2025 flyer.
- "Divina MD" 380 Pa.s/m: only Divina 3 was re-read.
- Freudenberg Suzhou / Shanghai, Fibertex "Far East" page, Pyrotek, Precision Fabrics, BOPP, Saati figures: not re-checked.
- Kvadrat Tonica 487 Pa.s/m: search summary only in the original; not re-checked.
- Pieren 2012: not read by either agent.

## Negative results re-tested
- Second search for a Freudenberg-issued SoundTex airflow resistance: none found (brochures and flyers only).
- Simplified-Chinese search for a SoundTex reseller: none found (US-based search tool, so this is weak evidence of absence).

## Remaining caveats the report should carry
- Fibertex "acoustic impedance Ns/m3" names no test standard and the same product is published at both 600 and 800.
- The spunbond figures are at 4 cm/s, 80 times the ISO 9053-1 velocity.
- Every 3 mm felt figure in the answer to (a)/(b) is a calculated estimate from a law fitted at 17-45 kg/m3 and checked at one point (141 kg/m3).
