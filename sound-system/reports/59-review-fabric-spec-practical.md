# Fabric skin: practical review of the three study reports (role: review-practical)

Date 2026-12-23. Labels: **[P]** read on a primary page I opened, **[S]** search summary only, **[C]** my calculation (formula given), **[I]** inference or trade knowledge not checked in this run. Nothing was measured. No git, no other files touched.

Files:
- `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/fabric-spec/review-practical/review_practical_calcs.py`
- `/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/sound-system/scripts/fabric-spec/review-practical/review_practical_output.txt`

## 0. Verdict

The acoustic targets are sound, but the template as drafted cannot be bought or verified in five places:

1. **The speaker-front Rs limit (25 to 50 Pa·s/m) cannot be verified by any test a textile supplier runs.** ISO 9053 is imprecise below 50 (literature report [P]), and ISO 9237 at 100 Pa barely separates Rs 25 from Rs 50: about 770 against 690 mm/s, an 11 % difference [C]. Acceptance has to be the owner's own insertion-loss test.
2. **The calc report's permeability minimums (2 000 to 4 000 mm/s at 100 Pa) would reject every fabric that actually meets Rs ≤ 50.** The literature report's measured mapping (750 to 890 mm/s for Rs 29 to 35) is the usable one.
3. **"One fabric at Rs 25 to 50 for walls and speakers" is see-through.** It will show rockwool and drivers under light, snags easily and is the least stable under tension [I]. It needs a black backing layer on the walls, which the reports do not budget for.
4. **Fibre shedding and the scrim are missing.** The scrim's resistance adds to the fabric's, so the wall limit must be set for fabric plus scrim.
5. **The fire line cites EN and ASTM classes that a Taiwan authority does not use.** The Taiwan flame-retardant label regulation does not list wall fabric at all [P], and the building-code grade is a system test the fabric supplier cannot quote [S].

## 1. Claim check

