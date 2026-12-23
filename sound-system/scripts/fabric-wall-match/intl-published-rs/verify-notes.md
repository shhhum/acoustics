# Verification notes - international fabrics with published Rs

Date: 2026-12-23. Author: Claude (adversarial verifier pass on `notes.md` in this folder).
Method: desk check only. Each cited PDF was re-downloaded by web fetch and its text layer read with
`pdftotext -layout`; product pages were re-fetched; gaps were re-searched. Nothing measured, no supplier contacted.

## 1. Rs figures re-read from the lab-report PDF text (all match the researcher)

| Fabric | Report | Rs (Pa.s/m) | Mass g/m2 | Thickness mm | Status |
|---|---|---|---|---|---|
| Svensson Sense | Mueller-BBM M141038/09 (2019) | 623 | 345 | 0.84 | confirmed, 100 % Trevira CS |
| Kvadrat Punkto | M100827/246 (2021) | 631 mean (592 / 642 / 660) | 337 | 0.78 | confirmed |
| Kvadrat Remix Flow | B100827/294 (2023) | 722 mean (679 / 556 / 930) | 256 | 0.54 | confirmed |
| Kvadrat Alle | B100827/269 (2022) | 868 mean (864 / 893 / 847) | 470 | 1.34 | confirmed |
| Kvadrat Still | M100827/194 (2019) | 770 | 456 | 1.4 | confirmed |
| Kvadrat Canvas | M100827/07 (2012) | 559 | 323 | 0.72 | confirmed (page for Canvas 2 says 849) |
| Kvadrat Steelcut | M60 836/18 (2006) | 1349 | 636 | 1.5 | confirmed (page for Steelcut 3 says 1014) |
| Kvadrat Remix | M60 836/63 (2010) | 388 | 294 | 0.64 | confirmed (page for Remix 3 says 465) |
| Kvadrat Broken Twill Weave | M100827/254 (2021) | 1359 mean (1358 / 1351 / 1368) | 355 | 0.78 | confirmed; page says 355 = the mass figure |
| Kvadrat Twin Stripe | B100827/277 (2023) | dense stripe 957 (1116 / 827 / 924); open stripe 11 | 247 / 174 | 0.53 / 0.59 | confirmed, see 3 |
| Kvadrat Regos | Kvadrat sheet (2025) | 119 mean (122 / 125 / 111) | 692 | 3.54 | confirmed |
| Kvadrat Byram | M100827/150 (2018) | 1522 | 612 | 3.15 | confirmed |
| Gabriel Crisp | M104146/52 (2020) | 720 (696 / 723 / 740) | 327 | 0.81 | confirmed |
| Gabriel Focus / Focus Melange | M104146/58 (2021) | 498 (475 / 518 / 501) | 444 | 1.20 | confirmed |
| Gabriel Design 2379.2380 | B104146/71 (2025) | 508 (505 / 513 / 507) | 328 | 1.15 | confirmed; the PDF does not print the name "Uptown" |
| Svensson Prism | B141038/18 (2023) | 448 | 265 | 0.66 | confirmed from the PDF itself (researcher had it from a snippet) |
| Zimmer + Rohde 10936 | M146189/13 (2022) | 1421 | 342 | - | confirmed, 100 % PES FR |
| Gerriets Absorber CS | maker collection card | approx. 1,380 (DIN EN 29053) | 560 | - | confirmed, 180 cm, 100 % Trevira CS |

Product-page figures re-read today (kvadrat.dk): Punkto 631, Melu Acoustic 747, Remix Flow 722, Unix II 636,
Steelcut Trio 3 910, Canvas 2 849, Still 770, Hafnon 1011, Steelcut 3 1014, Remix 3 465, Broken Twill Weave 355,
Basel 180-1134. All match. Melu technical sheet: 747 Pa s/m EN 29053, 100 % Trevira CS, approx. 320 cm,
approx. 700 g/lin.m, light transmission 16-36 %.

## 2. Corrections and additions

1. Remix Flow width was "not found". Kvadrat's technical sheet T_8110 (search result) gives approx. 300 cm and
   approx. 750 g/lin.m (= 250 g/m2, consistent with 256 in the lab report). Remix Flow therefore belongs with
   Sense, Punkto and Melu as a wide, inherently FR, B-s1,d0 candidate - but its sample spread (556-930) is the widest.
2. Canvas 2 mass. The summary groups Canvas 2 with "470-550 g/m2" wool. That is wrong for Canvas 2: reseller
   listings give about 471-480 g per linear metre at 140 cm = about 340 g/m2, and the 2012 report measured 323 g/m2.
   The per-candidate entry (323 g/m2) is right; the summary sentence is not.
