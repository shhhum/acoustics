# Felt / nonwoven route to the slide fabric (3 mm, Rs 900 Pa.s/m, 0.3 kg/m2) - working notes

Date: 2026-12-23. Author: research agent (Claude Fable 5.2), desk research only. Nothing measured, no supplier contacted.
Labels: [P] page or PDF text read by me (PDFs fetched, text extracted with pdftotext). [S] search-result summary only.
[E] my estimate, formula given. [I] inference.
Units: Rs = specific airflow resistance, Pa.s/m = MKS rayl = N.s/m3. sigma = resistivity, Pa.s/m2. Rs = sigma x thickness.

## 1. Published / measured values found

### Thin flow-resistive scrims and acoustic fleeces
| Product | Fibre | g/m2 | mm | Rs Pa.s/m | Width | Source |
|---|---|---|---|---|---|---|
| Freudenberg SoundTex (C 1986 SP/WP) | cellulose + glass, resin binder | 63 | 0.27 | **190** ("sound impedance 190 Ns/m3", distributor sheet, not Freudenberg's own) | 1800 mm max | Rs: [P] https://www.decorativeceilingtiles.net/content/soundtex-acoustical-padding.pdf ; weight/thickness/width/fire (DIN 4102 B1, GB 8624 certificate on request): [P] Freudenberg TDS rev. 07/2011 https://cdn.shopify.com/s/files/1/0745/8077/files/Soundtex_gegevens.pdf |
| Lantor AVA100 | viscose + synthetic, chemically bonded, black | 50 | 0.15 | **267** (DIN EN 29053); air permeability approx. 850 l/m2/s (EN ISO 9237) | 170 cm max | [P] https://cdn.shopify.com/s/files/1/0745/8077/files/Lantor_AVA100.pdf (2014 sheet); EN 13501 B-s1,d0 |
| Fibertex FiberAcoustic 75 | 100 % FR polyester, hot-melt glue one side | 75 | 0.3 | **250** ("acoustic impedance", no test standard named) | 600 / 1200 mm | [P] https://www.fibertex.com/sites/fibertex.com/files/2024-04/FiberAcoustics%20sample%20book_EN.pdf |
| Fibertex FiberAcoustic 450 | 100 % FR polyester, needled with surface meltdown | 450 | 2.5 | **600** (data sheet 2013 and sample book 2024); **800** in an older brochure for "FR PET 451" | black 600 / 1200 mm; white 1150 mm; 40 m rolls | [P] 600: https://cdn.shopify.com/s/files/1/0660/2023/files/PDS_FiberAcoustic_450.pdf and sample book above; [P] 800: https://cdn.shopify.com/s/files/1/0660/2023/files/Brochure_FA450z.pdf |
| Fibertex FiberAcoustic 200 / 200-M | 100 % FR polyester, black | 200 | 3.5 / 2 | not published | 600 / 1200 mm | [P] https://fibertex.com/products/acoustics/fiberacoustic-200 |
| Precision Fabrics Nexus BC765, EB750-100B | not stated | not stated | not stated | "750 rayls +/-150 after molding" (ISO 9053) - an automotive spec they meet | not stated | [P] https://precisionfabrics.com/acousticfabrics |
| BOPP AM stainless mesh | steel | - | - | up to "900 Rayl-MKS" (electronics meshes, not a wall material) | - | [P] https://www.bopp.com/media/p0datfgw/web_en.pdf |
| Saati Acoustex polyester mesh | PET monofilament | - | - | about 12 to 255 MKS rayl in the 2018 table | - | [S] https://marianinc.com/wp-content/uploads/2024/09/SAATIFIL-ACOUSTEX-RANGE_6.pdf |

Spunbond sheets measured in a paper (Materials 2022, 15, 3840, doi 10.3390/ma15113840, full text read via PubMed Central [P]).
NOTE: measured at 4 cm/s with a KES-F8 permeability tester, not ISO 9053-1 at 0.5 mm/s, so values are probably higher than an ISO figure would be [I].
| Code | Fibre | g/m2 | mm | Rs Pa.s/m |
|---|---|---|---|---|
| RW2100 | PP | 100 | 0.58 | 177 |
| 3501BD | PET | 50 | 0.19 | 202 |
| 3A01A | PET | 100 | 0.39 | 336 |
| 3701B | PET | 70 | 0.24 | 376 |
| 3A51AD | PET | 152 | 0.45 | 528 |
| RW2250 | PP | 250 | 0.82 | 1350 |
Makers not named in the paper; the codes were not found in a Toyobo search (negative).

### Thermobonded / compacted PET nonwoven sheets (patent examples, measured by the applicant)
US 7,749,595 B2 "Thermoformable acoustic sheet" (INC Corp / Zephyros) [P] https://patents.google.com/patent/US7749595B2/en . Thickness not stated in the part read.
| Example | Build | g/m2 | Rs mks rayl |
|---|---|---|---|
| 2 | 50 % 6 den + 50 % 4 den adhesive | 700 | 300-400 |
| 3 | 30 % 6 den + 70 % 4 den adhesive PET | 600 | 700-850 |
| 5 | 50 % 6 den + 50 % 2 den bico | 600 | 450-600 |
| 6 | 50 % 3 den + 50 % 2 den | 600 | 550-750 |
| 7 | 250 g/m2 web (4 den / 2 den bico) + 100 g/m2 spunbond PET facing | 350 | 700-900 |
| 8 | 180 + 300 g/m2 webs, 2 den bico rich | 480 | 900-1100 |
| 9 | 180 + 250 g/m2 webs | 430 | 700-900 |

### PET and cotton felts, measured resistivity (literature)
- Yang, Saati, Horoshenkov et al., Textile Research Journal 89 (2019) 3342 [P] https://eprints.whiterose.ac.uk/142018/1/Accepted%20version.pdf :
  multi-component PET nonwovens, mean fibre 15.94 um, 465-508 g/m2, pressed to 10-27 mm; measured (AFD300, ISO 9053) sigma 4,108 (16.9 kg/m3) to 20,474 (44.6 kg/m3) Pa.s/m2.
  Their fitted law, Eq. 10: sigma = 1.3395e-8 x rho^1.565 / d^2 (rho kg/m3, d m), stated error 6.8 %.
- Tran, Perrot, Panneton et al., Int. J. Solids Struct. 296 (2024) 112840 [P, ar5iv HTML] https://ar5iv.labs.arxiv.org/html/2309.09388 :
  needled + thermobonded PET felt B1 141 kg/m3, 10.3 mm, fibre 23.6 um: sigma **52,018 +/- 4,732** Pa.s/m2 measured (ISO 9053-1, 0.5 mm/s).
  PET felt B2 344.9 kg/m3, 4.3 mm, 24.3 um: model 246,602 (the measured cell was cut off in the text I got).
  Cotton shoddy felts: 56.9 kg/m3 -> 28,684; 72.4 -> 45,716; 103.5 -> 76,479; 184.8 kg/m3 (5.9 mm, 13.7 um) -> 235,845 +/- 105,324.
- Check of Eq. 10 outside its fitted range [E]: B1 predicted 55,500 vs measured 52,018; B2 predicted 212,000 vs their model 246,600. So the law holds to about +/-15 % up to 345 kg/m3.

### 3D spacer mesh
Chen, Shou et al., AUTEX Research Journal 21 (2021) [P] https://ira.lib.polyu.edu.hk/bitstream/10397/88318/1/10.2478_aut-2020-0013.pdf :
PET warp-knitted spacers 2.56-2.91 mm, 247-485 g/m2: air permeability 1,960 to 3,111 mm/s at 100 Pa (20 cm2).
Converted (linear, v = 1e5/Rs, upper bound only): Rs <= 32 to 51 Pa.s/m. **Far too open; needs a resistive layer behind.**

### Wool
- Kvadrat Divina 3 / Divina MD (milled, felt-like 100 % new wool, 840 g/lin.m at 150 cm = 560 g/m2 [E: 840/1.5]): **380 Pa.s/m** (EN 29053 / EN ISO 9053-1).
  [P] https://kvadrat.dk/products/1200 and https://innes.co.uk/cdn/shop/files/Kvadrat_Divina_3_Technical_Specifications.pdf . A search summary also quoted 678 for a "Divina 3" sheet [S, unresolved].
- Kvadrat Tonica: 487 Pa.s/m at 468 g/m2, 0.98 mm (Mueller-BBM 2010) [S].
- Kvadrat Twin Stripe (PET curtain, Mueller-BBM B100827/277, 2023) [P] https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/1029655-67243224/AF_5513_SAirflow.pdf :
  174 g/m2 / 0.59 mm band = 11 Pa.s/m; 247 g/m2 / 0.53 mm band = 1116 and 827 (samples 4, 5). Shows a 0.25 kg/m2 half-millimetre woven can sit at 800-1100.
- **3 mm wool design felt (0.9-1.2 kg/m2): no measured Rs or resistivity found** (negative). Estimate [E] with Eq. 10, 24 um fibre, 333 kg/m3: sigma about 206,000, Rs about 620 Pa.s/m at 3 mm (range 450-800 for 0.9-1.2 kg/m2). Extrapolated from PET data to wool; treat as order of magnitude.

## 2. What a 3 mm felt gives (answer to a and b)
Estimate [E], Eq. 10, Rs = sigma(m/t, d) x t, t = 3 mm:

| fibre diameter | 200 g/m2 | 300 g/m2 | 450 g/m2 | 600 g/m2 | 1000 g/m2 |
|---|---|---|---|---|---|
| 8 um (microfibre, about 0.7 dtex) | 449 | **847** | 1598 | 2506 | 5574 |
| 12 um (about 1.5 dtex) | 200 | 376 | **710** | **1114** | 2477 |
| 16 um (about 3 dtex) | 112 | 212 | 399 | **627** | 1394 |
| 24 um (about 6 dtex; wool about this) | 50 | 94 | 178 | 278 | **619** |

Anchor: Fibertex FA450 (180 kg/m3, 2.5 mm) predicts 443 at 16 um vs published 600 (surface meltdown adds resistance) - same order.
Script (python): `sig=lambda rho,d:1.3395e-8*rho**1.565/d**2; Rs=sig(m_gsm/3.0,d)*0.003`.

Reading: an ordinary needle-punched PET felt at 3 mm and 0.3 kg/m2 (3-6 dtex) is about 100-200 Pa.s/m - in the "lower-Rs alternative" class, not the slide fabric.
Rs 600-1200 at 3 mm needs one of: microfibre (<= 1 dtex) at 0.3 kg/m2; 1.5-3 dtex at 0.45-0.6 kg/m2; a calendered / singed / melted skin; or about 1 kg/m2 of wool.
So "3 mm, 900, 0.3 kg/m2" is only met together by a microfibre felt or a felt with a densified skin. The three numbers on the slide do not describe a common catalogue felt.

## 3. Two-layer facing (answer to c)
Series resistances add (thin layers in contact, linear regime) [I, standard]. Options from published values:
- open decorative cloth (Rs 50-200) + 3 x Lantor AVA100 (801) or 4 x SoundTex (760) or 3 x FiberAcoustic 75 (750): works on paper, but three or four plies is clumsy.
- open cloth (about 100-300) + one FiberAcoustic 450 (600; 2.5 mm, 0.45 kg/m2) = about 700-900, total about 3 mm and 0.65-0.75 kg/m2. Closest published single-backer route. Width 1.2 m max in black, so it goes behind the cloth panel by panel.
- Kvadrat Divina 3 (380) + 2 x AVA100 (534) = about 914; Tonica (487) + AVA100 (267) = about 754.
No single thin scrim with a published Rs of 600-1200 and a published Asian stockist was found (negative). Thin scrims cluster at 190-270.

Asia availability:
- Freudenberg Performance Materials has two Taiwan companies: Freudenberg & Vilene Nonwovens (Yang-Mei, Taoyuan) and Freudenberg Far Eastern Spunweb (Dayuan, Taoyuan) [P] https://www.freudenberg-pm.com/en/company/locations/taiwan ; and Suzhou / Shanghai in China [S]. The page does not say they stock SoundTex. SoundTex contact on the 2025 flyer is soundtex.building@freudenberg-pm.com (Weinheim) [P]. Flyer lists Hong Kong, Incheon, Tan Son Nhat airports as references [P].
- Fibertex: brochure says manufacturing in Denmark, Malaysia, Czech Republic [S]; site has a "Far East" region selector and China subsidiary page [P]; no named Asian reseller found.
- Chinese-language searches for SoundTex resellers and for flow-resistance data on 吸音无纺布 / 吸音纸 returned nothing usable (search tool is US-based). Pyrotek Sorbertextile P44FR (160 g/m2, 0.37 mm, 1.2 m) has Chinese-language sheets but no Rs figure [S].

## 4. Does 0.3 vs 1 kg/m2 matter (answer to d)
Mechanism: a limp permeable sheet is a resistance Rs in parallel with its mass reactance j.omega.m (air goes through it or it moves with the air). The parallel model is used and checked against impedance-tube data in Materials 2022, 15, 3840 [P] and is the basis of Pieren, Textile Research Journal 82 (2012) 864 [S].
Corner frequency f = Rs / (2.pi.m) [E]: below it the sheet moves and its resistance is bypassed; above it the sheet is effectively still and the full Rs acts.
- m 0.3: Rs 600 -> 318 Hz, 900 -> 477 Hz, 1200 -> 637 Hz.
- m 1.0: Rs 600 -> 95 Hz, 900 -> 143 Hz, 1200 -> 191 Hz.
So at Rs 900 the heavier facing is "fully resistive" from about 150 Hz instead of about 500 Hz: it adds resistance in 150 Hz - 1 kHz, where the wall is already over-damped by the facing (more reflection there), and it shifts the low end. This agrees in direction with the project's model result quoted in the task. Yes, it matters, between about 100 Hz and 1 kHz; above 1 kHz both behave the same.
Caveat [I]: the formula assumes a free limp sheet. A fabric stretched tight against 40 kg/m3 rockwool is restrained by the wool and by the track every panel; a restrained sheet behaves like the high-mass case (resistance acts at all frequencies). The same paper found that suppressing sheet vibration changes absorption by more than 0.2 at the peak. So the real wall is probably closer to the heavy / no-motion curve than the 0.3 kg/m2 limp curve, whichever fabric is bought.

## 5. Negative results
- No Freudenberg document with an Rs figure for SoundTex; only a US distributor sheet (190).
- No measured Rs or resistivity for 3 mm wool design felt, or for 9-12 mm PET acoustic panels as sold (only research felts).
- Owens Corning / Ahlstrom / Lydall / Johns Manville acoustic veil: no datasheet with Rs found; a patent summary mentions veils above 45 rayl only [S].
- tenowo Zetacoustic: no Rs found.
- Pages that refused the fetch: baubook.at (401), empa.ch poster (403), iris.unicampania.it Berardi wool paper (403), iris.poliba.it (403), core.ac.uk (403), pmc.ncbi.nlm.nih.gov direct (browser check).
- Fibertex FiberAcoustic 200 / 200-M (3.5 / 2 mm, 200 g/m2): Rs not published.

## 6. Queries used (no personal or project names)
Freudenberg SoundTex specific airflow resistance datasheet; SoundTex Rayl / Ns/m3; needle punched polyester felt airflow resistivity 3 mm; wool felt airflow resistivity design felt 3 mm; warp knitted spacer fabric airflow resistivity / air permeability; acoustic nonwoven facing airflow resistance rayls scrim; tenowo Zetacoustic flow resistance; Akustikvlies Stroemungswiderstand Pa s/m; Kvadrat Divina / Tonica airflow resistance; PET acoustic felt panel airflow resistivity; Fibertex FiberAcoustic 451 800 Ns/m3; Pieren thin woven fabrics limp mass; SoundTex 吸音纸 科德宝 流阻; SoundTex 吸音不織布 台灣; Saati Acoustex rayls; 聚酯纤维吸音板 流阻率; 穿孔板 背贴 吸音无纺布 流阻; Freudenberg SoundTex Asia contact; Berardi sheep wool flow resistivity; Fibertex distributor Asia; Toyobo spunbond 3A01A.
