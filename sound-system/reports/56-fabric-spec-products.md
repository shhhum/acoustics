# Fabric skin: published specifications of fabrics sold as acoustically transparent (role: products)

Date 2026-12-23. Labels: **[P]** read on a primary page/report I opened, **[S]** search summary only, **[C]** my calculation, **[I]** inference.

## 1. Headline findings

- **Only one acoustic number is comparable across suppliers: specific airflow resistance Rs (Pa·s/m) to ISO 9053-1.** Kvadrat, Gabriel and Gerriets publish it; the panel-fabric brands (Guilford of Maine/Duvaltex, Camira) do not. [P]
- **Published Rs for "acoustic" textiles spans <10 to 2241 Pa·s/m**, so the label alone guarantees nothing. [P]
- **Gerriets lists as "speaker cloth or sound transparent screens" fabrics from 12.5 to 250 Pa·s/m.** That is the only maker-stated transparency range I found. [P]
- **For loudspeaker fronts the anchor is Rs ≤ ~50 Pa·s/m** (≤ 0.5 dB worst-case loss); for absorber facing ≤ ~200–250 Pa·s/m is in line with what is sold. [C]/[I]
- **Guilford's "Acoustic Transparency 95%" and Camira's "acoustically transparent" are absorption-on-absorber tests (ISO 10534-2), not insertion loss.** They qualify a wall skin, not a horn cover. [P]/[I]
- **Typical construction of the panel-fabric class:** 100% polyester (or polypropylene), unbacked, 215–300 g/m², 0.8–1.3 mm, 160–170 cm usable width. [P]
- **No supplier publishes insertion loss at high SPL.** At 130 dB peak the particle velocity is ~153 mm/s, about 300× the 0.5 mm/s at which ISO 9053-1 results are quoted. [C] Fabric resistance rises with velocity, so the horn cover needs a level-dependent test. [I]

## 2. Airflow resistance anchors (ISO 9053-1, lab reports)

All Kvadrat and Gabriel values are Müller-BBM reports, result quoted at u = 0.5 mm/s. [P] "IL max" is my upper-bound normal-incidence insertion loss for a sheet that cannot move: IL = 20·log10(1 + Rs/(2·ρc)), ρc = 413 Pa·s/m. [C] A limp sheet loses less at low frequency (Rs in parallel with jωm); at 100 Hz every fabric below computes ≤ 1.3 dB. [C]

| Fabric | Fibre | g/m² | mm | Rs Pa·s/m | Rs/ρc | IL max dB |
|---|---|---|---|---|---|---|
| Kvadrat/Kinnasand Twister | 100% polyester FR | 205 | 0.84 | <10 | <0.02 | ≤0.10 |
| Kvadrat Twin Stripe, light stripe | 61% PES FR / 39% PES | 174 | 0.59 | 11 | 0.03 | 0.11 |
| Gerriets Sheer Muslin CO | cotton | 90 | – | 12.5 | 0.03 | 0.13 |
| Gerriets Megastretch 450 | not stated | 95 | – | 34.5 | 0.08 | 0.36 |
| Kvadrat Valenna | 100% recycled Trevira CS | 165 | 0.54 | 47 | 0.11 | 0.48 |
| Gerriets Banner Material CS | not stated | 150 | – | 72 | 0.17 | 0.73 |
| Gerriets Theatre linen Kandel | not stated | 300 | – | 79 | 0.19 | 0.79 |
| Gerriets Tristan filled cloth | 100% cotton | 200 (175 on product page) | – | 107 | 0.26 | 1.06 |
| Gabriel Focus Royal | 100% NZ wool | 464 | 1.61 | 166 | 0.40 | 1.59 |
| Gabriel Cura Screen | 98% recycled PES / 2% PES | 245 | 0.91 | 172 | 0.42 | 1.64 |
| Gerriets Super Canvas CS | not stated | 300 | – | 212.5 | 0.52 | 1.99 |
| Kvadrat Rhythm | Trevira CS (50% recycled) | 207 | 1.20 | 221 | 0.54 | 2.06 |
| Gerriets Gerra CS | not stated | 285 | – | 250 | 0.61 | 2.30 |
| Kvadrat Fiord 2 | 92% wool / 8% nylon | 353 | 1.03 | 484 | 1.17 | 4.01 |
| Kvadrat Punkto | 100% Trevira CS | 337 | 0.78 | 631 (592–660) | 1.53 | 4.93 |
| Gabriel Crisp | not stated in report | 327 | 0.81 | 720 (696–740) | 1.74 | 5.44 |
| Kvadrat Twin Stripe, dense stripe | 61% PES FR / 39% PES | 247 | 0.53 | 957 (827–1116) | 2.32 | 6.68 |
| Kvadrat Relate | 100% Trevira CS | not extracted | – | 2241 | 5.43 | 11.39 |

