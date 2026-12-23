# 54 — Acoustically transparent fabric: Taiwan sources, China import, Taiwan fire rules

Date: 2026-12-23. Author: lead synthesis by Claude (Fable 5.2) from nine research agents, each followed by an
adversarial fact-checker (18 agents in total). Owner: shhhum.
Owner's questions (2026-12-23): *"what's the best duvaltex alternative in taiwan? or some sort of acoustic fabric
skin"*, then *"you can also search suppliers from china we can import from, but i think there's concerns around
fire safety testing"*.

Scripts and raw outputs: `scripts/workflow-fabric-taiwan.js`, `scripts/workflow-fabric-china.js`;
`scripts/fabric/taiwan-journal.jsonl`, `china-journal.jsonl` (every agent's full return value, with URLs);
`taiwan-results-condensed.txt`, `china-results-condensed-7of8.txt` (the lead's condensed reading copy; the China
one was cut before the eighth agent, the import-rules fact-check, finished — its verdicts are in the journal).
Bilingual page for the design agency: `fabric-sourcing/index.html` (also an artifact, private to the owner).

**Labels.** [P] read on the maker's or regulator's own page. [S] search-result summary only, page not opened.
[I] inference. **Nothing was measured and no supplier was contacted.** The search tool is US-based; Shopee,
Ruten, Taobao, Alibaba and several Taiwan government law sites could not be opened, so "not found" means not
found in this search.

## 1. Verdict

1. **No Taiwan stockist of Duvaltex / Guilford of Maine was found, and no fabric sold in Taiwan has published
   acoustic data.** There is no confirmed local like-for-like.
2. **Closest substitute for the wall skin: Camira Lucia CS** (100 % Trevira CS, 265 g/m², 170 cm, EN 13501-1
   B-s1,d0, DIN 4102 B1, BS 5867-2 Type B [P]; the maker lists Lucia among its most transparent fabrics [P]).
   No Taiwan agent; direct order, shipping unconfirmed.
3. **Speaker fronts:** RC Textile (New Taipei, OEM speaker-grille mill; no published specs) or akustikstoff.com
   (measured transmission charts per product [P]; Taiwan not in its shipping list).
4. **China is the weakest route:** the only maker with a product page has a 1,000 m minimum, no seller showed a
   lab report for a transparent fabric, and Taiwan bans several mainland fabric constructions outright.
5. **Fire: the applicable rule depends on how the fabric is fixed and how the room is classed; neither is
   settled.** A foreign certificate does not give a Taiwan flame label.

## 2. Benchmark [P]

| | Fibre | Weight | Width | Maker's "acoustic transparency" | Fire |
|---|---|---|---|---|---|
| Duvaltex FR701 (2100) | 100 % recycled polyester | 296 g/m² | 168 cm | 95 % | ASTM E84 Class A; EN 13501-1 B-s1,d0 (adhered) |
| Duvaltex Anchorage (2335) | 100 % recycled polyester | 277 g/m² | 168 cm | 85 % | same |

Neither card gives airflow resistance. "Unbacked, untreated, inherent-FR yarn" is NOT stated on the cards
(fact-checker's correction).

## 3. Candidates

| Use | Fabric | Confirmed | Open |
|---|---|---|---|
| Walls | Camira Lucia CS (UK) | specs and fire classes [P]; ≈ EUR 32/m at a German retailer [S] | no Taiwan rep on Camira's rep page [P]; shipping |
| Walls | Gerriets Super Canvas CS (≈298 g/m²), Banner Material CS (≈149 g/m², 160 cm, EUR 18.40/m net) | Trevira CS, "sound transmissible" category, EN 13501-1 B-s1,d0 [P] | no acoustic figures; no Taiwan dealer; a "Gerriets 台灣 / 悅琪影音" lead is unverified |
| Walls | Taiwan curtain-trade FR cloth: 米松 防火系列, 雅棉 (Yongle Market), 壁簾天 防焰紗 | sold by the metre, ~150 cm; "防焰" claims on the pages [P] | no certificate numbers; no acoustic data; several are 75–99 % light-blocking = too dense [I] |
| Walls | Facing used by 諾音興業 and 新煥實業 (fabric-wrapped panels) | panels exist; 諾音 says facing can be chosen to meet CNS 防焰一級 on request [P] | fabric brand unnamed; loose sale unknown |
| Speakers | RC Textile, 新北市五股 | Taiwan speaker-grille mill, knit and woven lines [P] | no weights, widths, data, prices; small lots unknown |
| Speakers | akustikstoff.com Standard (≈200 g/m², 150 cm, EUR 21.99/m) and FR (≈215 g/m², 160 cm, EUR 42/m, NF P 92-503 M1) | transmission charts on each page [P] (images; values not read) | Taiwan not in shipping list [P] |
| Speakers | Unbranded 喇叭網布 on Coupang / Shopee | ≈ NT$240–440 per running metre at ~1.5 m [P, aggregator] | no fire or acoustic information |

Checked and rejected: Kvadrat (O&D 甌達傢飾 self-states it is the agent; no transparent panel line with data),
Vescom (Excell Decor on Vescom's own distributor list; acoustic sheers are absorbers, not transparent),
Gabriel, Création Baumann, Carnegie, Maharam, Texaa, Svensson (no Taiwan contact), ECHN F220 (99.99 % blackout),
雅樂吸音壁布 (paper-backed), juston PP felt (no fire rating).

## 4. Mainland China

- **Suppliers.** Begoodtex BG-297: 100 % FR polyester, 350 g/m², 150 cm, MOQ 1,000 m, page gives oxygen index
  37.2 / 35.5 % against GB/T 20286-2006 but no lab or report number, and also calls it "blackout" [P]. Its one
  visible SGS report (NFPA 701, 2019) is for a different fabric [P]. Fumao Fabric: blog posts only. 1688:
  speaker mesh at CNY 11.2–20 per yard, 1–5 yard minimum, fire claim only a word in the title [P, index page].
  Alibaba prices seen only in search summaries — not usable as evidence. "B1" is quoted under GB 8624-2012,
  GB/T 20286 and DIN 4102; none is a Taiwan standard [I].
- **Import ban (the larger problem).** Trade Administration lookup, queried live 2026-12-23, confirmed by the
  fact-checker: **permitted (blank regulation column)** — 5407.52 (dyed woven, ≥ 85 % textured polyester
  filament), 5407.61.90, 5407.69.90, 5512.19 (woven ≥ 85 % polyester staple, the FR701 construction).
  **Banned (MW0)** — 5407.53 / 5407.54 (yarn-dyed / printed textured polyester filament), 5513 / 5514
  (polyester–cotton blends), nearly all 5515, and all weft-knit synthetic 6006.31–34 (most stretch speaker
  cloth). Which code customs assigns a given fabric is not established — needs a customs broker.
- **Small-quantity rule.** The researcher said none exists; the fact-checker **refuted** that: an MOEA
  announcement (輸入少量大陸物品准許免辦輸入許可證之規定) is described in 2026 customs press reports as CIF
  ≤ NT$32,000 and ≤ 24 pieces, or 40 kg where pieces cannot be counted. Official text not read. Lead's
  arithmetic: 300 g/m² × 1.5 m = 0.45 kg per metre, so 40 kg ≈ 88 m.
- Duty 10 % from a forwarder's site only; not confirmed officially.

## 5. Taiwan fire rules

- **Flame label (防焰標示), Fire Services Act art. 11 [P]:** buildings of 11+ storeys, underground buildings and
  designated premises must use labelled carpets, curtains, 布幕 (defined as stage or studio drapes in the 2023
  防焰性能認證實施辦法 art. 2 [P]) and display boards. Designated premises (2019 notice, currency not confirmed):
  bars, clubs, KTV, 集會堂 at any size; restaurants and cafés from 300 m².
- **Interior finish, Building Technical Regulations art. 88 [P]:** covers sound-absorbing material fixed to walls
  and ceilings and exposed to the room; grades 耐燃一/二/三級 by use class (cone calorimeter, CNS 14705-1 [S]).
  The row-by-row grades were corrected by the fact-checker and should be read from the official table.
- **Hung vs bonded.** Fire-agency rulings (1998 meeting record; NFA letter 94.12.16 消署預字第0940026219號) treat
  fabric hung along a wall as a labelled item and fabric pasted or bonded (張貼 / 貼合) to a wall or board as
  interior finish. **A fabric stretched on a frame is not addressed by any ruling found.** Whether these
  rulings survive the 2023 regulation was not confirmed.
- **Foreign certificates.** Only Taiwan-certified businesses may draw labels (2023 regulation arts. 3, 9, 10),
  after a pass at a registered Taiwan lab; labels may not be transferred (art. 18). The regulation does not
  mention foreign reports. The older ruling usually quoted for "foreign certificates are not accepted" was about
  installed carpet under the old guidelines and allows case-by-case review (fact-checker's narrowing).
- Importer certification needs QC equipment, an on-site inspection and testing of each batch [P] — not
  practical for one small order [I]. ABRI lab fee table: 45° burn test NT$4,000 per set, cone calorimeter
  NT$12,000 per set [S]; whether that lab's result serves the label is unconfirmed.
- Thin fabric (≤ 450 g/m²) is tested with the 45° small burner; ≥ 2 m² of sample [S].
- Penalty for a covered business premises: NT$20,000–300,000 (art. 37) [P].
- **Not established:** this room's use class. A private room in a low-rise building not run as a listed use
  appears to be outside the label duty [I]; one run as a club, bar or performance space is inside it. An
  ordinary basement room is not an "underground building" (art. 179 definition, fact-checker).

## 6. Negative and null results

- No Taiwan distributor for Duvaltex, Camira, Gabriel, Création Baumann, Carnegie, Maharam, Texaa or Svensson.
- No fabric of any origin found with a Taiwan flame-label certificate number.
- No Taiwan installer of fabric-track stretch-wall systems, no Trevira CS stockist, no loose acoustically
  transparent projection-screen cloth found in Taiwan.
- No Chinese maker advertising an FR701 equivalent; no Chinese page with airflow or insertion-loss data.
- No primary source for a recommended airflow-resistance range (absorber facing vs loudspeaker cover); the
  "blow-through test" is described only on forums.
- akustikstoff.com, Parts Express, Camira and Gerriets were not confirmed to ship to Taiwan.

## 7. Reviewer corrections kept

- Marketplace speaker-cloth prices are wider than first reported (≈ NT$240–440 per metre); the first range was
  an artefact of a price filter.
- Misong's per-item certificate is an environmental textile certificate, not a fire certificate.
- Camira Lucia CS was upgraded from "unconfirmed" to verified on the maker's page.
- "A performance venue is a 集會堂" rests on a narrow meeting resolution (gymnasium floor mats), not a numbered
  ruling.
- Art. 88: fabric "fixed" to a wall overstates the rulings, which say pasted or bonded.

## 8. Recommended next steps

1. Get the room's use class and the hung-vs-finish question answered by the architect or the local fire bureau.
2. Ask 諾音 and 新煥 which facing cloth they use and for its certificate.
3. Request samples: Camira Lucia CS, the two Gerriets fabrics, RC Textile, two or three local FR sheers.
4. Compare samples by measuring a loudspeaker with and without each in front of it (needs the measurement
   microphone the owner does not yet have).
5. Treat China as a fallback: plain dyed woven polyester only, after a broker confirms the code and the seller
   supplies a full report.