| # | Claim (source report) | Status | Note |
|---|---|---|---|
| 1 | Rs by ISO 9053-1 is the governing parameter (all three) | CONFIRMED as physics; CORRECTED as a purchase parameter | Mills do not hold this report unless they already sell to the acoustic market. Ask for it, but do not make it the only gate. |
| 2 | Speaker cover: optimum ≤ 25, accept ≤ 50, reject > 100 (literature, calc) | CONFIRMED arithmetic; UNSUPPORTED as verifiable limits | 25 against 50 cannot be told apart by ISO 9053 or ISO 9237. State it as "insertion loss ≤ 0.5 dB, owner-tested" with Rs as guidance. |
| 3 | Wall facing: optimum 50 to 200, accept to 300 to 400 (calc); ≤ 200 (literature) | CONFIRMED, with addition | Must be the total of fabric plus scrim. This range is verifiable: ISO 9053 works above 50 and permeability separates 100, 200 and 400 well. |
| 4 | Permeability ≥ 2 000 mm/s at 100 Pa for speakers, preferably 4 000 (calc) | CORRECTED | Linear conversion fails. With the two-term model the readings are about 690 (Rs 50) and 770 (Rs 25) [C]. Use ≥ 750 as a screen only. |
| 5 | Permeability ≥ 750 at 100 Pa and ≥ 1 100 at 200 Pa for speakers; ≥ 400 and ≥ 650 for walls (literature) | CONFIRMED as screens | Rests on one dataset of 24 fabrics. Wall "accept to Rs 400" corresponds to about 230 mm/s at 100 Pa [C]. |
| 6 | Permeability error is "on the safe side" (calc) | CONFIRMED but incomplete | Safe, yet so conservative that it rejects all good candidates if the linear numbers are used. |
| 7 | Lot tolerance Rs ± 15 % (literature) | CORRECTED | That equals the method's own reproducibility, so a breach cannot be proven. Use "every lot below the maximum" plus permeability within ± 20 % of the approved sample [I]. |
| 8 | Insertion loss ≤ 0.5 dB 100 Hz to 10 kHz, ≤ 1.0 dB to 18 kHz (literature) | CONFIRMED as an owner test; UNSUPPORTED as a supplier parameter | No mill can quote it. A single-layer 0.5 dB reading is at the edge of home repeatability; see the layer-stacking method in section 6. |
| 9 | Level linearity ≤ 0.5 dB between 100 and 130 dB at the cloth (literature) | UNSUPPORTED as a spec line | No supplier or commercial lab offers it. Keep it as a commissioning check with the real horn. |
| 10 | Open area ≥ 30 % (literature) | CONFIRMED as guidance only | A buyer can check it with a phone macro photo; mills quote yarn count and density, not open area. |
| 11 | Weight 165 to 300 g/m² ± 5 %, thickness 0.5 to 1.3 mm (products) | CONFIRMED and quotable | ISO 3801 and ISO 5084 [I]. Every mill quotes these. |
| 12 | Usable width ≥ 160 cm (products) | CONFIRMED, with a consequence | Fixes the panel face width at about 1.3 to 1.5 m; see section 3. |
| 13 | Mounting stretch 3 % typical, 5 % max (products, from one elastic speaker cloth) | CORRECTED | That figure is for a knit or elastic cloth. A plain woven polyester stretches far less on the grain; do not copy it into a woven spec. |
| 14 | Dimensional change < 1.0 % over 30 to 75 % RH (products, Texaa) | CORRECTED | Too loose and the wrong range for Taiwan. 1 % growth on a 1.2 m span is about 73 mm of slack sag if not pre-tensioned [C]. No routine textile test exists for this; it is an owner frame test. |
| 15 | Martindale ≥ 20 000 for walls (products) | CORRECTED for the floor zone | People lie against the bottom of the wall. Ask ≥ 40 000 there, or use a separate lower band [I]. |
| 16 | Lightfastness ≥ 5, rubbing 4/4 (products) | CONFIRMED and quotable | Lightfastness matters little in a dark room; wet rubbing matters more because sweaty skin and clothes touch the wall. |
| 17 | Fire: EN 13501-1 B-s1,d0 and/or ASTM E84 Class A (products) | CORRECTED | Not the Taiwan route; see section 4. |
| 18 | No cloth over the sub port (calc) | CONFIRMED | Also practical: 330 to 800 Pa alternating load would flap and wear the cloth. |
| 19 | Fibre: polyester or polypropylene, no nylon or viscose (products) | CONFIRMED | Supported by moisture behaviour; polypropylene has weaker fire options [I]. |
| 20 | Avoid backed, laminated or coated versions (literature, products) | CONFIRMED | Add: also test after any water-repellent or flame-retardant finish, since finishing changes Rs. |
| 21 | "95 % transparency" implies about 240 Pa·s/m (calc) | UNSUPPORTED | The calc report itself marks the reading as an assumption. Do not put it in the template. |

## 2. Can a supplier quote it? Parameter by parameter

"TW/CN" means a mill or trading house in Taiwan or China can normally produce the number or a third-party report. CNS numbers are from a search summary of standards-bureau listings unless marked; confirm each before printing.