- Mass does not predict Rs: Twin Stripe's two stripes are 174 and 247 g/m² and differ 87× in Rs; weave openness governs. [P]/[I]
- Rs for a given IL ceiling: 0.25 dB → 24, 0.5 dB → 49, 1 dB → 101, 2 dB → 214, 3 dB → 341 Pa·s/m. [C]
- Other Gabriel reports, search summary only: Focus 498, Renewed Loop 271, Bond 367, Mica 348, Lamina laminated 134, Savoy ~1396–1462 Pa·s/m. [S]
- Svensson "Sense" (100% Trevira CS, ~345 g/m², 0.84 mm, 623 Pa·s/m): the report host did not resolve, so [S] only. No Svensson fabric sold as transparent was found.

## 3. Panel and grille fabrics: published datasheet values

| Property | FR701 2100 (Guilford of Maine / Duvaltex) | Anchorage 2335 (same) | Camira Lucia CS | Camira Cara | Camira Carlow | Texaa Aeria MR / GMR | akustikstoff.com Speaker Cloth FR |
|---|---|---|---|---|---|---|---|
| Fibre | 100% post-consumer recycled polyester | same | 100% Trevira CS FR polyester | 100% polypropylene | 100% polypropylene | "synthetic yarns" | 100% polyester |
| Construction | woven, non-directional | woven | woven | woven, single layer | woven, air-textured yarn | knit, run-resistant | elastic cloth; construction not stated |
| Weight g/m² | 296 ±5% (16.0 ±1.0 oz/lin yd) | 277 ±5% (15.2 ±1.0 oz/lin yd) | 265 ±5% | 220 ±5% | 214 ±5% | 330 ±10 / 190 ±10 | ~215 |
| Thickness mm | not stated | not stated | 0.8 (lab) | 1.3 (lab) | 1.1 (lab) | 1.25 ±0.15 | ~0.9 |
| Usable width | 168 cm min | 168 cm min | 170 cm min | 170 cm min | 170 cm min | 150 cm net | 160 cm |
| Stretch | not stated | not stated | not stated | not stated | not stated | "elastic", no figure | 3% typical mounting, 5% max |
| Acoustic figure | "Acoustic Transparency 95%"; older sheet NRC 0.95 in front of anechoic termination (ISO 10534-2) | "Acoustic Transparency 85%" | ISO 10534-2 on 100 mm melamine | same method | same method | ISO 9237 permeability 2,096 / 6,596 l/m²/s | SPL curves at 0/3/5% stretch, image only, no numbers |
| Abrasion | Martindale 90,000; Wyzenbeek 100,000 | Martindale 100,000; Wyzenbeek 100,000 | not on page | not on page | not on page | >30,000 / >20,000 (EN 12947-2) | not stated |
| Lightfastness | AATCC 16.3 grade 4 min at 40 h | same | 6 (ISO 105-B02) | 6 | 6 | ≥5 (ISO 105-B02) | not stated |
| Rubbing fastness | AATCC 8: dry 4, wet 3 | same | wet 4, dry 4 (ISO 105-X12) | 4 / 4 | 4 / 4 | not stated | not stated |
| Breaking strength | 150 lbf min (ASTM D5034) | 275 lbf min | not stated | not stated | not stated | not stated | not stated |
| Humidity stability | not stated | not stated | not stated | not stated | not stated | <1.0% dimensional variation; normal 30–75% RH, exceptional 20–90% RH, 10–30 °C | "dimensionally stable", no figure |
| Fire | ASTM E84 Class A; EN 13501-1 adhered B-s1,d0; EN 1021-1/2 | same | EN 13501-1 B-s1,d0 adhered and un-adhered; DIN 4102 B1; NF P 92-507 M1; BS 5867-2 B | adhered B-s2,d0; un-adhered B-s1,d0 | adhered B-s1,d0; un-adhered C-s1,d2; ASTM E84 Class A | EN 13501-1 B-s1,d0 | NF P 92-503 M1; claims to exceed DIN 4102 B1 and EN 13773 |
| Cleaning | W-S; 10% bleach; vacuum | W-S; vacuum | 60 °C wash; bleach 1:4 grade 4 | bleach, alcohol | bleach, alcohol | vacuum; MR machine wash 30 °C | not washable |

