# Verification notes: test-method research (airflow resistance near 900 Pa.s/m)

Date: 2026-12-23. Author: adversarial verifier agent (Claude). Method: re-fetched cited sources,
extracted PDF text with pdftotext, re-ran arithmetic. Nothing was measured.

## Confirmed against the source

- Tang, Jeong, Yan, JASA 144(2) EL100-EL104 (2018), DTU Orbit PDF: 24 fabrics, 0.228-0.373 kg/m2,
  permeability 200-1400 mm/s, Rs 28.6-172, Eq. 4 is linear Rs = dp/v, "18 out of 24" lower than
  converted at 50 Pa, better agreement above 80 Pa.s/m. Table rows F-1, F-5, F-19, F-20, F-23, F-24
  match the transcription in fit_tang_two_term.py.
- Kvadrat Twin Stripe, Mueller-BBM B100827/277 (2023-06-05), DIN EN ISO 9053-1, 100 mm holder,
  extrapolated to 0.5 mm/s by linear regression. Dense stripe 246/247/248 g/m2, 0.53/0.54/0.53 mm,
  Rs 1116 / 827 / 924, mean 957. Light stripe 174 g/m2, 0.59 mm, Rs 11.
- Carnegie "Grassland Drapery" PDF = Munzert CS Caine 4834 Grasslands: 97 % Trevira CS, 3 % PES,
  249 g/m2, 0.73 mm, Rs 386 Pa s/m, one sample 210 x 297 mm, report dated 2021-03.
- Kvadrat T 7915 sheet: 747 Pa s/m EN 29053 confirmed. Product is "Melu Acoustic", curtain,
  100 % Trevira CS, jacquard, width approx. 320 cm, approx. 700 g/lin.m (about 219 g/m2),
  EN 13501-1 B-s1,d0, GB 8624 B1, NFPA 701.
- ASTM C522-26: fabrics included; 100-10 000 mks rayl; 0.5-50 mm/s; 0.1-250 Pa; laminar only.
- del Rey et al., Arch. Acoust. 38(4) 547-554 (2013): 40 mm x 169 cm tube; Ingard-Dear vs ISO 9053
  method B on fibre samples +8, 0, +25, +13, +18, -4 %; foam D120 13.5 vs 35.6. No fabrics.
  (Table header is ambiguous in extracted text; the body text confirms ISO is the last column.)
- HOKLAS 173 scope (issue 2026-09-11): ISO 354 and ASTM C423 present; no 9053 / C522 / 10534 / E1050.
- Fraunhofer IBP: DIN EN ISO 9053-1, 100 mm disc, quote on request, no price.
- beijianjiance.com page: static and dynamic flow resistance listed, no standard number, no price.
- ISO 9053-1:2026, edition 2, May 2026 (iso.org listing via search).
- GB/T 25077.1-2025: issued 2025-12-31, in force 2026-07-01, supersedes GB/T 25077-2010
  (codeofchina.com only; a secondary source).
- Sensirion SDP810-125Pa: 0.08 Pa zero-point, 3 % of reading (2017 datasheet and distributor
  listings via search; current datasheet revision not opened).
- Arithmetic: cfm/ft2 x 5.08 = mm/s; rig pressures and flows; sensor error percentages;
  impedance-tube and insertion-loss model values; 1 - reflected energy conversions. All reproduce.

## Corrections

1. The Twin Stripe per-velocity tables are text, not images. Regression of Rs against velocity
   (7 points per sample, 3-11 mm/s, Rs printed as integers):
   - sample 4: intercept 1110, slope b about 2100 Pa.s2/m2
   - sample 5: intercept 827, b about 900
   - sample 6: intercept 922, b about 1300
   This is the measured quadratic term for a dense fabric that the researcher said was not found.
   It sits in the upper half of the assumed 100-3000 bracket. Extrapolated to a 100 Pa test
   (a tenfold velocity extrapolation, so indicative only): k = 0.87-0.90 at 100 Pa,
   0.85-0.88 at 125 Pa, 0.79-0.82 at 200 Pa. The central k is nearer 0.88 than 0.93.
   Caveat: Rs rises only 0.8-1.3 % over the range and is rounded to 1 Pa.s/m, so b carries
   perhaps +-30-50 %; three samples of one fabric.
2. The k ranges quoted hold only near Rs 900. Under the researcher's own bracket (b up to 3000):
   - Rs 600: k = 0.65 at 100 Pa, 0.61 at 125 Pa, 0.53 at 200 Pa.
   - Rs 1200: k = 0.85 / 0.82 / 0.76.
   So "a 100 Pa reading of 83-125 mm/s puts Rs inside 600-1200" is wrong at the fast end:
   125 mm/s with b = 3000 gives Rs 425; with b = 1000, 675. Under the full bracket only
   83-108 mm/s guarantees Rs >= 600. With the Twin Stripe b (900-2100), 83-115 mm/s is safe
   and 125 mm/s gives about 540-690.
3. ShowTex 2360 Sitta: 673 Pa s/m confirmed by search snippet of the 11/2024 data sheet
   (PDF still returns HTTP 403). Additional data from the snippet: 300 g/m2, 100 % PES FR, 150 cm
   wide, about 30 m rolls; DIN 4102 B1, EN 13773 class 1, NF P 92-507 M1, NFPA 701. ShowTex sells
   it as a blackout drape.

## Not verified

- SGS Hong Kong price: page shows "$ 1,280 ~ 5,040"; currency and test standard not confirmed.
- GIB flow-resistance page, Xiao et al. 2015: not opened.
- Absence of ISO 9053 / C522 labs in Taiwan, Japan, Korea, Hong Kong, Singapore: one further
  search found none and no price; absence of evidence only.
- The +-10 % rig accuracy and +-15 % two-pressure accuracy are the researcher's estimates.