| Parameter | Standard to cite | Local equivalents | Quotable? |
|---|---|---|---|
| Fibre content | ISO 1833 | not checked | Yes, always [I] |
| Mass per area | ISO 3801 | CNS 12915 general fabric methods [S] | Yes |
| Thickness | ISO 5084 | not checked | Yes |
| Yarn count, ends and picks | ISO 7211-2 | not checked | Yes [I] |
| Air permeability | ISO 9237: 20 cm², 100 Pa (apparel) or 200 Pa (industrial); 50 or 500 Pa by agreement [S] | GB/T 5453-2025, modified adoption of ISO 9237 [S]; ASTM D737 at 125 Pa, 38.3 cm² [S]; CNS number not found | Yes. Always make them state pressure and area. |
| Specific airflow resistance | ISO 9053-1 (a 2026 second edition exists [S]) or ASTM C522 | GB/T 25077-2010, identical to ISO 9053:1991 [S]; CNS equivalent not found | Rarely. Acoustic lab, not textile lab. A Taiwan lab offering it: not found. |
| Insertion loss on a speaker | no standard | none | No. Owner test. |
| Abrasion | ISO 12947-2 (Martindale) | CNS 15103 to 15106 [S] | Yes |
| Pilling | ISO 12945-2 | not checked | Yes [I] |
| Snagging | ASTM D3939 | not checked | Sometimes [I] |
| Tensile and tear | ISO 13934-1, ISO 13937 | not checked | Yes [I] |
| Seam slippage | ISO 13936 | not checked | Yes, only needed if seams are allowed [I] |
| Stretch and recovery | ISO 20932-1 or ASTM D3107 | not checked | Sometimes; mainly knit suppliers [I] |
| Rubbing fastness, dry and wet | ISO 105-X12 | CNS 1499 [S] | Yes |
| Lightfastness | ISO 105-B02 | CNS 1493 (daylight), CNS 3845 (carbon arc) [S] | Yes |
| Perspiration and water fastness | ISO 105-E04, E01 | not checked | Yes [I] |
| Colour difference to approved sample | ISO 105-J03, ΔE*ab | not checked | Yes from a dye house; state ΔE ≤ 1.0 [I] |
| Water and oil repellency | ISO 4920, ISO 14419 | not checked | Yes if finished [I] |
| Mould resistance | ISO 846 or AATCC 30 | not checked | Sometimes [I] |
| Formaldehyde and harmful substances | ISO 14184-1; OEKO-TEX Standard 100 | CNS 15290 [I, from memory] | Yes |
| Flame retardance (fabric alone) | Taiwan Ministry of the Interior flame-retardant test standard | China: GB 8624 B1, GB/T 5455 [I] | Yes in Taiwan for curtain-grade goods |
| Interior-finish fire grade (system) | CNS 14705 cone calorimeter, tested with its substrate [S] | — | No. System test on fabric plus backing. |
| Humidity dimensional stability | none routine | — | No. Owner frame test. |
| Level linearity | none | — | No. |

## 3. What matters for stretching over rockwool in a humid subtropical room

**Fibre and sag**
- Moisture regain drives humidity sag: polyester about 0.4 %, polypropylene near 0, nylon about 4 %, cotton about 8 %, viscose and wool 11 to 16 % [I, textbook values not re-checked]. Polyester is the right default.
- A room whose cooling is off overnight will sit well above the 75 % RH that the one published stability figure covers [I]. Specify stability at 40 to 90 % RH.
- Slack sag from fabric growth e over a span L is s = L·√(3e/8) [C]. Growth of 0.3 % gives 40 mm on a 1.2 m panel and 94 mm on a 2.8 m drop if there is no pre-tension. Mounting stretch must exceed expected growth.
- Use a re-tensionable track or removable frames, not staples under a fixed trim, so panels can be re-stretched and cleaned [I].
- Support the cloth at no more than about 600 mm centres and keep it 5 to 10 mm off the wool face, so bass pressure does not slap it against the wool and the board joints do not print through [I].

**Width against panel size** [C]
- 160 to 168 cm usable width with 100 to 150 mm wrap each side gives a panel face of 1.30 to 1.48 m at most.
- Running the cloth vertically is the only seamless option at 2.8 m height. Railroading needs goods about 3.0 to 3.1 m wide.
- Four walls without deductions: 24 m perimeter, 67 m². At 1.2 m panels that is 20 drops of 3.1 m, 62 m, or 68 m with 10 % spare.
- **Consequence:** 60 to 140 m is below a typical mill's custom-dye minimum [I]. The owner will be choosing from stock lines, so the template works as a screening sheet, not a made-to-order specification.

**Seams.** Prohibit seams within a panel; put joints on the frame lines. Open weaves ravel at cut edges, so require hot-knife cutting or a 50 mm turn-in [I].