All cells [P]. Pilling and seam slippage: not found on any sheet.

Further points:
- Lucia T2T: 100% recycled polyester, 260 g/m², 170 cm, lightfastness 6, EN 13501-1 adhered B-s1,d0, un-adhered B-s1,d2, ASTM E84 Class A. [P]
- oz/lin yd conversion check at 66 in: FR701 16.0 → 296 g/m² (matches); Anchorage 15.2 → 281 g/m² (sheet says 277). [C]
- Camira impedance-tube results, fabric on 100 mm melamine minus bare melamine (University of Salford): [C] from [P] data.

| Hz | Cara | Carlow |
|---|---|---|
| 125 | +0.07 | +0.04 |
| 250 | +0.05 | +0.07 |
| 500 | +0.02 | +0.03 |
| 1000 | −0.01 | −0.03 |
| 2000 | +0.01 | −0.01 |
| 4000 | −0.02 | −0.04 |

- Lucia CS on the same foam reads 0.35 / 0.73 / 0.93 / 0.92 / 0.98 / 0.95 at those frequencies and 0.93 at 5 kHz. [P]
- Texaa permeability converts to an apparent Rs of ≤48 / ≤15 Pa·s/m (MR / GMR) if tested at 100 Pa, or ≤95 / ≤30 at 200 Pa. [C] The sheet does not state the test pressure, so treat as indicative.
- akustikstoff Acoustic Cloth 2.0: ~190 g/m², ~0.9 mm, DIN 4102 B2 only. [S] Its page confirms plasma water-repellent finish, 80/160 cm widths, washable. [P]

### Grille cloth and cinema screens (weakly documented)

| Product | Published | Label |
|---|---|---|
| Mellotone premium black grille cloth | Polyester, open weave, stretch, 64 in (roll 68–70 in), "virtually 100% acoustically transparent", ASTM E84 Class A; no g/m², no acoustic data | [P] retailer page |
| Acoustone B400 | Vinyl-coated fibreglass yarn, 32 in, flame resistant; no acoustic data | [P] retailer page |
| Draper ClearSound White Weave XT900E | Average IL 0.7 dB, max 2.0 dB at 20 kHz; Grey XH600E 0.8 / 2.8 dB; measured by Auralex; 76,000 openings per sq ft | [P] maker blog |
| Seymour Center Stage XD | ~1.5 dB above 8 kHz plus 0.5 dB for black backing; openings ~0.007 in | [S] review page returned 403 |
| Screen Excellence Enlightor 4K, Elite AcousticPro | ~2 dB claimed, no method | [S] |

## 4. How stretch-wall and panel systems specify fabric

From a US master specification, Section 097713 Stretched-Fabric Wall Systems (NY OGS MasterSpec) [P]:
- Fabric from one dye lot; standard widths offered are 54 in or 66 in.
- Direction stated as railroaded or up the bolt; seams either prohibited or shown on drawings.
- Backing (acrylic, latex, foam, knit) is an optional applied treatment, but a lining fabric or core-overlay batting is "generally not recommended by manufacturers" for highest absorption.
- Acclimatise fabric at least 24 h at in-use temperature and humidity; install only after wet work is dry and the space is enclosed.
- Warranty covers "fabric sagging, distorting, or releasing from panel edge"; restretch if the system maker recommends.
- Spare stock 10% of installed amount, full bolt width; full-width sample from the production dye lot; mock-up.
- Fire performance is tested on the assembled system (fabric plus core), as the code authority requires.
- Editor's note: some fibres cannot be tensioned uniformly, and uneven tension reads as sag under raking light.