3. Gabriel Crisp width was "not found". Gabriel's own product page (search result) gives 140 cm and 460 g/lin.m
   (= 329 g/m2, consistent with the report). Below the 160 cm target.
4. Fire lists are incomplete in the result. Kvadrat's pages for Punkto and Still also list GB 8624 B1
   (the mainland-China class), as Melu does. Remix Flow and Unix II pages do not list GB 8624.
   Sense page also lists UNI 8456/8457.
5. Alle is titled "Curtain fabric Alle" on the lab report although Kvadrat sells it as upholstery; the technical
   sheet prints "868 Pa s/m EN 29053" while the report cites DIN EN ISO 9053-1. Cosmetic.

## 3. Things that weaken a claim

- Twin Stripe should not be counted as an in-window fabric. The same report shows the fabric is woven in
  alternating stripes and the open stripe measures 11 Pa.s/m. Air takes the open stripes, so the whole cloth
  behaves far below 957. The count of in-window fabrics is 11 (plus Steelcut 3 page-only), not 12.
- Page-only figures (Unix II 636, Steelcut Trio 3 910, Hafnon 1011, Canvas 2 849, Steelcut 3 1014) remain page-only.
  Given that four other page figures contradict Kvadrat's own older reports, these stay medium confidence.
- The mm/s figures are arithmetic only: v = 100 Pa / Rs. Checked: 623 -> 160.5, 631 -> 158.5, 636 -> 157.2,
  720 -> 138.9, 722 -> 138.5, 747 -> 133.9, 770 -> 129.9, 868 -> 115.2, 910 -> 109.9, 1380 -> 72.5 mm/s. All correct
  as arithmetic. ISO 9053-1 reports Rs at 0.5 mm/s; fabric flow is not linear up to 100 Pa, so a real
  ISO 9237 test at 100 Pa would read lower than these estimates. Do not use them as a purchase specification.
- Derived masses checked: Melu 700/3.2 = 219; Punkto 1020/3.0 = 340; Alle 680/1.4 = 486; Steelcut Trio 3 770/1.4 = 550;
  Unix II 420/1.5 = 280. All correct. 65 m x EUR 135 = EUR 8,775 (about 8,800) correct.

## 4. Supply and price

- Gerriets Absorber CS UK shop page re-read: GBP 54.60 per running metre net (65.52 with 20 % VAT), 180 cm,
  560 g/m2, packaging unit 50, whole lengths only, pieces about 40-50 m; DIN 4102 B1, EN 13773, NFPA 701,
  BS 5867-2 Type C, EN 13501-1 B-s1,d0. Confirmed. The EUR 61.70 Austrian price was not re-checked.
- Gabriel Asia Pacific page re-read: Beijing head office, Shanghai and Guangzhou branches, no Taiwan mention. Confirmed.
- Gerriets: US "about us" page lists China among subsidiary / distributor countries (search result); no partner
  named, no Taiwan. Confirmed at snippet level only.
- Svensson: no interior-textile agent found for Taiwan, Hong Kong or China. The Shanghai Svensson company is the
  greenhouse-screen business, not interior textiles.
- Kvadrat Taiwan: only the press article naming a Taiwan / Hong Kong market manager surfaced. No Taiwan agent
  could be confirmed by search; the agent in report 54 stays unverified. kvadrat.dk contact page returned no content
  to web fetch.
- Steelcut Trio 3 price: the EUR 135 per metre listing exists (search result), but a second page from the same
  reseller shows EUR 174 including VAT. Treat the price as a range, not a quote.
- Punkto width / weight: Architonic listing (search result) gives approx. 300 cm and 1,020 g/lin.m. Still snippet-level.

## 5. Not re-checked

Unix II width / weight (ArchiExpo blocked), the Basel 180-2056 alternative range, Creation Baumann, Vescom, Camira,
Maharam, Guilford of Maine and Texaa negatives, Gerriets Clivia 600, Zimmer + Rohde 10911, and the long list of
below-window Kvadrat page figures (Divina, Hallingdal, Tonus, Vidar and others).

## 6. Project sweep cross-check

`room-acoustics/docs/research/figures/2026-12-23-fabric-on-presentation-wall/fabric_sweep.csv`, 160 mm cap, 0.3 kg/m2:
Rs 600 row gives 0.1217 (150-300 Hz) and 0.1011 (1-4 kHz); Rs 900 row gives 0.1064 and 0.1595. The researcher's
"about 0.12 vs 0.106 and 0.10 vs 0.159" matches the file.