**Fibre shedding and scrim**
- Stone-wool fibres are a few micrometres thick and the pores of an open cloth are 20 to 300 µm (mesh table, literature report [P]), so fibres will pass under handling, leaning and bass pumping [I].
- Specify a black glass-tissue facing on the board or a 20 to 40 g/m² black polyester spunbond behind the cloth. Its Rs: not found for any specific product; the literature report's only figure is "dust scrim typically below 100" [S].
- The scrim adds in series, so the wall limit becomes: fabric plus scrim ≤ 200 optimum, ≤ 400 maximum. The wall is tolerant enough to absorb this (calc tables [C]).
- The scrim also hides the wool colour, which an open cloth otherwise shows.
- This conflicts with the US master specification's remark that lining is "generally not recommended" for highest absorption (products report [P]). For bare stone wool at floor level, hygiene wins.

**Colour and dye lot.** One dye lot for the whole room, full-width production-lot sample approved before cutting, 10 % spare from the same lot, same nap direction on every panel. If two different cloths are used (walls and speaker fronts), they will not match exactly even in black; put the change on a deliberate line [I].

**Floor zone, hands, drink and smoke**
- People lying down put heels, zips, rings and sweat on the bottom 600 mm. Ask ≥ 40 000 Martindale, pilling grade 4, and a snag test there; open meshes and knits fail on snagging first [I].
- Cheaper fix: a separate, replaceable lower band in a heavier cloth. The wall tolerates Rs up to 200 to 400, so a tougher fabric costs no acoustics there.
- Wet rubbing and perspiration fastness ≥ 4 so black dye does not transfer to skin and clothes.
- Fog-machine glycol, smoke tar and dust settle in the pores and raise Rs over time [I]. No data found. Make panels removable and vacuum-cleanable, and re-measure one panel yearly.
- Water-repellent finishes help with drinks but often use fluorochemicals and can change Rs; test the finished cloth, not the grey cloth.
- Topical flame-retardant salts attract moisture and can migrate, stain or wash out in a humid room [I]. Prefer inherently flame-retardant polyester.
- Soiled fabric grows mould in this climate even when the fibre does not [I]. Add a mould test or an anti-mould finish and keep the wool dry before closing up.

## 4. Fire: correction to the reports

- [P] Taiwan's flame-retardant certification regulation (防焰性能認證實施辦法, 21 December 2023), Article 2, lists carpets, curtains, stage and studio drapes, display boards and other designated items. Wall-stretched fabric is not listed.
- [S] Interior wall finishes fall under the building code's finish-material rule (Article 88), graded by the CNS 14705 cone calorimeter and tested together with the stated substrate. A 2011 committee record discussed bringing exposed sound-absorbing wall surfaces into that rule; the current text was not opened.
- [I] So a fabric's flame-retardant label is a sensible minimum to ask of a supplier, but it does not by itself settle the building-code grade for fabric over stone wool. That is a system question for the fit-out contractor and the reviewing authority.
- [I] EN 13501-1, ASTM E84 or China's GB 8624 reports are useful evidence of quality but are not Taiwan approvals.
- The repo's existing fabric-sourcing document already says the fire rule depends on fixing and room class; this agrees with it.

## 5. Limits that are too tight or need a lab

| Limit | Problem | Replace with |
|---|---|---|
| Rs ≤ 25 "optimum" by ISO 9053-1 | Below the method's reliable range | "Insertion loss ≤ 0.5 dB, 4-layer method" (section 6) |
| Rs ± 15 % lot to lot | Equals method reproducibility | Each lot under the maximum; permeability within ± 20 % of approved sample |
| Permeability ≥ 2 000 to 4 000 mm/s at 100 Pa | No Rs ≤ 50 woven in the dataset reaches it | ≥ 750 mm/s at 100 Pa as a screen; also ask for a reading at the tester's lowest pressure |
| Weight ± 5 % | Fine for stock goods | Keep |
| Dimensional change < 1 % at 30 to 75 % RH | Too loose, wrong range | No visible sag after 48 h at ≥ 85 % RH on a tensioned frame |
| Level linearity ≤ 0.5 dB at 100 to 130 dB | Not testable by a supplier | Commissioning check only |
| Insertion loss ≤ 1.0 dB to 18 kHz | Above 10 kHz, frame and weave scattering dominate | Judge on third-octave average 1 to 10 kHz; report 10 to 18 kHz for information |

