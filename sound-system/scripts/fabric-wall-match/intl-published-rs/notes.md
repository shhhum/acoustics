# Working notes: international fabrics with PUBLISHED airflow resistance near Rs 400-1500 Pa.s/m

Date: 2026-12-23. Role: desk research agent (Claude, Fable 5.2), workflow "fabric-wall-match", task "intl-published-rs".
Target: wall facing that matches the presented wall = Rs ~900 (window 600-1200) Pa.s/m, ~0.3 kg/m2, >=160 cm wide, ~65 m.
Nothing measured, no supplier contacted. No git commands run.

Labels: [P] = I read the maker's page / PDF text itself. [S] = search-result summary only, page not opened.
[C] = my arithmetic. [I] = inference.
Method for PDFs: the web-fetch tool returned the PDF as binary; I ran `pdftotext -layout` on the copy the tool
saved and grep'd the report lines (fabric type, material, mass, thickness, Rs). So [P] on a lab report means the
report's own text. Kvadrat product pages were read through the fetch tool's page summary (small model) - the airflow
figure is quoted, but width/weight/composition are NOT rendered there, so those come from the technical sheet PDF
where I could open it, otherwise from a search summary [S].

Conversions used [C]: g/m2 = (g per linear metre) / (width in m). Linear-flow equivalent air permeability
v[mm/s @100 Pa] = 100000 / Rs (estimate only; real fabrics are not linear at 100 Pa - report 60 section 3).

## 1. In or near the window (600-1200), sorted by fit

