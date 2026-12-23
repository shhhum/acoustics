# Verification notes: china-makers result

Date: 2026-12-23. Author: Claude (adversarial verifier subagent). Method: WebFetch of each cited URL plus two WebSearch queries. No browser control, no git.

## Sources re-fetched

| Source | Reached | Outcome |
|---|---|---|
| sffiltech2022.en.made-in-china.com SFF-005 page | yes | Confirmed: 500 g/m2, 2.0 mm, "12-16 cbm/sqm/min", singed calendered heat set, polyester/polyester scrim, no test pressure, MOQ 100 m2 (also "1 set"), USD 1.20-25.00/m2. Second block: 350 g/m2, 0.47 mm, 32 L/m2/s. Address Songjiang, Shanghai. |
| begoodtex.com BG-169 | yes | Confirmed: 100% woven glass, 315 g/m2, widths 100 / 150+2 / 300+2 / 400+2 cm, EN 13501-1 A2-s1,d0, MOQ 1,000 m, acoustic data "available", no price. |
| begoodtex.com BG-297 | yes | Confirmed: 100% FR polyester, 350 g/m2, 150+2 cm, GB/T 20286-2006 B1, LOI 37.2 / 35.5 %, MOQ 1,000 m, "IFR + Blackout" tag. No permeability. |
| riqifilter.en.made-in-china.com | yes | Corrected: thickness 1.5-2.5 mm (not 1.7-2.05); weight 350-600 g in attributes, 400-650 g/m2 in the table; width 2150 mm; a fourth price tier USD 0.50/m at 10,000+ m was omitted. No permeability. |
| fumaofabric.com/?p=12987 | yes | Confirmed "Acoustic Micro", 100% microfiber PET, 320 gsm, NRC 0.85 on 25 mm panel, 200-800 Pa.s/m2 generic range, Keqiao. This page names ISO 9053, not ISO 9237. |
| fumaofabric.com/?p=2131 | yes | ISO 9237 lab claim and phone +86 13795308071 are here. Also quotes a "1.5 kPa.s/m2 minimum" attributed to Camira (unit and claim look unreliable; blog content). |
| 1688.com/chanpin/-D7E8C8BCC2E9B2BC.html | yes | Confirmed: keyword 阻燃麻布, page 1 of 34, 60 listings. All cited sellers and offer IDs present. Prices parsed from run-together text. |
| detail.1688.com/offer/601510448998.html | empty body | Unverified: no detail-page specs readable. |
| kingkus.en.made-in-china.com | yes | Confirmed: Shanghai Kingkus New Material, Changshu; 25/50 mm; B1 SGS claim; MOQ 100 m2; USD 15-40 (unit not stated on page); export list also includes South Asia; core material self-inconsistent; no facing cloth spec. |
| alibaba.com PVC stretch edge 62036664753 | yes | Confirmed: supplier unnamed, USD 0.30-1.50/m, MOQ 2,000 m, RoHS/CE, no fabric spec. |

## Arithmetic checks

- 12-16 m3/m2/min / 60 = 0.200-0.267 m/s = 200-267 mm/s. Correct.
- Rs = dP / v: at 200 Pa, 200/0.267 = 750 and 200/0.200 = 1000. At 127 Pa, 476-635. At 100 Pa, 375-500. All correct.
- Target window at 100 Pa: 100/1200 = 83 mm/s, 100/600 = 167 mm/s. Correct.
- Cost: 65 x 1.6 = 104 m2; 104 x 7.82 = CNY 813.28. Correct (still an unverified index price).
- Not in the result: the second Sffiltech block (32 L/m2/s = 32 mm/s) converts to Rs 6250 at 200 Pa, 3970 at 127 Pa, 3125 at 100 Pa, i.e. far above the window. The two blocks describe different products, so it is unknown which one a buyer would receive under "SFF-005".

## Discrepancies found

1. Riqi felt thickness and weight ranges misreported (see table).
2. Shenzhen reseller listing 1070177607594: index text is "¥22.871件起订". It can be read as CNY 22.87 with 1-unit minimum (researcher) or CNY 22.8 with 71-unit minimum (this fetch). Ambiguous; neither reading is verified.
3. 中孚 listings: same run-together ambiguity ("¥7" + "1件起订" could hide a decimal). Researcher flagged this already.
4. Fumao: ISO 9237 claim is on ?p=2131, not ?p=12987; the candidate row attributes it to "the blog" generally, which is acceptable but the two pages name different standards.
5. Kingkus price unit (per m2) is not stated on the page.

## Not verified

- Any 1688 detail-page content (composition, weight, width, fire reports). Empty body on fetch.
- Existence of the three 1688 sellers outside the 1688 index (no website or registry page found in one search for 音谷).
- All fire ratings: seller claims only, no report number or lab seen.
- Test pressure for the Sffiltech permeability figure. A search snippet says GB/T 5453 results in test reports are usually given in L/m2/s at 200 Pa on a 20 cm2 orifice, which makes 200 Pa plausible for a Chinese filter felt but does not establish it.
- The same search reported GB/T 5453-2025 as superseding GB/T 5453-1997 (snippet from codeofchina.com; not opened). If true, a request to sellers should name the edition or simply state the pressure.

## Negative result re-check

One fresh search for 透声布 / 吸音布 with 透气率, GB/T 5453, 流阻 returned only standards pages and test-equipment vendors; no Chinese acoustic wall fabric with a published number. Consistent with the researcher's headline, with the same caveat that the search tool is US-only.