Why a lower test pressure helps [C], model Δp = a·u + b·u² with b = 137 Pa·s²/m² (median of one dataset, literature report):

| Low-speed Rs | Reading at 10 Pa | at 50 Pa | at 100 Pa | at 200 Pa | Linear guess at 100 Pa |
|---|---|---|---|---|---|
| 25 | 194 | 520 | 768 | 1 120 | 4 000 |
| 50 | 144 | 449 | 691 | 1 039 | 2 000 |
| 100 | 89 | 341 | 564 | 897 | 1 000 |
| 200 | 48 | 218 | 394 | 682 | 500 |
| 400 | 25 | 120 | 232 | 435 | 250 |

(mm/s.) The ratio between Rs 25 and Rs 50 is 1.11 at 100 Pa and 1.35 at 10 Pa. Halving or doubling b moves the Rs 50 reading at 100 Pa between 520 and 897 mm/s, so these are indicative only. ISO 9237 formally allows 50 or 500 Pa by agreement [S]; 10 to 20 Pa is outside the standard and depends on the instrument.

## 6. Acceptance tests the owner can run on samples

Ask for A3 or larger samples, ideally 1 m of full width, of each candidate.

**Without a microphone**
1. **Weigh and measure.** A 50 cm square on a 1 g kitchen scale resolves 1.6 to 2.7 % [C]; a 20 cm square only 10 to 17 %. Compare with the datasheet.
2. **Show-through.** Hold the cloth over black tissue and over bare wool under a torch at a low angle. Decides whether a backing is needed.
3. **Tension and humidity.** Stretch on a 60 cm frame the way the installer will. Leave 48 h in a closed box with a wet towel, then 48 h in a cooled room. Lay a straightedge across and measure the gap each time. Pass: no visible slack [I].
4. **Shedding.** Mount the cloth, with and without scrim, over a wool offcut; hold it face-down over black paper and tap the back 50 times. Look for fibres with a torch.
5. **Wet rub.** Rub 20 strokes with a damp white cotton cloth. Any transfer on a black fabric is a fail for the floor zone.
6. **Snag and abrasion.** Drag a zip and a key across the tensioned sample; scuff with a shoe heel.
7. **Spill and clean.** Drip water, cola and a little fog fluid; blot after 5 minutes; check the mark when dry.
8. **Flow rig (optional, about the cost of one pressure sensor).** A fan drawing air through a 100 mm sample, a differential pressure sensor with 0.1 Pa resolution across the sample, and a vane anemometer in a 40 mm throat (velocity ×6.25) [C]. At 0.1 m/s face velocity a cloth of Rs 50 shows about 6 Pa, Rs 200 about 21 Pa, Rs 400 about 41 Pa. This runs at 0.1 to 0.3 m/s, which is the particle velocity at 130 to 136 dB peak, so it reads the resistance the horn actually sees [C/I].
9. A match-flame test is not a substitute for a certificate and is not recommended as acceptance.

**With a measurement microphone**
- Set-up: one small full-range speaker, microphone 1 m away on axis, cloth on a frame at least 60 cm square placed midway, nothing else moved. Sweep with and without, alternating three times, gate out room reflections, third-octave smoothing. The spread between repeat "without" sweeps is the test's own error; expect about ± 0.3 dB [I].
- **Layer stacking.** One layer of a good cloth loses less than the error. Measure 4 layers spaced a few millimetres apart: IL_N = 20·log10(1 + N·Rs/826), so Rs = 826·(10^(IL_N/20) − 1)/N [C].

