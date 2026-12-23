# 61 — Wall fabric that matches the presented wall (slide 06C); speaker cloth dropped

> **2026-12-23, later:** the full re-analysis (`room-acoustics/docs/research/2026-12-23-wall-reanalysis.md`) confirms the slide's Rs 900 is an artefact of a default, not a design choice. The 600–1,200 window below reproduces the slide; it is not an optimum. With bands weighted equally the target is about 250–450 Pa·s/m (accept 200–600). The fabric target is open until the owner states which bands count.

Date: 2026-12-23. Asked by Andrew Shum; calculation, synthesis and marketplace browsing by Claude Fable 5.2;
six research agents each followed by an adversarial verifier (workflow `scripts/workflow-fabric-wall-match.js`,
results `scripts/fabric-wall-match/`). **Calculation and desk research. Nothing measured, no supplier contacted.**

## 1. Owner's instruction

- No fabric is needed for the loudspeakers. The speaker-cloth half of report 60 is withdrawn from the
  deliverable (the physics in reports 55–60 stands; it is simply not needed).
- Find fabric that matches the wall composition presented on slide 06C:
  fabric 3 mm | rockwool 40 kg/m³ × 200 mm | dense cap 25 mm (160 or 100 kg/m³) | plywood 6 mm.
- Chinese websites may be browsed in the owner's Chrome.

## 2. What fabric the slide assumes — and that it contradicts report 60

The slide's curves come from `room-acoustics/scripts/compare_caps_presentation.py`, which sets fabric
thickness 3 mm and leaves the model's default cloth resistivity (300 kPa·s/m²) and mass. So the plotted wall
has a facing of **Rs = 900 Pa·s/m, 0.3 kg/m²** (flagged as a side effect in `room-acoustics/docs/decisions.md`,
2026-12-06). Report 60's wall line (target ≤ 200, accept ≤ 300, reject > 400) describes a different, more open
fabric. **Report 60 §2 wall limits are superseded by this report for the purpose of matching the slide.**

## 3. Sweep on the slide's wall (new calculation)

Script `room-acoustics/scripts/sweep_fabric_presentation_wall.py`, output
`room-acoustics/docs/research/figures/2026-12-23-fabric-on-presentation-wall/fabric_sweep.csv`.
Controls reproduced before the sweep: wall A (fabric 1 mm, ply 9 mm) reflected 50–300 Hz = 0.270 (recorded
0.269/0.270), TL125 = 22.5 dB (22.5/22.6); slide wall band means equal the 2026-12-06 table to three decimals.

Reflected energy fraction, 160K cap, field incidence, venue-backed, fabric mass 0.3 kg/m²:

| Rs (Pa·s/m) | 20–50 Hz | 50–100 | 100–150 | 150–300 | 300–1k | 1–4 k | 4–10 k |
|---|---|---|---|---|---|---|---|
| 0 | 0.57–0.63 | 0.442 | 0.286 | 0.190 | 0.100 | 0.037 | 0.019 |
| 200 | 0.56–0.62 | 0.411 | 0.247 | 0.166 | 0.090 | 0.037 | 0.027 |
| 300 | same | 0.405 | 0.232 | 0.152 | 0.089 | 0.049 | 0.043 |
| 600 | same | 0.401 | 0.213 | 0.122 | 0.097 | 0.101 | 0.105 |
| **900 (slide)** | same | 0.401 | 0.207 | 0.106 | 0.111 | 0.159 | 0.170 |
| 1200 | same | 0.400 | 0.204 | 0.098 | 0.125 | 0.215 | 0.232 |
| 1800 | same | 0.400 | 0.202 | 0.089 | 0.151 | 0.309 | 0.335 |

- Below 100 Hz the fabric is irrelevant (±0.01). Transmission loss moves by ≤ 0.3 dB over the whole sweep.
- **It is a trade, not a "lower is better" rule on this wall.** A resistive facing adds absorption at
  100–300 Hz (reflection 0.106 at Rs 900 against 0.166 at Rs 200) and costs absorption above 1 kHz
  (0.159 against 0.037). Mechanism: the 40K wool alone is under-resistive for its depth in the low-mids, so a
  series resistance helps there; at high frequency the wool already matches air and the extra resistance is a
  mismatch.
- **Matching window: Rs 600–1200 Pa·s/m** keeps every band within about ±0.06 of the slide's curve.
- **Areal mass matters at Rs 900** (limp-screen model, Rs in parallel with jωm): 0.1 → 1.0 kg/m² changes the
  100–150 Hz band from 0.257 to 0.185 and the 300–1k band from 0.053 to 0.179. Keep 0.25–0.35 kg/m² to match.
  At Rs 200 mass is nearly irrelevant.
