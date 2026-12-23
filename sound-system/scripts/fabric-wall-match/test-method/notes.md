# Working notes — verifying a fabric's Rs near 900 Pa.s/m without an ISO 9053 lab

Date: 2026-12-23. Author: Claude (Fable 5.2), subagent of the fabric-wall-match workflow. Desk research and
calculation only; nothing measured by us. Labels: [P] page/PDF text read by me; [S] search-result snippet only;
[C] my calculation (script in this folder); [E] estimate, formula stated.

Scripts (re-runnable, python3 + numpy): `fit_tang_two_term.py` (+ `_output.txt`),
`rig_and_acoustic_checks.py` (+ `_output.txt`).

## (a) Air permeability <-> ISO 9053 airflow resistance

### Source with paired data (the only one found)
Tang, Jeong, Yan, JASA 144(2) EL100-EL104 (2018), doi 10.1121/1.5049708. Open PDF:
https://backend.orbit.dtu.dk/ws/files/152225525/1.5049708.pdf [P, full text extracted with pdftotext].
- 24 woven fabrics, 0.228-0.373 kg/m2. Air permeability (ISO 9237, YG461E, 50 cm2) at 50/100/150/200 Pa:
  200-1400 mm/s. Rs by Norsonic Nor1517A (ISO 9053 alternating method): 28.6-172 Pa.s/m. Full Table 1 is
  transcribed in `fit_tang_two_term.py`.
- Their conversion is the plain linear one, Rs = dp / v (their eq. 4). Finding: measured Rs lower than the
  converted value for 18 of 24 at 50 Pa; agreement better above 80 Pa.s/m; Pearson r 0.766/0.730/0.720/0.692
  at 50/100/150/200 Pa. They state Rs "depends on the airflow velocity higher than 0.5 mm/s".
- Limit: all fabrics are OPEN (Rs <= 172). No fabric in the 500-1500 range.

### My re-analysis of their table [C]
Fit dp/v = a + b.v (two-term / Forchheimer) through the four pressures per fabric:
- Flow is strongly nonlinear for these open fabrics: exponent n in v ~ dp^n is 0.60-0.76 (median 0.66);
  the quadratic term is 30-69 % of the 100 Pa pressure drop.
- 100/v at 100 Pa overstates the zero-velocity intercept a by x1.46-3.14 (median 2.1) and the measured
  ISO 9053 Rs by x1.45-4.6 (median 3.3).
- For the five fabrics with measured Rs > 80 (where ISO 9053 is trustworthy) the intercept a reproduces the
  measured Rs within -17 % .. +6 % (a/Rs = 0.90, 0.83, 1.03, 1.06, 0.99). n = 5: supports the two-term
  extrapolation, does not prove it.
- Quadratic coefficient b = 72-263, median 140 Pa.s2/m2.

### Extrapolation to Rs 600-1200 [E — no measured data in this range]
With dp = a.v + b.v2, the 100 Pa reading overstates a by (1 + b.v/a):
- b as in Tang's fabrics (100-260): +1..3 % at 100 Pa, +2..6 % at 200 Pa for a = 900.
- b = 1000: +11 % (100 Pa), +21 % (200 Pa). b = 3000: +29 % (100 Pa), +50 % (200 Pa).
- b for dense fabrics is NOT measured anywhere I found. Orifice scaling b ~ rho/(2 Cd2 eps2) says b grows as
  open area eps falls (eps 0.11 -> b ~ 140; eps 0.03 -> ~1900, Cd 0.6) [E]; intra-yarn flow in spun yarns is
  viscous and pulls the other way. Bracket used: b = 100..3000.
- Defensible conversion: Rs = k x 100000 / v100[mm/s], k = 0.75..1.00 (central ~0.93) at 100 Pa;
  k = 0.65..1.00 at 200 Pa; ASTM D737 (125 Pa): Rs = k x 125000 / v125[mm/s] with
  v[mm/s] = cfm/ft2 x 5.08, k = 0.74..1.00.
  One-sided statement that is rigorous for a rigid fabric: Rs <= dp/v.
- Readings expected for Rs 900: 100 Pa: 86-110 mm/s (linear 111); 200 Pa: 149-217 (linear 222);
  125 Pa: 103-137 mm/s = 20-27 cfm/ft2 (linear 139 = 27.3).
