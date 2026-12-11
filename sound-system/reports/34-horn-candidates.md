# 34 — Horn candidates for the top: market survey and driver-horn compatibility

Date: 2026-12-10. Author: Claude (Fable 5.2) agent, role "horn market survey". Owner: shhhum.
Question from the owner: *"ME464 was recommended but I am not sure we did a full analysis of how we arrived at that shape. If not, run the analysis."*

Scripts and data: `scripts/followup5/candidates/` (`candidates.py`, `candidates.json`, `results.json`, `chart_data.json`, `run_out.txt`, `control_followup4_out.txt`).

**Tags.** [DS] maker datasheet or product page, with URL. [RT] retailer listing. [PRESS] trade-press test. [FORUM] forum post. [C] computed by `candidates.py`. [M] from memory, unverified. [E] estimate. Nothing in this report is measured by us.

---

## 1. Short answer

**No, the earlier study did not do a full analysis of the horn shape.** Report 20 picked the ME464 because B&C sells it for the DCX464 and it is rated to 300 Hz. The alternatives were only screened with one rule of thumb.

**Having now surveyed the market, the ME464 is still the right catalogue horn, mostly by elimination:**

1. It is the only catalogue horn I could find that takes the DCX464's 1.4 inch exit directly, is rated to load down to 300 Hz, fits a 0.70 m wide box, and has maker's data with this exact driver. B&C says so itself: the ME464 "is the only horn which can support the full frequency response of our DCX464" [DS].
2. Every other horn that fits the box pushes the crossover from 400 Hz up to somewhere between 550 and 1,000 Hz [DS/E]. In this design that is a real problem, because the two 12 inch drivers sit side by side. Above about 520 Hz that pair starts to cancel itself off to the sides (section 4).
3. The big horns that do load to 300–400 Hz (JBL 2360A, Klipsch K-402, SEOS-30, wooden "ES-290" type horns) are 0.76–0.90 m wide, have a 2 inch throat, or cannot be bought as a part.
4. The ME464 already nearly fills the box: 575 × 505 mm mouth in a 664 × 544 mm opening [C].

**What the ME464 is not:** it is not the ideal shape for this room. The coverage study wanted about 90° horizontal; the ME464 is 80° × 60° (older B&C sheets say 70° × 55°). A horn made for this box (about 660 mm wide, 90° × 50°) would hold its 90° pattern down to about 420 Hz instead of about 540 Hz [C]. Whether that is worth a one-off build is for the horn-design reports in this follow-up to judge. In our coverage model the gain is small (0.04 dB in evenness [C]).

**Money.** A smaller horn would save about €300–440 per top (€600–870 for the pair) [RT/M], out of about €1.84k per top. It would cost the 400 Hz crossover, which is the reason the coaxial driver was chosen in the first place.

---

## 2. What was checked, and the limits