- **Thickness has no acoustic role in the model** beyond Rs and mass. "3 mm" on the slide is a drawing
  dimension, not a requirement. n = 1 model, no measurement; the real, tensioned cloth resting on wool is not a
  free limp sheet (reviewer: the sign of that effect depends on Rs and is untested here).

## 4. Specification to buy against (wall only)

| Property | Value | Test |
|---|---|---|
| Specific airflow resistance | **900 Pa·s/m target; accept 600–1,200**, fabric plus any backing layer | ISO 9053-1 |
| Air permeability (screening) | **83–108 mm/s at 100 Pa**; about 20–27 cfm/ft² at 125 Pa for the 900 target | ISO 9237 / CNS 5612 / ASTM D737 |
| Areal mass | 250–350 g/m² | ISO 3801 |
| Thickness | state; no requirement (published in-window fabrics are 0.5–1.4 mm) | ISO 5084 |
| Fibre, construction, width, abrasion, fastness, fire, supply | unchanged from report 60 §2 wall column | — |

The permeability band is a conversion, Rs = k·100000/v with k ≈ 0.88 at 100 Pa, from one dense weave's
per-velocity lab data (verifier's re-reading; uncertain by 30–50 % in the quadratic term). No paired
permeability/ISO 9053 data exist for Rs 500–1500. The scrim behind the fabric must be very open (or omitted)
because its resistance now counts against a window, not just a ceiling.

**Alternative, if the owner prefers the open fabric of report 60 (Rs ≤ 300):** legitimate, but the wall will
not be the one on the slide: about 0.05–0.06 more reflection at 150–300 Hz and about 0.11 less at 1–4 kHz.

## 5. Fabrics with a published Rs in the window (verified against source text)

| Fabric | Rs | g/m² | mm | Width | Fibre / fire | Note |
|---|---|---|---|---|---|---|
| Ludvig Svensson Sense | 623 | 345 | 0.84 | 300 cm | Trevira CS; EN 13501-1 B-s1,d0 | curtain fabric; no Greater-China dealer found |
| Kvadrat Punkto | 631 (592–660) | 337 | 0.78 | ~300 cm | Trevira CS; B-s1,d0; GB 8624 B1 | curtain fabric |
| Kvadrat Remix Flow | 722 (556–930) | ~250 | 0.54 | ~300 cm | recycled FR polyester; B-s1,d0 | widest sample spread |
| Kvadrat Melu Acoustic | 747 | ~219 | — | ~320 cm | Trevira CS; B-s1,d0; GB 8624 B1 | semi-transparent, wool would show |
| Kvadrat Still | 770 | 456 | 1.4 | ~140 cm | B-s1,d0 | heavy, narrow |
| Kvadrat Alle | 868 (847–893) | 470 | 1.34 | ~140 cm | 92 % wool; no EN 13501 class | closest to 900; heavy, narrow |
| Kvadrat Steelcut Trio 3 | 910 (page only) | ~550 | — | ~140 cm | wool; B-s2,d0 with treatment | page-only figure |
| Gabriel Crisp | 720 (696–740) | 327 | 0.81 | 140 cm | wool/polyamide | narrow |
| ShowTex Sitta | 673 (snippet) | 300 | — | 150 cm | PES FR; DIN 4102 B1 | snippet-level only |
| Gerriets Absorber CS | ~1,380 | 560 | — | 180 cm | Trevira CS; B-s1,d0 | above the window; £54.60/m net |
| Fibertex FiberAcoustic 450 (felt) | 600 (800 in an older sheet) | 450 | 2.5 | 120 cm | FR polyester; B-s1,d0 | only near-3 mm product; no test standard named |

Best fits on Rs, mass, fibre, fire class and width together: **Sense, Punkto, Remix Flow** — all at the low
end of the window, all sold as curtain fabrics (stretch behaviour on a frame untested). Kvadrat product pages
disagree with its own older lab reports for four articles; ask for the current report before ordering.
Kvadrat's Taiwan agent (report 54) was not re-verified. Corrections by the verifier: Twin Stripe removed
(open stripes at 11 Pa·s/m), Canvas 2 is 320–340 g/m², Remix Flow is 300 cm wide.

## 6. The "3 mm" route: felt does not match (negative result)

Ordinary 3 mm needle-punched PET felt at 0.3 kg/m² is estimated at **95–210 Pa·s/m** for 3–6 dtex fibre
(fitted law checked against a measured 141 kg/m³ felt: 55,500 predicted vs 52,018 measured Pa·s/m²). Reaching
600–1200 at 3 mm needs microfibre (~8 µm), 0.45–0.6 kg/m², a calendered skin, or ~1 kg/m² wool felt
(estimate 525–825, no measured source). 3D spacer mesh converts to ≤ 32–51. Thin resistive scrims cluster at
190–270 (SoundTex 190 from a distributor sheet, Lantor AVA100 267, FiberAcoustic 75 250), so a
cloth-plus-scrim build would need 3–4 plies or one FiberAcoustic 450. No Asian stockist confirmed for any.

## 7. China (marketplace browsing in the owner's Chrome, 2026-12-23, plus desk research)

- **No Chinese seller or maker page gives air permeability, flow resistance or absorption for the cloth.**
  Desk tools were blocked by 1688's CAPTCHA; the browser reached search results and partial detail pages
  without login. Full detail blocks require login (not done; passwords are the owner's to enter).
- Listings read (prices as displayed, not verified beyond the page):
  - Guangzhou Yingu Acoustic (offer 601510448998) "音谷透声吸音布": polypropylene/polyester/acrylic,
    1.5 m or 2.8 m wide, "ultra-thin", flame-retardant to order, CNY 7.8/m², 20,000+ m² stock. Likely far
    more open than the window.
  - Guangzhou Zhongfu Building Materials (offer 1055934038053) thickened cotton-linen-look wall cloth:
    1.45 m wide, 5 m minimum per colour, NT$36.5/m with national-standard B1 treatment, NT$73/m with
    UK-standard treatment, listed weight 360 g. Other Zhongfu listings CNY 7–36.
  - Felts: Hebei Huasheng Felt (offer 1097933710135) hot-pressed flame-retardant polyester needle felt
    2/3 mm, 80–1,600 g/m² to order; Nangong Xinzhan Felt (offer 1074160328974) 2–3 mm black FR PET felt.
  - Desk: Riqi (Hangzhou) needle felt 1.5–2.5 mm, 350–650 g/m², 215 cm, USD 0.5–5/m by volume; Sffiltech
    filter felt with an ambiguous permeability block (converts to anything from ~750 to ~6,250 Pa·s/m).
- Every fire rating is a seller claim. None is a Taiwan label.
- **Import rules by type** (Trade Administration lookup re-run by the verifier, 2026-12-23): felt 5602 and
  nonwovens 5603 are permitted; woven ≥ 85 % polyester (5407.52 piece-dyed, 5407.61, 5407.69, 5512.11/.19)
  permitted; yarn-dyed or printed textured filament (5407.53/.54), blends under 85 % polyester
  (5513/5514/5515) and all weft knits (6006.31–34) banned; warp knits dyed (6005.36/.37) permitted; textile
  wall covering 5905 permitted but subject to commodity inspection (C02). A "cotton-linen" blend cloth would
  probably fall in a banned heading. Duty 5 % (felt, nonwoven) or 10 % (dyed woven) from a 2024 archived
  customs file, not re-confirmed for 2026.
- **Small-quantity exemption confirmed from the official notice** (MOEA 2022-08-19, 經貿字第11104603570號):
  whole declaration CIF ≤ NT$32,000 and ≤ 40 kg where pieces cannot be counted. 65 m × 1.6 m × 0.3 kg/m² =
  31.2 kg fits; value cap ≈ NT$492/m CIF (arithmetic). It lifts the ban only; other inspections still apply.
  This corrects report 54, which had the rule from press reports only.

## 8. Taiwan

- No Taiwan-sold wall fabric, stage velour or felt was found with any published permeability (null, US-based
  search index).
- **TTRI (紡織產業綜合研究所, Tucheng)** price list, October 2026 edition, read directly and re-read by the
  verifier: air permeability (ASTM D737 / CNS 5612 / ISO 9237) NT$1,200 per sample (1 yd), thickness NT$500,
  weight NT$500, fire-agency flame test NT$3,000 (2 yd), 7 working days. Screening one candidate costs about
  NT$2,200, or NT$5,200 with the flame test.
- No lab offering ISO 9053-1 / ASTM C522 was found in Taiwan, Japan, Korea, Hong Kong or Singapore.

## 9. How to verify a sample

1. Permeability at TTRI (above); accept 83–108 mm/s at 100 Pa. Ask for two pressures if possible.
2. Owner-built static rig: clamped disc in a 50–100 mm tube, differential pressure sensor, 3–20 mm/s face
   velocity (2.7–18 Pa at Rs 900), regress to zero velocity. Estimated ±10 %; no published accuracy study.
3. Acoustic cross-check (model values): free-field insertion loss at 2 kHz of 4.7 / 6.2 / 7.4 dB for
   Rs 600 / 900 / 1200.

## 10. Open points

- Whether the owner wants the slide's wall (Rs ~900) or the open-fabric wall (Rs ≤ 300). This report assumes
  the former, as instructed.
- No measurement of any fabric; limp-sheet model untested for a tensioned cloth on wool.
- Layer order in the saved wall file (report 60 §4) is still unconfirmed; the slide script itself is
  unambiguous (40K to the room, cap to the plywood).
- Kvadrat/Svensson supply route to Taiwan, price and minimum order: not established.
- Fire classification of the room and of stretched fabric (report 54 §5): unchanged, still first to settle.