- Screening window on a 100 Pa datasheet value: 83-125 mm/s => Rs inside 600-1200 under the bracket;
  125-167 mm/s => probably inside, could be as low as 450; < 83 => above 1200; > 167 => below 600.
- Better: ask the mill / textile lab for TWO pressures (e.g. 50 and 200 Pa, same specimen). Then
  a = (R1.v2 - R2.v1)/(v2 - v1) with Ri = dpi/vi removes the quadratic term; expected error about +-15 %
  from the n = 5 check above.
- Extra risk not in the bracket: fabric deformation under 100-200 Pa (Xiao et al. 2015 report thickness loss
  below 200 Pa and linear dp-v "for most" of nine fabrics [S],
  https://research.usq.edu.au/item/q40wx/through-thickness-air-permeability-of-woven-fabric-under-low-pressure-compression).

### Other sources
- ASTM C522-26 scope: 100-10,000 mks rayl, 0.5-50 mm/s, 0.1-250 Pa, fabrics included, valid only in the
  laminar region; 50 mm/s is where most materials start to leave it. https://store.astm.org/c0522-26.html [P]
- Müller-BBM report B100827/277 for Kvadrat Twin Stripe (2023): ISO 9053-1 static, 100 mm holder, several
  flow rates, result extrapolated to 0.5 mm/s by linear regression. Dense stripe: 100 % polyester, 247 g/m2,
  0.53 mm -> Rs 1116 / 827 / 924, mean 957 Pa.s/m (three samples from one roll: -14 % .. +17 %). Light
  stripe 174 g/m2 -> 11. [P]
  https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/1029655-67243224/AF_5513_SAirflow.pdf
  => sample-to-sample spread of a real fabric at this Rs is about +-15 %; a rig good to +-10 % is enough.
- Prasetiyo et al., Arch. Acoust. 43(4) 707 (2018): woven fabric as MPP/JCA; no permeability pairing [P].
  https://journals.pan.pl/Content/109204/PDF/aoa.2018.125164.pdf
- Xiao PhD thesis (Nottingham 2012) and Xiao et al. TRJ 2012/2017: Forchheimer fits for woven fabrics at
  airbag-level pressures [S]. https://eprints.nottingham.ac.uk/12895
- Soltani & Zarrebini 2013 (J. Text. Inst.): only cited second-hand; not retrieved [S].
- Pieren 2012 (TRJ 82(9) 864): not retrieved (paywalled); model form taken from Tang's eq. 5.

## (b) Owner-buildable static rig [E, design arithmetic in rig_and_acoustic_checks.py]
Principle = ISO 9053-1 / ASTM C522: steady flow through a clamped disc, Rs = dp/(q/A), several flow rates,
regress dp/v against v and read the intercept (as Müller-BBM does).
- Rs 900: 0.45 Pa at 0.5 mm/s (not measurable cheaply); 4.5 / 9 / 18 / 45 Pa at 5 / 10 / 20 / 50 mm/s.
- 100 mm ID holder (78.5 cm2): 2.4 / 4.7 / 9.4 / 23.6 L/min at those velocities. 50 mm ID: 0.6 / 1.2 / 2.4 /
  5.9 L/min (aquarium-pump range).
- Pressure: Sensirion SDP810-125Pa, zero-point accuracy 0.08 Pa, span 3 % of reading [S: 2017 datasheet via
  search; confirm current revision] -> 4.8 % at 4.5 Pa, 3.4 % at 18 Pa. An inclined water manometer needs
  >= 20 mm/s (18 Pa = 1.8 mm H2O) and is marginal.
- Flow: rotameter (typ. +-4-5 % FS, check the model), Sensirion SFM mass-flow sensor, or timed water
  displacement / soap-bubble meter (no instrument error beyond stopwatch and volume).
- Nonlinearity inside the rig range is small: +0.6 % at 5 mm/s to +5.6 % at 50 mm/s for b = 1000;
  the regression removes it.
- Stack trick: 2-4 layers separated by open spacers multiply dp; divide by the layer count.
- Expected overall: +-10 % if leak-checked (blank-off test: sealed disc must hold pressure; open holder must
  read ~0) and checked against one reference (e.g. a fabric with a published ISO 9053 value: Gabriel Cura
  Screen 172, Gerriets Super Canvas CS 212.5, Kvadrat Punkto 631 — report 60). This figure is my estimate;
  NO published accuracy study of a DIY static rig was found.
- Published low-cost/alternative rigs: del Rey, Alba, Arenas, Ramis, Arch. Acoust. 38(4) 547-554 (2013)
  https://www.czasopisma.pan.pl//Content/101559/PDF/12_paper.pdf [P]: Ingard & Dear (1985) tube — 40 mm PMMA
  tube 1.69 m, compression driver, rigid end, sample mid-tube, two 1/2" microphones, flow resistance =
  rho.c.|Im(H12)| at the odd-quarter-wave frequencies (100, 300, 500 ... Hz), extrapolated to 0 Hz. Against
  ISO 9053 method B on fibrous samples: 1.7 vs 1.5, 1.3 vs 1.1, 2.3 vs 2.4, 2.8 vs 2.6, 1.9 vs 1.9, 1.5 vs
  1.2 kN.s/m4 (-4 % .. +25 %); heterogeneous foams much worse (13.5 vs 35.6). Tested on thick porous
  samples, not fabrics.
- "Development and use of a low-cost acoustic flow resistance meter" (Acoustic Directions, IOA) — title and
  one-line description only [S]; page returned 404. https://www.ioa.org.uk/node/13376
- Commercial benchmarks: Norsonic Nor1517A, Mecanum, TME Sigma, AED AcoustiFlow [S].

## (c) Acoustic checks [C, simple limp-sheet model Z = Rs || j.w.m, m = 0.3 kg/m2]
- Fabric alone over a rigid-backed air cavity in an impedance tube (ISO 10534-2), read at the quarter-wave
  frequency (858 Hz for 100 mm, 1716 Hz for 50 mm): alpha = 0.96 / 0.94 / 0.84 / 0.74 / 0.58 for Rs 300 / 600 /
  900 / 1200 / 1800 (100 mm cavity). Alpha alone is double-valued (peak near Rs = 413 = rho.c); use the
  measured surface resistance Re(Z)/rho.c = 1.28 / 1.66 / 1.87 at 600 / 900 / 1200 (compressed by the sheet
  mass at 858 Hz; the 50 mm cavity gives 1.40 / 2.02 / 2.55 — better). This is Pieren's inverse method.
  Tang et al. measured their fabrics this way with a 30 mm gap.
- Free-field insertion loss, loudspeaker -> microphone, fabric stretched on a large frame, gated: 4.7 / 6.2 /
  7.4 dB at 2 kHz for Rs 600 / 900 / 1200 (limit 4.7 / 6.4 / 7.8 dB at high frequency); 1.9 dB at Rs 200.
  About 1.3-1.7 dB between 600, 900 and 1200 — resolvable with a careful substitution measurement
  (+-0.5 dB), not model-validated by measurement in this project (report 60, open item).
- Fabric over the real rockwool build: project sweep gives 1-4 kHz reflected energy 0.037 / 0.101 / 0.159 /
  0.215 at Rs 200 / 600 / 900 / 1200, i.e. alpha 0.96 / 0.90 / 0.84 / 0.79. Separates 200 from 900 clearly;
  900 from 1200 is 0.05 in alpha, at or below in-situ / tube repeatability. Use as a confirmation, not as the
  acceptance test.
- Hong Kong: Acoustic Testing Services Ltd (HOKLAS 173) is accredited for reverberation-room absorption
  (ISO 354, ASTM C423); neither ISO 9053 nor impedance tube appears in the scope text I grepped [P].
  https://www.itc.gov.hk/en/quality/hkas/doc/scopes/173.pdf

## (d) Labs
Found:
- Müller-BBM Building Solutions, Planegg, Germany — ISO 9053-1 on curtain fabrics, 210 x 297 mm samples,
  three samples (report above) [P]. No price published.
- Fraunhofer IBP, Stuttgart — DIN EN ISO 9053-1, 100 mm discs, max 6 L/min, quote on request [P].
  https://www.ibp.fraunhofer.de/en/building-physics-testing/airflow-resistance.html
- GIB mbH (Germany) — ISO 9053-1 with AcoustiFlow, fabrics named [S].
  https://www.gib-mbh.com/en/testing-and-laboratory-facilities/reverberation-chamber/flow-resistance
- China: 北检(北京)检测技术研究院 lists static and dynamic 流阻 tests for sound-absorbing cotton, no standard
  number, no price, CMA/CNAS scope "to be confirmed with an engineer" [P] — a lead-generation style page,
  low confidence. https://www.beijianjiance.com/qita/qitayangpin/89373/
  中化所 流阻测试 page [S, fetch failed 522] https://www.yjssi.com/cailiao/xingnengjiance/6236.html
  北京声科测 (SKC): impedance tube 100 mm / 30 mm, GB/T 18696.2 / ISO 10534-2, no flow resistance listed [P].
  https://m.skcaudio.com/h-nd-179.html
  One Chinese acoustic lab page states it does not accept tests from private individuals [S].
- China standard: GB/T 25077-2010 (= ISO 9053:1991) replaced by GB/T 25077.1-2025, in force 2026-07-01 [S].
- Japan: Hiroshima University lists a DC-method flow-resistance apparatus (ISO 9053:1991, 62.5-500 Pa.s/m,
  44.4 mm samples) [S] — range too low, not a commercial service.
- Textile air permeability (ISO 9237 / ASTM D737) is routine: SGS Hong Kong lists fabric air permeability
  inside a windproof-apparel package at HKD 1,280-5,040 [S]
  https://ticmall.sgs.com/tc/service_details/SL-windproof-apparel-test ; Taiwan Textile Research Institute
  (Tucheng) fee for permeability not found.

Negative results (queries run 2026-12-23):
- "Taiwan laboratory airflow resistance ISO 9053 / ASTM C522 流阻 測試 實驗室", "TAF 認可 流阻 / 氣流阻抗 ISO 9053",
  "聲學實驗室 流阻 建研所 / 成大 / 紡織所 收費": no Taiwan lab offering ISO 9053 found; NTOU acoustics lab is
  TAF-accredited for absorption (CNS 9056, ISO 354, ASTM C423) only [S].
- "流れ抵抗 測定 受託 ISO 9053 料金", "... 小林理学研究所 / GBRC / 建材試験センター / カケン / 日本音響エンジニアリング":
  no Japanese commercial service page or price found.
- "유동저항 시험 ISO 9053 시험기관 수수료 KCL / FITI / KOTITI / KATRI": nothing found.
- "Singapore / Hong Kong laboratory airflow resistance ISO 9053 ASTM C522": nothing; TÜV SÜD Singapore
  acoustics page does not mention it [S].
- "流阻 检测 机构 价格", "同济 / 清华 / 建科院 流阻 GB/T 25077 检测能力": no price, no accredited-scope page.
- No published price for an ISO 9053 / C522 test anywhere (Asia or Europe).
- No DIY static-rig accuracy study; no forum build log surfaced.
- No paired permeability / ISO 9053 data for fabrics of Rs 500-1500.
- Not retrieved: Pieren 2012, Soltani & Zarrebini 2013, Ingard & Dear 1985, IOA low-cost meter paper,
  Kvadrat report appendix A velocity tables (images).

## Incidental fabric data points (not the task; for the sourcing agents)
- Kvadrat Twin Stripe dense stripe: 957 Pa.s/m, 247 g/m2, 0.53 mm, 61 % polyester FR / 39 % polyester [P] —
  but the cloth alternates with an Rs 11 stripe, so the fabric as sold is not an Rs 900 facing.
- "CS Caine 4834 Grasslands" (Gebr. Munzert; sold by Carnegie as Grassland Drapery): 97 % Trevira CS,
  249 g/m2, 0.73 mm, Rs 386 (one sample, Müller-BBM 2021) [P].
  https://carnegiefabrics.com/media/catalog/product/download/GRASSLAND_DRAPERY_NRC.pdf
- Kvadrat T 7915: 747 Pa.s/m (EN 29053); ShowTex 2360 Sitta: 673 Pa.s/m; Gabriel Cura 61168: 237 [S only].