| True Rs | Loss, 1 layer | Loss, 4 layers | Rs read from 1 layer at ± 0.3 dB | Rs read from 4 layers |
|---|---|---|---|---|
| 25 | 0.26 dB | 0.99 dB | −4 to 55 | 17 to 33 |
| 50 | 0.51 dB | 1.88 dB | 20 to 81 | 41 to 59 |
| 100 | 0.99 dB | 3.43 dB | 69 to 133 | 90 to 111 |

- Pass for speaker fronts: 4-layer loss ≤ 1.9 dB averaged 1 to 10 kHz (equivalent to Rs ≤ 50). Pass for walls: 1-layer loss of fabric plus scrim ≤ 3.4 dB (Rs ≤ 400), preferably ≤ 1.9 dB (Rs ≤ 200) [C].
- Layers may not add exactly if weaves interlock or moiré; the spacing is there to limit that [I]. Not validated by measurement.
- Level check at commissioning: repeat the single-layer sweep on the real horn at two drive levels 20 dB apart; the loss should not change by more than 0.5 dB. Hearing protection is required.

## 7. Additions the template needs

1. Two-zone or two-fabric structure: speaker-front cloth, wall cloth, and an optional tougher lower band, each with its own limits.
2. Scrim line: material, colour, mass, and "fabric plus scrim" Rs limit.
3. Opacity or show-through requirement, with the backing colour stated.
4. Humidity stability by frame test at 40 to 90 % RH; fixing system must be re-tensionable.
5. Snag, pilling, wet rubbing and perspiration fastness for the floor zone.
6. Dye lot, direction, seam and spare-stock clauses (products report section 4 already has the wording).
7. Fire stated the Taiwan way: flame-retardant test report for the cloth, plus a note that the interior-finish grade is a system question.
8. Finish disclosure: any water-repellent, flame-retardant or anti-mould finish named, and all acoustic values measured after finishing.
9. Harmful-substance certificate, since skin touches the wall.
10. Every permeability figure must carry test pressure and test area; otherwise it is unusable, as the reports found with two vendor figures.
11. Minimum order, lead time and stock-supported colours, asked up front.
12. Maintenance: removable panels, vacuum cleaning, yearly re-measurement of one panel.

## 8. Not found or not verified

- A Taiwan or China lab offering ISO 9053-1 on textiles: not found.
- The CNS number for fabric air permeability and the CNS equivalent of ISO 9053: not found. CNS numbers above are search summaries, not opened standards.
- The current text of building-code Article 88 and whether stretched fabric over stone wool is graded as a finish: not opened.
- Rs of any glass tissue or spunbond scrim: not found.
- Any data on pore clogging by fog fluid or smoke: not found.
- Moisture regain values, mill minimum orders, the Martindale level for the floor zone and all pass thresholds in section 6 are trade knowledge or my proposals, not sourced.
- The two-term permeability model uses one coefficient from one paper's 24 fabrics.

## Sources opened or searched

- [P] 防焰性能認證實施辦法: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0120073
- [S] ISO 9237:1995 sample text: https://cdn.standards.iteh.ai/samples/16869/f0ace3ba89ea42719fc919d2accf3738/ISO-9237-1995.pdf
- [S] GB/T 5453-2025: https://codeofchina.com/standard/GBT5453-2025.html
- [S] GB/T 25077-2010: https://www.chinesestandard.net/Related.aspx/GBT25077-2010
- [S] ISO 9053-1:2026: https://www.iso.org/standard/90718.html
- [S] ASTM D737-18(2023): https://store.astm.org/d0737-18r23.html
- [S] Standards-bureau textile listings (CNS 12915, 1493, 1499, 15103 to 15106): https://www.bsmi.gov.tw/wSite/public/Data/f1389938105976.pdf
- [S] Taipei flame-resistant wall-covering rule citing CNS 14705: https://www.laws.taipei.gov.tw/lawatt/Law/A040100121006000-20110518-1000-001.pdf
- [S] Building-code committee record, 2011: https://www.nlma.gov.tw/uploads/files/dec1ab3e7e08ac35aadc479036ced723.pdf