| Fabric (maker) | Rs Pa.s/m | Source of Rs | Fibre | g/m2 | mm | Width | Fire (as published) | v est. mm/s @100 Pa [C] |
|---|---|---|---|---|---|---|---|---|
| Sense (Ludvig Svensson) | 623 | Mueller-BBM ISO 354 report quoting ISO 9053-1 [P] | 100 % Trevira CS | 345 (report), 330 (page) | 0.84 | 300 cm [P] | EN 13501-1 B-s1,d0; DIN 4102 B1; NF M1; BS 5867-2 B; NFPA 701 [P] | 161 |
| Punkto (Kvadrat, curtain) | 631 (592-660) | Mueller-BBM report AF 8083 (report 56) + product page [P] | 100 % Trevira CS | 337 | 0.78 | ~300 cm [S]; 1,020 g/lin m -> 340 g/m2 [C] | EN 13501-1 B-s1,d0; DIN 4102 B1; BS 5867-2 B; JIS L 1091 A-1 D [P] | 158 |
| Unix II (Kvadrat, curtain) | 636 | product page [P]; no lab report opened | recycled polyester FR [P/S] | 420 g/lin m / 1.5 m = 280 [C][S] | - | 150 cm [S] | DIN 4102 B1; EN 13773 cl.1; NF M1; JIS L 1091 A-1 D; BS 5867-2 B; NFPA 701 [P] (EN 13501 not listed) | 157 |
| Crisp (Gabriel, upholstery) | 720 (696/723/740) | Mueller-BBM M104146/52, ISO 9053-1 [P] | 93 % NZ wool / 7 % polyamide (reseller page [P]) | 327 | 0.81 | not found | EN 1021-1/2 only on reseller page | 139 |
| Remix Flow (Kvadrat, curtain) | 722 (556/679/930) | Mueller-BBM report AF 8110 [P] | 95 % recycled PES FR / 5 % PES FR | 256 | 0.54 | not found | EN 13501-1 B-s1,d0; DIN 4102 B1; BS 5867-2 B; JIS L 1091 A-1 D [P] | 139 |
| Melu Acoustic (Kvadrat, curtain) | 747 | technical sheet T 7915 "747 Pa s/m EN 29053" [P] | 100 % Trevira CS filament, jacquard | 700 g/lin m / 3.2 m = 219 [C] | - | ~320 cm [P] | EN 13501-1 B-s1,d0; DIN 4102 B1; GB 8624 B1; JIS L 1091 A-1 D; ASTM E84 A unadhered; NFPA 701 [P] | 134 |
| Still (Kvadrat, upholstery chenille) | 770 | Mueller-BBM M100827/194 [P] | 100 % Trevira CS | 456 | 1.4 | ~140 cm [S] | EN 13501-1 B-s1,d0; DIN 4102 B1; ASTM E84 A unadhered; BS 5867-2 B [P] | 130 |
| Canvas 2 (Kvadrat, upholstery) | 849 (page) vs 559 (2012 report "Canvas") | product page [P]; report M100827/07 [P] - DISAGREE | 90 % new wool / 10 % nylon | 323 | 0.72 | ~140 cm [S] | ASTM E84 A adhered+unadhered; EN 13501 B-s2,d0 only with treatment [P] | 118 / 179 |
| Alle (Kvadrat, upholstery) | 868 (847/864/893) | Mueller-BBM B100827/269, ISO 9053-1 [P] | 92 % new wool worsted / 8 % nylon | 470 (report); 680 g/lin m / 1.4 = 486 [C] | 1.34 | ~140 cm [P] | ASTM E84 A adhered+unadhered; BS 5852 p1; no EN 13501 [P] | 115 |
| Steelcut Trio 3 (Kvadrat, upholstery; named on Kvadrat's panel-fabric page) | 910 | product page [P]; no lab report opened | 90 % new wool worsted / 10 % nylon [S] | 770 g/lin m / 1.4 = 550 [C][S] | - | ~140 cm [S] | ASTM E84 A unadhered; EN 13501 B-s2,d0 with treatment [P] | 110 |
| Twin Stripe dense stripe (Kvadrat, curtain) | 957 (827-1116) | report 56 [P] | 61 % PES FR / 39 % PES | 247 | 0.53 | - | - | 104 |
| Hafnon (Kvadrat, mohair velvet) | 1011 | product page [P] | mohair pile on cotton base | - | - | - | BS 5852, EN 1021 only; Martindale 20,000 | 99 |
| Steelcut 3 (Kvadrat) | 1014 (page) vs 1349 (2006 report "Steelcut") | page [P]; report M60 836/18 [P] - DISAGREE | 90 % new wool / 10 % nylon | 636 (2006 report) | 1.5 | ~140 cm [S] | ASTM E84 A unadhered [P] | 99 / 74 |
| Balder 3 (Kvadrat) | 1243 | page + report M60 836/85 (Balder 2) [P] | 68 % wool / 26 % cotton / 6 % polyamide | 503 | 1.14 | - | - | 80 |
| Broken Twill Weave (Kvadrat) | 1359 (1351/1358/1368) | Mueller-BBM report AF 1352 [P]. Product page shows "355 Pa s/m" = the report's MASS (355 g/m2) -> page figure looks like a data-entry error [I] | 100 % post-consumer recycled polyester | 355 | 0.78 | - | ASTM E84 A; EN 13501 B-s2,d0 with treatment [P] | 74 |
| Twilight (Kvadrat, dim-out) | 1374 | report M100827/83 [P] | 59 % PES FR / 41 % PES dim-out | 328 | 0.6 | - | - | 73 |
| Absorber CS (Gerriets) | approx. 1,380 | Gerriets collection card 10.2, "DIN EN 29053" [P] | 100 % Trevira CS | 560 | - | 180 cm | DIN 4102 B1; EN 13501-1 B-s1,d0; EN 13773; NFPA 701; BS 5867-2 C [P] | 72 |
| Art. 10936 (Zimmer + Rohde) | 1421 | Mueller-BBM ISO 354 report [P] | 100 % PES FR | 342 | - | - | - | 70 |
| Savoy (Gabriel) | 1428 (1396/1427/1462) | Mueller-BBM B104146/66 [P] | 100 % PES | 403 | 1.55 | - | - | 70 |

Price points found: Gerriets Absorber CS GBP 54.60 /m net (UK shop [P]), EUR 61.70 /m net (AT shop [S]); sold in whole
pieces only, packaging unit 50 m, piece lengths ~40-50 m [P]. Kvadrat Steelcut Trio 3 at a French reseller EUR 135 /m,
1 m minimum [S]. No price found for Sense, Punkto, Melu Acoustic, Remix Flow, Unix II.

## 2. Below the window (lower-Rs alternatives, 150-600) - all [P] unless marked

Kvadrat lab reports (pdftotext): Clara 151 [S], Arda 165 (579 g/m2, 2.27 mm), Forestview 178 (549, 1.64),
Firo 183 (475, 1.58), Hallingdal 65 182 (page), Coda 2 200 (591, 2.17), AB6 209, Tonus 3/4 233 (502, 1.99),
Vidar duo 248 (522, 1.70), Re-wool 2 258 (page), Keiga 335 (545, 1.77), Casera 360 (161, 0.39; 90 % rPES FR),
Divina 3 / Divina Melange 3 / Divina MD 380 (pages), Remix 388 (2011-era report; page for Remix 3 says 465),
Colline 409 (463, 2.2), Nalia by Sahco 469 (690, 2.38), Ara 486 (367, 1.01), Tonica 487 (468, 0.98),
Fiord 2 484 (report 56), Melange Nap 521 (312, 0.9), Atlas 554 (286, 0.58), Canvas 559 (see above).
Regos 119 (692 g/m2, 3.54 mm - the only ~3 mm-thick fabric with a published Rs that I found; far below the window).
Gabriel: Focus/Focus Melange 498 (100 % wool, 444 g/m2, 1.20 mm), Uptown "Design 2379.2380" 508 (100 % post-consumer
rec. PES, 328 g/m2, 1.15 mm), Mica 348 [S], Bond 367 [S], Renewed Loop 271 [S], Cura 237 [S], Twist 146 [S], Soul 94 [S].
Svensson: Prism - ISO 354 report opened [P] (100 % Trevira CS, 265 g/m2); Rs 448 and 0.66 mm are from the search summary [S].
Zimmer + Rohde art. 10911: 300 (100 % PES FR, 315 g/m2).
Kvadrat Basel: page says "180-1134 Pa s/m" [P]; a search summary of the technical sheet says "180-2056 depending on
colour" [S] - a colour-dependent range, unusable without the per-colour report.

## 3. Above the window (>1500) - for the record
Byram 1522 (mohair, 612 g/m2, 3.15 mm), Sisu 1677 (page), AB3 1822, Highlight 2073 (page), Relate 2241 (report 56),
Raas 2609, Patio 3086, Creation Baumann Dimmer 3250 [S], Two 3876, Gerriets Clivia 600 velour ~16,137 [S],
Vescom Elba (acrylic-coated) > 40,000 [S].

## 4. Negative results
- Camira: reports are ISO 10534-2 absorption on foam only; no Rs or permeability for any fabric (search, [S]).
- Creation Baumann: comparison chart and acoustic folders opened [P] - alpha_w curves only, no Rs. Only Dimmer (3250) has
  a published flow-resistance report [S]. The "ADV" folder prints "Flow resistance: 1421" beside a fabric called SECRET [P]
  (text layer garbled; another summary gave 310 and 664 for other fabrics [S]) - not usable without a clean read.
- Vescom: only ISO 354 reports; one coated fabric > 40,000 [S]. No wall/upholstery Rs.
- Gerriets: Woolserge, Woolserge Office, Absorber Light, Molton cards opened [P] - alpha_w only, no Rs. Only Absorber CS
  carries Rs. Stage velour Clivia 600 ~16,137 [S].
- Maharam, Guilford of Maine / Duvaltex, Texaa: no Rs, rayl or cfm figure found in this search (Texaa Aeria permeability
  already in report 56).
- Kvadrat: no airflow report or page figure found for Molly 2 or Vidar 4 (Vidar duo found). Kvadrat's "Acoustics textile
  collection" (Retwins, Tacti, Casa Time, Airfield...) publishes no Rs figures on the page [P].
- Could not open: kvadrat technical sheets T 1083 / T 1222 / T 7914 (404), scandinavia-design.fr (403), archiexpo (403),
  architonic (empty), gerriets.com/en acoustic category (404), ludvigsvensson.cdn.storm.io (DNS; the same files opened on
  ludvigsvensson.cdn-norce.tech).
- No fabric with BOTH ~3 mm thickness and Rs 600-1200 was found. Published fabrics in the window are 0.5-1.4 mm.
- Taiwan/Greater China: no Taiwan distributor surfaced today for Gabriel, Gerriets, Svensson or Zimmer + Rohde. Gabriel has
  a Greater-China subsidiary (Beijing, branches Shanghai / Guangzhou) [S]. Gerriets' US site lists China among its
  subsidiary/distributor countries [S]. Kvadrat: a Taiwan/Hong Kong market manager is named in a 2020s press article [S];
  report 54 records O&D as self-stated agent - not re-verified here.

## 5. Caveats
- Kvadrat product-page airflow figures disagree with older lab reports for Canvas (849 vs 559), Steelcut (1014 vs 1349),
  Remix (465 vs 388), and Broken Twill Weave (355 vs 1359). Treat any page-only figure as +/- 40 % until the current
  report for the current article is in hand.
- Sample-to-sample spread inside one report is large for open weaves: Remix Flow 556-930, Twin Stripe 827-1116.
- Rs is colour-dependent in at least one article (Basel).
- Wool upholstery is 140 cm wide (< 160 cm target) and reaches EN 13501 class B only "with treatment"; hygroscopic fibre
  (report 56 section 4: wool needs stabilising in stretch systems). Taipei humidity makes this a real risk [I].
- Melu Acoustic is semi-transparent (light transmission 16-36 % [P]): the rockwool would show; a black scrim behind adds Rs.
- None of the fire classes above is a Taiwan flame label (report 54).

## 6. Queries used (no personal or project names)
- Kvadrat "sAirflow" OR "airflow resistance" ISO 9053-1 Mueller-BBM report Divina Hallingdal Remix Steelcut Tonus pdf
- kvadrat-downloadcenter.azurewebsites.net sairflow.pdf airflow resistance upholstery wool
- kvadrat-downloadcenter sairflow "Hallingdal" / "Divina" / "Vidar" OR "Molly" OR "Sisu" OR "Basel" OR "Steelcut Trio"
- Kvadrat "SAirflow.pdf" ... "Trevira CS" OR "polyester" ...; kvadrat.dk products "Airflow" "Pa s/m" (several variants)
- Kvadrat "panel fabrics" acoustic panel textile "Airflow" Pa s/m width 170 cm
- Kvadrat width/weight queries for Alle, Still, Punkto, Remix Flow, Melu Acoustic, Unix II, Steelcut Trio 3; price query
- gabrielfabrics.com productmedia "airflow-resistance" pdf; Gabriel ... Europost/Step/Select/Atlantic/Chili/Medley/Tonal/Obika
- Gabriel Crisp composition width; Gabriel distributor Taiwan / Hong Kong / China
- Camira "airflow resistance" Blazer/Synergy/Main Line/Xtreme/Oxygen
- Creation Baumann "Stroemungswiderstand" OR "airflow resistance" (two variants)
- Gerriets molton / Wollserge / Buehnenvelours "Stroemungswiderstand" (EN + DE); Gerriets Absorber CS price; Gerriets Taiwan/China dealer
- Svensson "airflow resistance" ISO 9053 Sense/Soft/Rami/Zen; Svensson Sense width weight
- Vescom upholstery OR curtain "airflow resistance"; Maharam OR "Guilford of Maine" OR Texaa "airflow resistance" OR "air permeability"
- Kvadrat Taiwan distributor (EN + Traditional Chinese)

## 7. Source URLs
Kvadrat lab reports (all https://kvadrat-downloadcenter.azurewebsites.net/api/downloadcenter/assets/...):
969408-661dda38/AF_2223_SAirflow.pdf (Steelcut) | 967496-661ddab0/AF_1221_SAirflow.pdf (Canvas) | 969348-661dda38/AF_8482_SAirflow.pdf (Balder 2)
967981-6631b300/AF_1293_SAirflow.pdf (Melange Nap) | 105944-661df748/AF_1217-sairflow.pdf (Colline) | 105932-66e8fb00/AF_1310-sairflow.pdf (Atlas)
105940-66fbd360/AF_1005-sairflow.pdf (Coda 2) | 969401-66fb9f58/AF_2953_SAirflow.pdf (Tonica) | 105938-672994bc/AF_1280-sairflow.pdf (Floyd Screen 160)
968494-66d3d2d4/AF_2968_SAirflow.pdf (Remix) | 1027236-66e8d2b0/AF_1016_SAirflow.pdf (Alle) | 259031-669f2afc/AF_1350_SAirflow.pdf (Ara)
105957-678f1ecc/AF_7913-sairflow.pdf (Raas) | 969399-674bcd34/AF_1110_SAirflow.pdf (Tonus 3) | 1125924-6a276248/AF_5567_Sairflow.pdf (Aven <10)
105956-6732d194/AF_7917-sairflow.pdf (Still) | 1104710-69f0102c/AF_5545_Sairflow.pdf (Set In 54) | 1108208-69f00e10/AF_1071_Sairflow.pdf (Casera)
1071465-6716f0dc/AF_8110_SAirflow.pdf (Remix Flow) | 1113990-69f009d8/AF_600779_SAirflow.pdf (Keiga) | 1000416-673bf06c/AF_7109_Sairflow.pdf (Two)
1002019-67aab100/AF_13031_SAirflow.pdf (Arda) | 1124343-69f976bc/AF_8484_SAirflow.pdf (Vidar duo) | 1115189-69f00708/AF_1074_SAirflow.pdf (Forestview)
1108148-69f00e4c/AF_13035_SAirflow.pdf (Regos) | 969353-66fb9f58/AF_8076_SAirflow.pdf (Byram) | 1115311-69f00708/AF_600784_SAirflow.pdf (Nalia)
1121939-69f0012c/AF_600795_SAirflow.pdf (Firo) | 105960-6704afe4/AF_5801-sairflow.pdf (Air 4) | 1001890-66babc04/AF_7105_Sairflow.pdf (AB3)
1001887-673bf06c/AF_7117_Sairflow.pdf (AB6) | 967987-674bcd34/AF_1295_SAirflow.pdf (Patio) | 985877-6732b790/AF_7403_SAirflow.pdf (Twilight)
967494-66fb9fd0/AF_1352_SAirflow.pdf (Broken Twill Weave) | 985499-67297d10/AF_5287_SAirflow.pdf (Ginger 33)
1088598-6717aa7c/T_1016_STechnical-Specifications.pdf (Alle sheet) | 1106366-69f40038/T_7915_STechnical-specifications.pdf (Melu Acoustic sheet)
Kvadrat product pages: https://kvadrat.dk/products/N for N = 1000, 1005, 1016, 1083, 1110, 1200, 1213, 1219, 1221, 1222, 1293, 1310,
1352, 2223, 2953, 2965, 2968, 5293, 7833, 7914, 7915, 7917, 8083, 8110, 8482; https://www.kvadrat.dk/en/products/upholstery/8088-sisu ;
https://www.kvadrat.dk/en/products/upholstery/8076-byram ; https://www.kvadrat.dk/en/products/curtains/5542-unix-ii ;
https://www.kvadrat.dk/da-dk/produkter/curtains/7091-highlight ; https://kvadrat.dk/en/our-panel-fabrics ;
https://kvadrat.dk/en/kvadrat-acoustics/kvadrat-acoustics-textile-collection
Gabriel: https://gabrielfabrics.com/productmedia/nrwbfacw/crisp-airflow-resistance-060420.pdf ;
https://gabrielfabrics.com/productmedia/0qhddnmt/savoy-airflow-resistance-101023.pdf ;
https://asia.gabrielfabrics.com/productmedia/h2djbjpl/uptown-airflow-resistance-en-iso-9053-1-240425.pdf ;
https://gabrielfabrics.com/productmedia/nmqi4ajn/focus-airflow-resistance-130821.pdf ;
https://www.martela.com/furniture/materials/fabrics/upholstery-fabrics/gabriel/crisp ; https://gabriel.dk/gabriel-asia-pacific [S]
Svensson: https://ludvigsvensson.cdn-norce.tech/a93e84f2-e248-4253-9635-c3c71fd8234c (Sense report) ;
https://ludvigsvensson.cdn-norce.tech/57a69d0f-dc9f-49a1-a715-5b487721490e (Prism report) ;
https://live.ludvigsvensson.com/en/interior-textiles/product/sense-6845
Gerriets: https://strapi.gerriets.com/uploads/Gerriets_Collection_10_2_Akustikgewebe_ABSORBER_CS_0ca37c2f33.pdf ;
https://www.gerriets.com/gb/shop/absorber-cs-1A54001 ;
https://strapi.gerriets.com/uploads/Gerriets_Collection_10_1_Akustikgewebe_Akustikvorhaenge_cdfa414642.pdf ;
https://cdn.shopify.com/s/files/1/1037/9682/files/Absorber_Light_card.pdf ;
https://stagetech.it/wp-content/uploads/2020/12/gerriets-gmbh-akustik-woolserge-office.pdf
Zimmer + Rohde: https://www.zimmer-rohde.com/zertifikate/10936_DIN%20ISO%20354.pdf ; https://www.zimmer-rohde.com/zertifikate/10911_sound%20absorbing.pdf
Creation Baumann: https://creationbaumann.com/app/uploads/2023/02/Acoustc-fabrics-Comparison-chart.pdf ;
https://creationbaumann.com/app/uploads/2023/01/CreationBaumann-Folder-ADV-EN.pdf ;
https://dp-assets-new.s3.amazonaws.com/assets/54097702/Stroemungswiderstand_Dimmer_en.pdf [S]