From system vendors, search summaries only (AcoustiWall and Whisper Walls pages returned 403) [S]:
- Polyester and polyolefin are "typically stable"; cotton, silk and wool need stabilisation; nylon, rayon and viscose are advised against because they do not return to tension after humidity swings.
- Paper-backed fabrics cannot be used; backed fabrics stretch poorly.
- Transparency check is a blow-through test; no numeric threshold given.
- Fire requirement Class A to ASTM E84; fabrics up to 118 in wide are used to avoid seams.

Camira's brochure lists stretched fabric systems and loudspeaker covers as intended uses and says its fabrics are tested adhered and un-adhered to EN 13501-1 and ASTM E84. [P] A numeric fibre-vs-humidity sag limit from a fabric maker: not found; Texaa's <1.0% is the only published figure. [P]

## 5. Template anchors these goods support

| Parameter | Value real goods meet | Basis |
|---|---|---|
| Fibre | 100% polyester (inherently FR preferred) or polypropylene; no nylon/viscose | §3 [P], §4 [S] |
| Backing / coating | None | §3 [P], §4 [P]/[S] |
| Weight | 165–300 g/m², ±5% | [P] |
| Thickness | 0.5–1.3 mm | [P] |
| Usable width | ≥160 cm (168–170 typical) | [P] |
| Rs, speaker fronts | ≤50 Pa·s/m, ISO 9053-1 (met by Twister, Twin Stripe light, Valenna) | [P] + [C] |
| Rs, absorber facing | ≤200–250 Pa·s/m (Gerriets' own transparent range tops at 250) | [P] + [I] |
| Mounting stretch | 3% typical, 5% max, acoustic result to hold across it | akustikstoff [P] |
| Dimensional change with RH | <1.0% over 30–75% RH | Texaa [P] |
| Martindale | ≥20,000 (wall); 90,000–100,000 available | [P] |
| Lightfastness | ISO 105-B02 ≥5 (6 typical) | [P] |
| Rubbing fastness | ISO 105-X12 dry 4 / wet 4 | [P] |
| Fire | EN 13501-1 B-s1,d0 un-adhered and/or ASTM E84 Class A, tested as installed | [P] |
| Cleaning | Vacuum; water-based; bleach-cleanable available | [P] |

## 6. Limits

- No Rs or insertion-loss figure exists publicly for FR701, Anchorage, Lucia, Cara or Carlow. Guilford's "transparency %" method is not defined on the 2026 card; I infer it is the ISO 10534-2 comparison shown on the 2017 sheet. [I]
- Camira pages show no Martindale or pilling value, and the standard Lucia page returned 404 (Lucia T2T used instead).
- Gerriets' table gives no fibre for most entries and no test-lab name; its Tristan weight (200) differs from the product page (175). [P]
- IL figures are my model, not measurements; real loss also depends on fabric mass, tension and distance to the driver. Velocity-dependent resistance at 130 dB is not covered by any published data.
- Stretch-system fibre guidance is [S] only. Grille-cloth data are retailer claims. Svensson and Seymour primaries were not reachable.
- Taiwan fire-code equivalence (CNS) was not researched in this role.

## 7. Sources

Guilford of Maine / Duvaltex
- FR701 2100 card (02/26): https://dkej26xa18ccf.cloudfront.net/documents/products/Digital-cards/Duvaltex-FR701-2100-digital-card-26-02.pdf
- FR701 sheet (02/17, NRC plot): https://www.atsacoustics.com/docs/GuilfordofMaine_FR701.pdf
- Anchorage 2335 card (02/26): https://dkej26xa18ccf.cloudfront.net/documents/products/Digital-cards/Duvaltex-Anchorage-2335-digital-card-26-02.pdf

Camira
- Lucia CS: https://www.camirafabrics.com/en/contract/fabrics/lucia-cs
- Lucia CS acoustic report: https://content.camirafabrics.com/media/njbn0abs/lucia-cs-acoustic-report-oct-22.pdf
- Lucia T2T: https://www.camirafabrics.com/en/contract/fabrics/lucia-t2t
- Cara: https://www.camirafabrics.com/en/contract/fabrics/cara
- Cara acoustic report: https://content.camirafabrics.com/media/mmhjwcds/cara-acoustic-report-sep-18.pdf
- Carlow: https://www.camirafabrics.com/en/contract/fabrics/carlow
- Carlow acoustic report: https://content.camirafabrics.com/media/yhoj1yl3/carlow-acoustic-report-aug-18.pdf
- Acoustic brochure: https://content.camirafabrics.com/media/jafgx2zs/acoustic-brochure_0726-final.pdf
- Application page: https://www.camirafabrics.com/us/applications/acoustically-transparent-fabrics

Kvadrat airflow reports
- Twister: https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/105962-6631f248/AF_6698-sairflow.pdf
- Twin Stripe: https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/1029655-67243224/AF_5513_SAirflow.pdf
- Fiord 2: https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/105937-6704abe8/AF_1279-sairflow.pdf
- Punkto: https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/962655-6639beec/AF_8083_SAirflow.pdf
- Relate: https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/326923-66e8fd94/AF_1341_SAirflow.pdf
- Rhythm: https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/1029651-669f0108/AF_5517_SAirflow.pdf
- Valenna: https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/1115945-69f40038/AF_600796_Sairflow.pdf

Gabriel airflow reports
- Crisp: https://gabrielfabrics.com/productmedia/nrwbfacw/crisp-airflow-resistance-060420.pdf
- Cura Screen: https://www.gabrielfabrics.com/productmedia/kvpf0c12/cura-screen-airflow-resistance-172-240322.pdf
- Focus Royal: https://gabrielfabrics.com/productmedia/tuvksyqa/focus-royal-airflow-resistance-en-iso-9053-1-200722.pdf

Others
- Gerriets sound-transparent fabrics table: https://cdn.shopware.store/c/I/z/Xu9ME/media/07/26/59/1766051115/Gerriets-EN-Sound-transparent-fabrics.pdf?ts=1766051182
- Gerriets Tristan: https://gerriets.com/za/shop/filled-cloth-tristan-132400
- Texaa Aeria data sheet: https://texaa.com/doc/Texaa_data_sheets_Aeria_EN.pdf
- akustikstoff Speaker Cloth FR: https://www.akustikstoff.com/en/Acoustic-Cloth-FR-nonflammable-EN-ISO-13773-1-and-NFP-92503-M1-certified/Acoustic-Cloth-FR-nonflammable-Various-Colours-Metre-ware-width-160-cm::780.html
- akustikstoff Acoustic Cloth 2.0: https://www.akustikstoff.com/Acoustic-Cloth-2-0-liquid-repellent-stain-resistant-B2-fire-rated:::117.html
- Mellotone: https://www.parts-express.com/Mellotone-Premium-Black-Speaker-Grill-Cloth-Yard-64-Wide-260-332
- Acoustone B400: https://www.midwestspeakerrepair.com/product/b400-gray-speaker-stretch-cloth/
- Draper ClearSound: https://blog.draperinc.com/2019/01/put-the-speaker-where-it-belongs/
- Seymour review (403, [S]): https://www.audioholics.com/reviews/projectors/projector-screens/seymour-av-center-stage
- MasterSpec 097713: https://online2.ogs.ny.gov/dnc/masterspec24/docs/Division09Finishes/097713.0StretchedFabricWallSystems.docx
- AcoustiWall (403, [S]): https://acousticalsolutions.com/product/acoustiwall-fabric-stretch-system
- Whisper Walls (403, [S]): https://whisperwalls.com/best-fabric-for-acoustic-wall-panels-in-2024/

## Files

Folder: /Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/fabric-spec/products/
- products_calc.py
- products_calc_output.txt
- derived_il.csv
- camira_delta_alpha.csv
- pdf_text/ (extracted text of every datasheet and lab report cited as [P])

No git operations were run and no other files were touched.