# 60 — Fabric skin: brand-neutral specification template (synthesis)

> **2026-12-23, later the same day:** the wall limits in §2 (target ≤ 200, accept ≤ 300, reject > 400) are superseded by report 61 for the purpose of matching the wall presented on slide 06C, whose curves assume Rs = 900 Pa·s/m. The owner also needs no loudspeaker cloth. See `61-fabric-matching-presentation-wall.md`.

Date: 2026-12-23. Lead synthesis by Claude (Fable 5.2) of reports 55 (literature), 56 (published products),
57 (calculation), 58 (physics review, independent code), 59 (practical review). Owner: shhhum.
Owner's request (2026-12-23): *"i just named duvaltex randomly — can you find most optimum specs for the fabric
skin and we can use that as a template?"* Scripts: `scripts/workflow-fabric-spec.js`, `scripts/fabric-spec/`
(the extracted text of makers' PDFs is not committed). **Calculation and desk research only; nothing measured.**

## 1. Verdict

1. **The governing parameter is specific airflow resistance Rs (ISO 9053-1, Pa·s/m), not weight.** Loss in
   front of a loudspeaker ≈ 20·log10(1 + Rs/826): 0.5 dB at 49, 1 dB at 101, 3 dB at 341 (reproduced by the
   reviewer's own code). Two published fabrics of 174 and 247 g/m² differ 87× in Rs.
2. **Two fabrics, not one.** Speaker fronts need Rs ≤ 50; a cloth that open is see-through and fragile on walls.
   Walls tolerate up to 300.
3. **Wall facing:** target ≤ 200, accept ≤ 300, reject > 400, for fabric plus scrim together. No minimum (the
   calc study's "optimum 50–200" lower bound was rejected: bass gain is +0.01 to +0.04 at best).
4. **Speaker cloth:** target ≤ 25, accept ≤ 50, reject > 100 — but no supplier test can verify this (ISO 9053
   is imprecise below 50; ISO 9237 at 100 Pa separates Rs 25 from 50 by only 11 %). Acceptance is the owner's
   insertion-loss test: four layers ≤ 1.9 dB averaged 1–10 kHz.
5. **No cloth over the sub ports:** Rs 10 costs about 1.1 dB at tuning, Rs 50 over 4 dB (linear model).
6. **The Duvaltex "95 % acoustic transparency" is an absorption-on-absorber test**, not insertion loss; neither
   Duvaltex nor Camira publishes Rs. Published anchors: Kvadrat Valenna 47, Gerriets Banner Material CS 72,
   Gabriel Cura Screen 172, Gerriets Super Canvas CS 212.5, Kvadrat Punkto 631.

## 2. Template

| Property | Wall fabric | Speaker cloth | Test |
|---|---|---|---|
| Rs | ≤ 200 target, ≤ 300 accept, > 400 reject (fabric + scrim) | ≤ 25 target, ≤ 50 accept, > 100 reject (guidance) | ISO 9053-1 |
| Air permeability at 100 Pa | ≥ 400 mm/s | ≥ 750 mm/s (screen only) | ISO 9237, pressure and area stated |
| Fibre | 100 % polyester, inherently FR | 100 % polyester, filament preferred | ISO 1833 |
| Construction | plain woven, unbacked, uncoated, unlaminated | open woven or knit, same exclusions | — |
| Weight | 200–300 g/m² ± 5 % | 100–250 g/m² | ISO 3801 |
| Thickness | 0.5–1.3 mm | state | ISO 5084 |
| Usable width | ≥ 160 cm | ≥ 150 cm | — |
| Abrasion | ≥ 20,000 Martindale; ≥ 40,000 bottom 600 mm | state | ISO 12947-2 |
| Fastness | rubbing dry/wet ≥ 4, perspiration ≥ 4, light ≥ 5 | rubbing ≥ 4 | ISO 105-X12, E04, B02 |
| Pilling | ≥ 4 | — | ISO 12945-2 |
| Fire | Taiwan flame-retardant test report; interior-finish grade is a system question (report 54) | same | — |
| Finishes | all named; values measured after finishing | same | — |
| Supply | one dye lot, 10 % spare, MOQ / lead time / stock colours stated | same | — |

With it: black polyester spunbond 20–40 g/m² or black glass tissue behind the wall fabric (Rs counts toward the
limit; no scrim Rs figure was found); re-tensionable track or removable frames; support ≤ 600 mm centres; a
tougher replaceable lower band is acoustically free. Quantity ≈ 62–68 m for four walls at 1.2 m panels
(reviewer's arithmetic, no deductions).

## 3. Reviewer corrections kept

- Calc's permeability minimum (2,000–4,000 mm/s at 100 Pa, linear conversion) would reject every fabric that
  meets Rs ≤ 50; with the two-term flow model the readings are ≈ 690–770 mm/s. Only one-sided statement is
  rigorous: v mm/s at 100 Pa guarantees Rs ≤ 10⁵/v.
- Calc's "off-axis loss is higher" is the wrong way round in its own model; on-axis is the worst case.
- Calc's "0.10 absorption loss at Rs 600" was a sweep-grid artefact; 725–825.
- Lot tolerance "Rs ± 15 %" equals the method's reproducibility — unverifiable; replaced by a ceiling.
- Open area ≥ 30 %, the level-linearity line and "95 % → 240 Pa·s/m" are unsupported as specification lines.
- Humidity "< 1 % at 30–75 % RH" is too loose for Taiwan; replaced by a frame test at ≥ 85 % RH.
- EN / ASTM fire classes are not the Taiwan route.

## 4. Open and unverified

- No measured insertion loss paired with a measured Rs exists in any report; all agreement is model-to-model.
- Which Rs is acoustically right for open fabrics (ISO 9053 vs permeability-derived) is unresolved (one paper).
- Level dependence at the horn: estimated +0.2 dB at 130 dB peak for spun yarn, not measured.
- **Project wall layer order:** the wall file's bare absorption reproduces only with the 160 kg/m³ cap against
  the plywood; with the cap facing the room it is very different (0.31 vs 0.48 at 50 Hz). The fabric limits are
  the same either way, but the order should be confirmed.
- The wall file's own fabric assumption (300 Pa·s/m) costs ≈ 0.02 diffuse, ≈ 0.08 normal incidence.
- 0.2–0.6 dB unexplained gap between the two port-loss calculations at Rs 25–100.
- No Taiwan or China lab offering ISO 9053-1 on textiles was found; CNS equivalents not confirmed.
- Floor-zone Martindale level, pass thresholds of the sample tests and mill minimums are the reviewer's
  proposals, not sourced.