- I searched maker sites, retailer listings, trade press and forums for every horn class named in the brief. Datasheet PDFs were read as text where the server allowed.
- **Could not open:** diyaudio.com (browser check blocks automated reading). Its content appears below only as search-result excerpts, marked [FORUM, excerpt]. The post numbers are given so a person can open them. josephcrowe.com product pages (rate-limited; only one blog page was read). avsforum.com (paywall redirect).
- **Not found:** a Taiwan distributor or Taiwan price for any of these parts. One Vietnamese retailer lists the 18 Sound horns [RT: https://hoangbaokhoa.com/en/xt1464-horns-18sound-b47783.php]. Treat Asia availability as unknown for everything here.
- Several prices are from memory and marked [M]. Some dimensions of horns that are ruled out anyway are also [M].
- The coverage numbers come from the existing image-source model (old room size 6.2 × 5.8 m, empty room, simple directivity rule). It does not know about the crossover.

## 3. Controls (run before anything else)

| Control | Result |
|---|---|
| My Keele-rule figures vs report 20 (`scripts/tops/hf/hf_results.json`), four horns | identical: ME464 621 / 900 Hz, XT1464 1096 / 1645, ME90 1157 / 1543, ME60 1543 / 2637 [C] |
| Crossover-null formula vs report 20 (400 Hz, 0.45 m) | 72.3° = 72.3° [C] |
| Coverage model (`scripts/tops/coverage/model.py`, imported unchanged) vs `sweep.json`, 90×60 and 60×40, source 1.6 m, tilt −10°, 2-point | evenness 1.7812 / 2.0533 dB, 4 kHz 1.8466 / 2.4388 dB; difference 0.0 dB [C] |
| `scripts/followup4/aiming/control.py` re-run | 0.0000 dB, "CONTROL OK" (`control_followup4_out.txt`) |

"Keele rule": a horn can only hold its stated angle down to roughly f = 25,000 / (angle in degrees × mouth size in metres). Below that the beam gets wider. It is a rule of thumb [M], not a measurement.

---

## 4. Why the low crossover matters in this box (the mechanism)

"Crossover" is the frequency where the 12 inch drivers hand over to the horn. The design uses 400 Hz.

The two 12 inch drivers sit side by side, about 0.33 m apart [E]. Two sources side by side are fine while the wavelength is long. When it gets short, they cancel each other at angles off to the side. Computed for two point sources 0.33 m apart [C]:

| Frequency | Width of the pair's beam (−6 dB) | First cancellation angle off axis |
|---|---|---|
| 400 Hz | 120° | none |
| 500 Hz | 88° | none |
| 600 Hz | 71° | 60° |
| 700 Hz | 59° | 48° |
| 800 Hz | 51° | 41° |
| 1,000 Hz | 41° | 31° |

The tops are toed in 45°, so listeners sit up to about ±45° off the axis. So:

- **Up to about 500 Hz** the pair covers the room and blends into an 80–90° horn. This is what the ME464 allows.
- **From 600 Hz up** the pair is narrower than the horn and has a dead angle inside the audience. A horn that must be crossed at 700–900 Hz cannot be used with this low-mid layout.
- There is a second, vertical effect. The horn sits above the 12 inch drivers, and near the crossover the two cancel at some angle below the axis. With the ME464 at 400 Hz that angle is 71° (out of the way). With a small horn at 700–900 Hz it is 35–44° [C], which is where a person lying 1.5–3 m from the stack is (43–25° below the horn, report 30).

So the horn's ability to work at 400 Hz is not a detail. It is what makes the "two 12s side by side + one coaxial horn" layout work. A smaller horn would mean redesigning the low-mid section too.

Mouth width needed to hold a horizontal angle down to a given frequency (Keele rule) [C]:

| Angle | 400 Hz | 500 Hz | 600 Hz | 800 Hz |
|---|---|---|---|---|
| 60° | 1.04 m | 0.83 m | 0.69 m | 0.52 m |
| 70° | 0.89 m | 0.71 m | 0.59 m | 0.45 m |
| 80° | 0.78 m | 0.62 m | 0.52 m | 0.39 m |
| 90° | 0.69 m | 0.56 m | 0.46 m | 0.35 m |

Reading: no horn that fits a 0.70 m box holds a *narrow* pattern at 400 Hz. A 0.66 m wide mouth can just hold 90°. Wide is the only pattern this box can control at the crossover, and wide is also what the coverage study asked for.

---

## 5. Catalogue horns

Clear opening of the horn box: 664 × 544 mm, usable depth about 600 mm [C]. "Lowest crossover" is what I would plan for with the DCX464; its basis is in the last column and in `candidates.json`. Keele figures are [C].

### 5a. Horns with a 1.4 inch throat (bolt straight on)

| Horn | Coverage H×V | Mouth W×H × depth, mm | Maker's low limit | Keele H / V, Hz | Lowest crossover | Weight, material | Price | Polar data | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **B&C ME464** | 80×60 (revised 20/10/2020; older sheets 70×55) | 575×505×460 | cutoff 300 Hz | 543 / 825 | **400** | 4.8 kg, polyurethane | €506 ex VAT [RT]; USD 780 [RT] | colour maps with DCX464; no beamwidth table | baseline |
| RCF HF950 | 90×50 | 300×300×208 | "loading down to 400 Hz" | 926 / 1667 | ~700 [E] | polyurethane | ~€70 [M] | polars in sheet | shortlist |
| 18 Sound XT1464 | 60×50 | 380×304×257 | usable >500 Hz, crossover ≥800 Hz | 1096 / 1645 | 500–650 [FORUM] | 1.3 kg, polyurethane | €82 [RT] | beamwidth, DI, maps | shortlist |
| FaitalPRO LTH142 | 60×50 | 350×240×233 | range from 500 Hz, crossover 800 Hz | 1190 / 2083 | 800 | 0.89 kg, aluminium | €72–100 [RT] | sheet | shortlist (weak) |
| 18 Sound XR1496C | 90×60 | 270×270×180 | constant to 1.2 kHz | 1029 / 1543 | ~900 | 1.4 kg, composite | £87 incl. VAT [RT] | beamwidth, DI, maps | shortlist (weak) |
| B&C ME90 | 80×60 | 270×270×138 | cutoff 900 Hz | 1157 / 1543 | ~1,000 | 1.45 kg, cast aluminium | ~€90 [M] | sheet | too small |
| 18 Sound XR1464C | 60×40 | 270×270 | usable >800 Hz | 1543 / 2315 | ~900 | composite | not found | sheet | too small |
| RCF HF94 | 90×40 | 250×250×150 | cutoff 500 Hz | 1111 / 2500 | ~900 [E] | 1.3 kg, aluminium | not found | polars | too small |
| RCF HF64 | 60×40 | 250×250×179 | cutoff 500 Hz | 1667 / 2500 | ~900 [E] | aluminium | one retailer: discontinued | polars | too small |
| Limmer 250 | ~60×40 [M] | 390×280×225 | usable cutoff 800 Hz | 1068 / 2232 | ~900 | fibreglass | €224 ex VAT [RT] | none found | too small |
| B&C ME148 | 120 × (array) | 240×80×175 | "to 500 Hz" with DCX464 | – | 500 | 0.75 kg, polycarbonate | not found | sheet | wrong type: line-array element, needs several stacked |
| B&C ME142 / ME242 / HF146 / HF148 | 100–120 × (array) | small | 700–800 Hz | – | – | – | – | – | wrong type: line-array parts |
| LaVoce HD1403 | 80×60 | – | cutoff 900 Hz | – | ~1,000 | cast aluminium | – | – | too small |
| Eminence H14EA | 60×40 | – | minimum 600 Hz | – | – | cast aluminium | – | – | not researched further; exponential, narrow |

Sources [DS]: ME464 https://www.bcspeakers.com/en/products/horn/1-4/0/ME464 and https://marketing.bcspeakers.com/ME464.pdf (70×55) and the revised sheet copy at https://hifi-selbstbau.de/images/stories/chassis/BC_DCX464+SEOS30/ME464_Horn.pdf (80×60, "revised 20/10/20", "the only horn which can support the full frequency response of our DCX464"); HF950 https://www.lautsprechershop.de/pdf/rcf/rcf_hf950.pdf; XT1464 https://en.toutlehautparleur.com/media/catalog/product/datasheet/eighteen_sound/XT1464.pdf; LTH142 https://www.lautsprechershop.de/pdf/faital_pro/faital_pro_lth142.pdf; XR1496C https://en.toutlehautparleur.com/media/catalog/product/datasheet/eighteen_sound/XR1496C.pdf; ME90 https://www.bcspeakers.com/en/products/horn/1-4/0/ME90; XR1464C https://en.toutlehautparleur.com/media/catalog/product/datasheet/eighteen_sound/XR1464C.pdf; HF94 https://www.lautsprechershop.de/pdf/rcf/rcf_hf94.pdf; HF64 https://www.lautsprechershop.de/pdf/rcf/rcf_hf64.pdf; ME148 https://www.bcspeakers.com/en/products/horn/1-4/0/ME148; ME142 https://www.bcspeakers.com/en/products/horn/1-4/0/ME142; HF146 https://www.bcspeakers.com/en/products/horn/1-4/0/HF146; HD1403 and H14EA via https://www.parts-express.com (listing pages).
Prices [RT]: https://www.sonovente.com/en-gb/b-and-c-me464-p74367.html, https://www.parts-express.com/B-C-ME464-1.4-Constant-Directivity-Horn-70x55-4-Bolt-294-6184, https://www.blue-music.de/b-c-speakers-me464-1-4-zoll-horn/ (€428–466 by quantity), https://thomann.ae/eighteensound_xt_1464.htm, https://www.soundimports.eu/en/faitalpro-lth142.html, https://www.sonovente.com/en-gb/faital-pro-lth142-p71064.html, https://www.bax-shop.co.uk/horns/18-sound-xr1496c-1-4-inch-horn, https://www.sonovente.com/en-gb/limmer-horns-250-2-p71497.html.

Corrections to the brief's list: the Faital STH100 has a 1 inch throat (crossover 1.4 kHz) [RT: https://www.soundimports.eu/en/faitalpro-sth100.html]; the 18 Sound XT120 and XT1086 are 1 inch [DS: https://www.eighteensound.it/en/products/horn]; the Celestion H1-9040P is 1 inch [M]. A "Faital LTH102" did not turn up in any search; it is a 1 inch horn [M]. All are the wrong throat for the DCX464 and far too small.

### 5b. Horns with a 2 inch throat (need a 1.4→2 inch adapter with the DCX464; native fit for the Celestion Axi2050 or BMS 4594HE)

| Horn | Coverage H×V | Mouth W×H × depth, mm | Maker's low limit | Keele H / V, Hz | Lowest crossover | Weight, material | Price / status | Verdict |
|---|---|---|---|---|---|---|---|---|
| BMS 2236 | 60×40 | 498×348×265 | cutoff 400 Hz | 837 / 1796 | ~550 [E] | fibreglass | ~€150 [M]; Adam Hall has both a shop page and an archive page — check stock | shortlist |
| JBL 2380A | 90×40 | 445×279×236 | usable 400 Hz, crossover ≥500 Hz (one sheet: "full loading to 500 Hz") | 624 / 2240 | ~600 [E] | 2.2 kg | ~USD 190 [M], still listed | shortlist |
| JBL 2385A | 60×40 | 445×279×236 | 400 / 500 Hz | – | ~600 | 2.2 kg | reported discontinued | discontinued |
| JBL 2386 | 40×20 | 445×279×359 | usable 350–400 Hz, crossover ≥400 Hz | 1404 / 4480 | ~450 | 5.5 kg | listed | wrong coverage: 40° beam in a 6 m room |
| B&C ME60 | 60×40 | 270×237×202 | cutoff 800 Hz | 1543 / 2637 | ~900 | 1.69 kg, cast aluminium | – | too small |
| 18 Sound XR2064C | 60×40 | – | constant to 1.2 kHz | – | ~1,000 | composite | – | too small |
| Electro-Voice HP940 | 90×40 | 533×330×284 | horizontal from 500 Hz, vertical from 1.2 kHz | 521 / 1894 | ~600 | ≤3.2 kg | discontinued [M], used only | discontinued |
| JBL 2360A | 90×40 | 795×795×~815 [depth M] | full loading to 350 Hz | 349 / 786 | 400 | – | discontinued, used only | does not fit |
| Klipsch K-402 | ~90×60 [M] | ~900×530×420 [FORUM] | used at 200–500 Hz [FORUM] | 309 / 786 | ~350 | ABS | not sold as a part | does not fit |
| SEOS-30 | ~90×40 [M] | ~762×400 [M] | a Celestion plot on it "drops under 600 Hz" [FORUM, excerpt] | – | ~600 | fibreglass | group-buy item, availability unknown | does not fit, loads poorly |
| Celestion "Big Red Horn" | 90×45 | not published | cutoff 400 Hz | – | ~500 | fibreglass | show piece for OEMs, not for sale [PRESS] | not purchasable |

Sources: BMS 2236 [RT] https://www.adamhall.com/shop/en/diy-speakers/2236-bms2236 and https://en.toutlehautparleur.com:443/horn-bms-2236-for-compression-driver-with-2-inch-exit.html; JBL [DS] https://www.fullcompass.com/common/files/7942-2380ASpecsSheet.pdf, https://www.fullcompass.com/common/files/7944-2385ASpecsSheet.pdf, https://www.fullcompass.com/common/files/7945-2386SpecsSheet.pdf, https://manualmachine.com/jbl/2360a/2364098-brochure, dimensions https://www.audio-database.com/JBL/unit/2380a.html; ME60 [DS] https://www.bcspeakers.com/en/products/horn/2-0/0/ME60; XR2064C [DS] https://en.toutlehautparleur.com/media/catalog/product/datasheet/eighteen_sound/XR2064C.pdf; HP940 [DS] https://www.manualsdir.com/manuals/80979/electro-voice-constant-directivity-horn-hp940.html; K-402 [FORUM, excerpt] https://www.diyaudio.com/community/goto/post?id=4967627; Big Red Horn [PRESS] https://www.audioxpress.com/news/celestion-features-big-red-horn-for-axi2050-axiperiodic-driver-at-prolight-sound-2019.

### 5c. Hi-fi and small-maker horns

| Horn | Type | Size | Low limit | Status | Verdict |
|---|---|---|---|---|---|
| Joseph Crowe ES-290 biradial (No. 1670) | wood, exponential flare, 1.4 inch version exists | ~780 mm wide [M] | 290 Hz flare; the maker tested the DCX464 on it | CAD plans or made to order; price not retrieved | does not fit 0.70 m; not constant directivity (its on-axis level changes less, its beam narrows more) |
| Joseph Crowe ES-450 biradial (No. 1994, 2 inch; a 1.4 inch version is mentioned [FORUM, excerpt]) | wood | smaller [M] | 450 Hz flare → crossover ~600–700 Hz [E] | as above | crossover too high |
| Yuichi A-290 | wood, 2 inch, DIY plans | ~780 mm wide [M] | 290 Hz | DIY | does not fit; wrong throat |
| Azura AH-340 / AH-425 | round fibreglass | ⌀505 × 460 mm [FORUM, from a used-sale post] | 340 Hz flare; round horns of this kind are normally crossed near 2× the flare frequency [M] | small maker in New Zealand; no price list found | beam narrows steadily with frequency; fills the box height; no data |
| Autotech JMLC-350 / JMLC-400 | round | ~⌀560 mm [M] | "useful 800 Hz–10 kHz" (used-sale post); JMLC-400 crossover ~600 Hz [FORUM, excerpt] | Polish maker; old group-buy price USD 200 [FORUM, excerpt]; current catalogue not found | crossover too high; beams |
| at-horns A520G2 / A460G2 | round waveguide, 3D-print files | ⌀520 × 174 mm | designer: A460G2 matches it "down to about 600 Hz" | files only (Cults3D) [DS: https://at-horns.eu/gen2.html] | shallow, so it loads the driver weakly at 400 Hz; DIY print |
| SEOS-24 | waveguide | ~610 mm wide [M] | – | availability unknown | no data found; same family as SEOS-30, which loads poorly |

Other names in the brief (P.Audio, Fane, Radian horns): I found no catalogue horn from them with a low limit near 300–500 Hz and did not research them further. That is a gap, not a negative result.

---

## 6. Published measurements of the DCX464 (and family) on horns

| Source | Horn | What was found |
|---|---|---|
| Voice Coil / audioXpress test bench, V. Dickason, Oct 2019 [PRESS] https://audioxpress.com/article/test-bench-b-c-speakers-dcx464-high-power-coaxial-compression-driver-and-horn | B&C "Tromba" prototype, 80×60, flange 597 × 445 mm, 445 mm deep (became the ME464) | Mid section −3 dB at 300 Hz, ±1.8 dB, gently falling to 3 kHz. High section ±3 dB from 3.3 to 20 kHz. Nearly an octave of overlap; B&C's engineer names 4 kHz as the best crossover. Off-axis measured only horizontally to 45°. Distortion shown as plots at 104 dB / 1 m, no figures in the text. |
| Voice Coil / audioXpress, May 2023 [PRESS] https://audioxpress.com/article/test-bench-b-c-speakers-dcx354-high-powered-coaxial-compression-driver-and-horn | **ME464** with the smaller DCX354 | Output down to about 350 Hz, ±2.5 dB. Horizontal off-axis to 60° plotted. **Vertical not measured** (test rig too small for the horn). So there is still no independent vertical data for the ME464. |
| Joseph Crowe blog [maker of a competing horn] https://josephcrowe.com/blogs/news/b-c-fb464-16-passive-crossover-test | his ES-290 wooden horn, DCX464-16 with B&C's passive network | Response varies 9 dB between 2.6 and 6 kHz on his horn; he reads 13 dB (2.6 vs 9 kHz) off B&C's published ME464 curve and attributes it to the constant-directivity shape (level falls with frequency and must be equalised). Second-harmonic distortion at 2 kHz: 0.24 % at 90 dB, 2 % at 105 dB at 1 m. He suspects B&C's curve was taken without the driver's bug screen. No directivity data. |
| diyaudio thread "B&C DCX464" (thread 335600) [FORUM, excerpts only] | 18 Sound XT1464 | One builder crossed 12 inch → DCX464 at 500 Hz and later moved to 650 Hz. Polars and distortion plots of DCX464 and BMS 4594HE on the XT1464 were posted (posts around 6044345, 6346475); the DCX464 was judged to integrate its two diaphragms "much better" than the BMS. One poster reports "wildly varying" response above 15–16 kHz on the XT1464, repeated outdoors. |
| same thread [FORUM, excerpts] | ME464 | Impedance peak of the driver moves from about 400 Hz in free air to about 300 Hz, well damped, on the ME464. One poster argued the horn is "tuned nearer 400 Hz"; another saw nothing to doubt B&C's 300 Hz. A B&C "ME464 report" PDF is attached at post 6672504 (not readable by me). |
| same thread [FORUM, excerpts] | large home-made horns, MEH/Synergy | Typical advice: high-pass at 500–600 Hz on smaller horns; 300–350 Hz only "when the horn is big enough". A B&C representative said B&C had a 300 Hz tractrix horn it did not plan to sell and that "OEM customers typically don't use publicly available horns". |
| same thread and "dcx464 busted, 5 dB difference in HF" (thread 368946) [FORUM, excerpts] | – | Unit variation reports: one HF section 5.5 dB down at some frequencies against its twin; units returned to B&C. The trade-press samples matched within 1 dB. **Buy as a matched pair and measure on arrival.** |

What went wrong in other people's builds, summarised: (a) on a 380 mm horn the crossover ends up at 500–650 Hz, not 300–400; (b) the top octave is uneven and horn-dependent; (c) the constant-directivity ME464 needs treble boost (one reading of B&C's own curve: 13 dB between 2.6 and 9 kHz) — that is normal and already assumed in the DSP plan; (d) sample variation.

**No published measurement of the DCX464 on any other catalogue horn at a 300–400 Hz crossover was found.** That is a gap in the public record, and also the strongest practical argument for the ME464: it is the one combination with maker and press data.

---

## 7. What commercial products with a large coaxial compression driver do

| Product | Driver / layout | Horn coverage | Horn size, low limit | Source |
|---|---|---|---|---|
| B&C reference (Tromba → ME464) | DCX464 | 80×60 | ~0.58–0.60 m wide, 0.45–0.50 m tall, 0.45 m deep; 300 Hz | [PRESS], [DS] above |
| Celestion "Big Red Horn" | Axi2050 (2 inch, one diaphragm, 300 Hz–20 kHz) | 90×45 | fibreglass, 400 Hz cutoff | [PRESS] above |
| JTR Noesis 215RT / 212RT (home cinema, USA) | coaxial compression driver "with annular diaphragms" over 2×15 / 2×12 | 70×70 / 60×60 | wooden horn in an 18 inch (457 mm) wide cabinet; "horn loading down to 500 Hz" | [DS] https://www.jtrspeakers.com/jtr-noesis-215rt, [RT] https://dreamediaav.com/products/jtr-noesis-212rt-loudspeaker/ |
| Fulcrum Acoustic FH15 | 15 inch + 4 inch-diaphragm compression driver, coaxial, the whole front is the horn | 60×45 or 90×60 | "pattern control down to below 400 Hz" | [PRESS] https://www.prosoundweb.com/fulcrum-acoustic-announces-fh15-full-range-coaxial-horn-product-line/ |
| TW Audio T24N (not coaxial; same box class) | 2×12 + 1.4 inch driver, horn between the woofers | 60×40 standard, 90×50 swap | front 706 × 440 mm, 33 kg; crossover not published | [DS] https://twaudio.de/wp-content/-pdf_files/tw_audio_t24n_datasheet_de_2-0.pdf |

Reading: commercial short-throw point sources with a large coaxial driver use **60–90° horizontal by 45–70° vertical**, a mouth around 0.45–0.6 m, and a low limit of 300–500 Hz. Makers offer 90° versions for near-field and wide rooms and 60° for throw. The ME464 (80×60, 0.575 m, 300 Hz) sits in the middle of this group and is the largest of the ones sold as a part. None of these makers uses an off-the-shelf small horn at 400 Hz.

Not found in the time available: horn details for NNNN, Pequod, Coda, KV2, Void and RCF products with coaxial compression drivers (report 22 covers some of these as systems).

---

## 8. Shortlist: realistic alternatives for a 0.70 × 0.58 m box

Cost = horn + one DCX464 (€459 ex VAT [RT]) + €40 [E] for a throat adapter where needed. "Evenness" and "drive" are from the coverage model run with each horn's own angles and mouth size, relative to the ME464 as 80×60 (negative = better / less drive needed) [C]. "Dead angle" is the first cancellation angle of the 12 inch pair at that horn's crossover [C].

| Horn | Lowest crossover | 12 inch pair at that crossover | Vertical cancellation angle | Evenness / drive vs ME464 | Cost per top | For | Against |
|---|---|---|---|---|---|---|---|
| **B&C ME464** 80×60 | **400 Hz** | 120° wide, no dead angle | 71° | 0 / 0 | **€965** | Only horn rated for this driver to 300 Hz; maker + press data; fills the box; no adapter | Dearest; 80° not 90°; 460 mm deep; 4.8 kg; no independent vertical data |
| RCF HF950 90×50 | ~700 Hz [E] | 59° wide, dead at 48° | 44° | −0.19 dB / −0.9 dB | ~€529 [M] | 90° as wanted; cheap; 1.4 inch; shallow | "400 Hz" is the flare cutoff of a 0.30 m horn, not a usable crossover; no DCX464 data; breaks the 2×12 layout |
| 18 Sound XT1464 60×50 | 500–650 Hz [FORUM] | 71° wide, dead at 60° (at 600 Hz) | 54° | +0.02 / +0.2 dB | €541 | Only alternative with published DCX464 measurements; cheap; good maker data | 60° is narrow for a room wider than deep; maker says ≥800 Hz; crossover in the zone where the pair narrows |
| BMS 2236 60×40 (2 inch) | ~550 Hz [E] | 78° wide, dead at 71° | 57° | +0.11 / +1.0 dB | ~€649 [M] | 0.50 m mouth, 400 Hz cutoff: next-best loading that fits | Narrowest coverage; needs adapter; no DCX464 data; stock uncertain |
| JBL 2380A 90×40 (2 inch) | ~600 Hz [E] | 71° wide, dead at 60° | 57° | −0.14 / −0.5 dB | ~€669 [M] | 90° wide; long track record; full polar data | 1980s diffraction-slot design (rougher treble [M]); adapter; 40° vertical is tight for lying-to-standing ears |
| FaitalPRO LTH142 60×50 | 800 Hz | 51° wide, dead at 41° | 42° | −0.02 / −0.1 dB | €559 | Cheap, available | Crossover far too high for this layout |
| 18 Sound XR1496C 90×60 | ~900 Hz | 45° wide, dead at 35° | 35° | −0.21 / −1.3 dB | €559 | 90×60; cheap | As above; this is the horn for a conventional 2-way, not for a 300 Hz coaxial |

**Ruled out, and why**

- *Too small to hand over at 400–500 Hz:* B&C ME90, ME60, 18 Sound XR1464C, XR2064C, XT1086, XT120, RCF HF94, HF64, Limmer 250/8060, LaVoce HD1403, Faital STH100.
- *Wrong throat (1 inch):* Faital STH100, 18 Sound XT120/XT1086, Celestion H1-9040P [M].
- *Wrong type:* B&C ME148/ME142/ME242/HF146/HF148 (line-array elements that need a stack of boxes); JBL 2386 (40×20).
- *Does not fit 0.70 m:* JBL 2360A (795 mm square), Klipsch K-402 (~900 mm), SEOS-30 (~762 mm), ES-290 and A-290 (~780 mm [M]).
- *Discontinued or not for sale:* JBL 2360A, 2385A, EV HP940, RCF HF64 (reported), Celestion Big Red Horn, B&C Tromba prototype, K-402 as a part.
- *No data, or not constant directivity:* Azura and Autotech round horns, SEOS-24, at-horns prints, wooden ES/A-290 types. Round and exponential horns narrow their beam as frequency rises. In a room used lying, seated and standing, that makes treble depend on where you are.

**A note on "small horns look better" in the coverage model.** The model rates the small 90° horns 0.2 dB *more even* and about 1 dB easier to drive than the ME464. That is an artefact worth recording: in the model a small mouth simply means a wider beam at mid frequencies, and this room likes wide. The model does not know that a small horn cannot be used at 400 Hz. All catalogue candidates fall within −0.3 to +0.2 dB of each other in evenness. **The coverage model cannot choose between horns; the crossover can.**

---

## 9. Alternative coaxial drivers (does another driver open up other horns?)

| Driver | Exit | Low limit | Horn situation | Comment |
|---|---|---|---|---|
| B&C DCX464 | 1.4 inch | 300 Hz [DS] | ME464 | chosen |
| B&C DCX354 | 1.4 inch | 400 Hz [PRESS] | ME464 (350 Hz measured) | smaller, less mid headroom; no gain |
| B&C DCX462 | 2 inch [M] | 300 Hz [M] | no B&C 2 inch horn rated to 300 Hz; would suit BMS 2236 / JBL 2380A | unverified; not researched |
| BMS 4594HE / 4594ND | 2 inch (1.4 inch adapter exists) [M] | 300 Hz [DS, report 20] | BMS 2236 (60×40, 400 Hz) is its own horn | forum comparison on the same horn favours the DCX464 for mid/high blending [FORUM, excerpt]; the two diaphragms are not time-aligned |
| Celestion Axi2050 | 2 inch | 300 Hz–20 kHz, one diaphragm [DS: https://celestion.com/productpdf.php?id=1011] | needs a 2 inch horn; Celestion's own horn is not for sale; on a SEOS-30 its output falls below 600 Hz [FORUM, excerpt] | no mid/high crossover at all, which is attractive, but there is no purchasable horn for it that fits and loads to 400 Hz |
| 18 Sound, RCF, Faital, Radian | – | – | – | I know of no current coaxial compression driver from these makers rated to 300–400 Hz [M]; not searched exhaustively |

Changing the driver does not help: the shortage is in horns, not drivers. With a 2 inch driver the horn choice gets slightly better at 60° (BMS 2236) and no better at 80–90°.

---

## 10. Negative results (recorded so they are not repeated)

1. **No catalogue horn other than the ME464 meets all of: 1.4 inch throat, rated ≤400 Hz, fits 0.70 m, on sale.** The nearest by rating (RCF HF950, "400 Hz") has a 0.30 m mouth; by Keele's rule it holds 90° only down to about 930 Hz.
2. **No published DCX464 measurement at 300–400 Hz on any other catalogue horn.** Forum builders with smaller horns ended at 500–650 Hz.
3. **No independent vertical directivity data for the ME464 exists** (the one press test skipped it). Our aiming study still rests on B&C's small colour map (report 26).
4. **The coverage model does not discriminate between horn shapes** (spread −0.3 to +0.2 dB). The earlier "+0.2 dB for 70° instead of 90°" finding is confirmed in size (ME464 as 70×55: 1.97 dB; as 80×60: 1.87 dB; ideal 90×50 in the same box: 1.83 dB [C]) and is too small to drive the choice.
5. **B&C's own coverage figure changed.** 70×55 on the older PDF; 80×60 "revised 20/10/20" on the newer sheet and the web page. Use 80×60 as nominal and the digitised map (report 26) for anything quantitative.
6. **Taiwan / Asia sourcing: nothing found.** Not a negative finding about availability, only about this search.

## 11. What this means for the decision

- **Keep the ME464 as the catalogue choice.** The reason is now stated properly: it is the only purchasable horn that lets the DCX464 take over at 400 Hz in this box, and 400 Hz is required by the side-by-side 12 inch pair.
- **The only credible way to do better is a custom horn** sized to the box (about 660 mm wide, 90° × 50–60°, about as deep as the ME464). On paper it gains about 120 Hz of pattern control (421 vs 543 Hz [C]) and the 90° the coverage study asked for. It costs a one-off tool or print, and it has no data until built. B&C's remark that OEM customers do not use public horns points the same way. This report does not design it.
- **If cost must come down,** the fallback is not a smaller horn on the same layout. It is a different top (for example a conventional 2-way with the 12s arranged for a higher crossover), which reports 20 and 23 already rejected for the lying-listener cancellation.
- **Before ordering:** ask B&C (mail@bcspeakers.com, published on its datasheets) for beamwidth tables or polar files for ME464 + DCX464, and for the Taiwan distributor. Buy the two DCX464 as a matched pair and measure both on arrival.

## 12. Files

| File | Content |
|---|---|
| `scripts/followup5/candidates/candidates.py` | data table with sources and tags, controls, screening calculations |
| `scripts/followup5/candidates/candidates.json` | the survey data as entered (every horn, URLs, basis of each crossover estimate) |
| `scripts/followup5/candidates/results.json` | computed results per horn |
| `scripts/followup5/candidates/chart_data.json` | six chart-ready series with units and notes: mouth size vs box, lowest crossover, pattern-control frequency, 12 inch pair beamwidth, cost, coverage evenness |
| `scripts/followup5/candidates/run_out.txt` | console output including controls |
| `scripts/followup5/candidates/control_followup4_out.txt` | re-run of the aiming study's control |
