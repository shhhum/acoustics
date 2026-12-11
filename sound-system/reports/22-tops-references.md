## Tops for the sound room: what built systems do, and a 4-point vs 2-point check (historian / system designer)

Scripts and data are in `/private/tmp/claude-501/s/233873943112/scratchpad/tops/historian/`:
- `layout_compare.py` and `layout_compare.json`: a direct-field model with absorptive walls, toed-in 90x40 horns and incoherent summing.
- `hiss_fit_budget.py` and `hiss_fit_budget.json`: amplifier hiss, physical fit, output from sensitivity plus power, and bass-horn mouth sizes.

I did not run any 00audio simulations. Every number below is labelled as computed, datasheet or memory.

### 1. Four-point and two-point layouts in real rooms
- **The Loft (Mancuso / Rosner).** Klipschorns, bi- and tri-amplified. Mancuso asked for 8 JBL tweeters in "chandelier" arrays over the floor, 2 per channel, crossed near 5 kHz. Rosner built the first stereo disco system in 1965 and held it was "better to wrap the audience" in sound. https://daily.redbullmusicacademy.com/2018/02/alex-rosner-interview
  - Klipsch describes the Loft sound as coming from all around, carrying 30–40 ft. https://thevinylfactory.com/features/klipsch-speakers-interview-the-loft-klipschorn/
  - No published floor plan exists. That the corners were used is from memory and unverified.
- **Paradise Garage (Richard Long).** Built-in subs and "little horns" in the corners, on a floor of about 5,000 sq ft. https://en.wikipedia.org/wiki/Richard_Long_(sound_designer) https://daily.redbullmusicacademy.com/2016/05/richard-long-feature
- **Berghain main room.** Opened with 4 Funktion-One Dance Stacks plus Infrabass; replaced in 2023. https://mixmag.net/read/berghain-updates-soundsystem-funktion-one-news
  - Panorama Bar never had a Funktion-One system. It now runs a 4-point Studt Akustik system with 6 subs; one secondary source gives the room as 13 x 4.4 m (about 57 m²). https://electronicbeats.net/the-feed/berghains-panorama-bar-new-soundsystem
- **Public Records NYC, Sound Room.** A stack in each of the four corners: 2 Void Nexus XL subs, an Ojas Quad-15, an Altec 1505B multicell horn and a Faital super-tweeter. The Bar Room also uses 4 corner stacks. Capacity was not found. https://www.prosoundweb.com/global-audio-adds-custom-sound-to-brooklyns-public-records-venue/ https://mmrmagazine.com/global-audio-designs-sound-system-for-public-records/
- **Giant Steps (Brilliant Corners).** 4 stacks of TAD bass plus Klipsch La Scala (DJ Mag, cited via search; the page itself returned 403).
- **Despacio.** 7–8 McIntosh stacks in a ring; sources disagree on the count. Murphy's stated goal was "smooth and musical and not painful". https://www.spinmagazine.com/2013/08/james-murphy-despacio-soundsystem-speakers-video-2manydjs/
- **Precious Hall, Sapporo.** Seven Klipsch horns, Mark Levinson amps, inspired by the Loft. This is from guide sites only; the layout is unverified. https://www.best-of-sapporo-japan.com/precious-hall.html
- **Plastic People.** Funktion-One speakers deep-set in the walls, a low ceiling, capacity 200–400 (sources conflict). https://direct.djmag.com/top100clubs/2011/78/Plastic-People
- **Two-point hi-fi rooms.**
  - Spiritland: a one-off Living Voice 5-way, horn-loaded except the reflex sub, driven by 30 W 300B amps. https://wallpaper.com/lifestyle/living-voice-speaker-system-spiritland-restaurant-london
  - Jazz kissa: mostly JBL or Altec A5/A7 pairs; classical cafés used Tannoy. This comes from a forum, so it is weak evidence.
- **Pattern.** Every verified 4-point dance room is about 100 m² or larger. Only Panorama Bar (about 57 m², and long and narrow) is near our size. The 30–60 m² rooms are 2-point stereo listening bars (memory, unverified).

### 2. Commercial reference tops (datasheet values)
| Model | Drivers / loading | Sensitivity, SPL | Size (W x H x D), weight | Fits 0.78 / 1.0 m top? |
|---|---|---|---|---|
| Danley SH50 https://www.danleysoundlabs.com/products/sh50/ | 2x12 + 4x4 + 1, Synergy horn, 50x50° | 100 dB/2.83 V; 133 dB peak | 711x711x648 mm, 60 kg | yes / yes (11 mm over width) |
| Funktion-One Res 2 | 15 + 8 + 1, all horn-loaded; bands 28–250 / 250–6.5k / 6.5k+ | 102 / 106 / 107 dB/W | 484x975 mm (2022 drawing) or 564x1100 (2015 sheet), 48 kg | no / yes |
| Klipsch La Scala AL5 https://www.klipsch.com/products/la-scala-al-5/ | 15 + 2 + 1, all horn-loaded; crossovers 450 Hz / 4.5 kHz | 105 dB; 131 dB peak (computed from 400 W) | size not retrieved | unverified |
| JBL 4344 https://www.audio-database.com/JBL/speaker/4344-e.html | 15 + 10 + horn + horn | 93 dB/W | 635x1051x435 mm, 96 kg | no / no (too tall) |
| ATC SCM150ASL | 15 + 75 mm dome + 1, crossovers 380 Hz / 3.5 kHz | 117 dB max continuous | 498x884x568 mm, 75 kg | no / yes |
| KV2 ESD15 | coaxial 15 + 1.75, 80x60° | 129 dB peak (third-party price list) | 450x700x450 mm | yes / yes |
| Klipschorn AK6 | 15 corner horn + 1 | 105 dB; 121 dB continuous | 794x1346x718 mm | no |

### 3. Adding a low-mid section
- A horn-loaded kick bin does not fit. A mouth for 100 Hz needs 0.94 m² in full space or 0.47 m² in half space (computed). The top face is 0.50–0.70 m².
- Corner loading would only help if the walls reflected. Here they return only about 0.4 of the energy at 50–100 Hz.
- The Funktion-One F215 (55/60–250 Hz, 102–105 dB, 63 kg) would break the 2.0 m stack limit. https://archive.funktion-one.com/dl/files/F215mkII_2017.pdf
- What works instead is a direct-radiating 15" inside the top, as Res 2 does. 15NW100: 97 dB, 1000 W, 100 L at 40 Hz recommended (datasheet), which computes to 127 dB continuous at 1 m. https://www.bcspeakers.com/en/products/lf-driver/15/8/15NW100

### 4. 4-point vs 2-point in this room (computed)
- **Output needed per stack** for 118 dB peak at the worst seat:
  - 2-point: 132–133 dB at 1 m for seated and standing ears, 136 dB for lying ears.
  - 4-point: 126.5–131 dB, so each box needs about 2–6 dB less.
- **Evenness** across the floor (p5 to p95 spread): about the same, 4.5–6.1 dB for 4-point vs 4.9–8.7 dB for 2-point.
- **Time smear** (gap in arrival between stacks within 10 dB of each other):
  - Median gap is 6–8 ms with 4-point vs about 4 ms with 2-point.
  - The gap exceeds 5 ms over 65–82% of the floor with 4-point vs about 40% with 2-point. That gap is the source of comb filtering, a broken stereo image and smearing.
- **Hot spot.** A seat at (1.0, 5.0) is 0.65 m from a rear stack. The listening area would have to stop at y = 4.3 m, which loses about 20% of the floor.
- **Close listeners.** A lying ear 1.5 m from a stack sits 44° below an HF horn at 1.75 m height. This argues for 60° or wider vertical coverage, or a coaxial driver.
- **Published criticism.** Converging identical sources are called a "comb filtering generator" in a slide deck that is not by Funktion-One. https://www.slideshare.net/slideshow/sound-for-dummies-and-djs/66475534
- **Andrews' view.** He prefers cone mids, because compression drivers cause discomfort when overdriven, and absorptive walls. https://groove.de/2017/05/29/funktion-one-tony-andrews-interview-english/2/

### 5. Hiss and budget
- **Hiss from a horn tweeter** (computed; the DSP noise of -90 dBu is an assumption):
  - DE250 at 108.5 dB, behind a 32 dB-gain pro amp with the DSP in front: about 40 dB SPL at 1 m, 36 dB at 1.5 m. That is audible in ambient sessions.
  - With a low-gain amp (14 dB): about 22 dB at 1 m.
  - Adding a 10 dB passive pad: about 12 dB at 1 m.
  - Forum reports agree hiss is audible near 110 dB horns. https://www.diyaudio.com/community/goto/post?id=7619572
- **Driver cost per stack.**
  - 15NW100: $279 at Thomann. https://www.thomannmusic.com/bc_15nw100_reviews.htm
  - 12CXN76: $477 / £429. https://www.thomannmusic.com/bc_12cxn76_8_8_ohms.htm
  - 10" mid: about $160 (10PS26 used as a proxy).
  - DE250 plus horn: about $200–350 (memory, unverified).
  - That gives roughly $700–1,050 per stack for recipes A and B, and about $1,100–1,800 for C (memory, unverified).
- **Amp channels.**
  - 2-point with 3-way tops: 6 channels plus 4 for subs = 10.
  - 4-point: 12 plus 4 = 16.

### 6. Recipes for this room
All three assume 2-point tops, with the rear subs kept as the decided canceller.
- **A. Cone-mid 3-way (Res 2 lineage).**
  - 15NW100 in 100 L vented at 40–45 Hz, 85 Hz to about 250 Hz.
  - 10" (10MD26, 100 dB, Xmax 1.5 mm) in an 8–12 L sealed chamber on a short waveguide, 250 Hz to 1.6 kHz.
  - DE250 on an 80x60 horn above 1.6 kHz.
  - Fits a 0.64 x 0.78 m top (about 0.28 m³ internal, computed).
  - Main risk: about 0–1 dB of headroom against the 2-point peak target, and matching the 10" beaming at 1.6 kHz.
- **B. 12" coax plus 15" mid-bass.**
  - 12CXN76 (99/105 dB, 80° conical, crossover 1.2 kHz) in about 40 L above 200–250 Hz.
  - 15NW100 below that.
  - The single point source suits lying listeners best.
  - Main risk: about 124 dB continuous per band per stack (computed), which is tight for 2-point club peaks.
- **C. Horn hi-fi (Altec / Ojas / Klipsch lineage).**
  - 15" vented up to about 500 Hz.
  - 2"-exit driver on a 500 Hz horn (mouth about 0.6 m wide).
  - Super-tweeter above about 10 kHz.
  - Main risks: hiss (computed 30–41 dB at 1 m with a standard amp chain), "shouty" mids and narrow beaming at 1.5 m.

**Recommendation:** use 2-point, recipe A or B. A 4-point top layout saves 2–6 dB per box, but it smears timing across most of this small, absorptive floor and puts a hot spot right next to the rear seats.

```json
{"CHART_DATA":{
"req_1m_peak_per_stack_dB":[{"label":"2pt ear0.3","value":136.3},{"label":"2pt ear0.9","value":132.1},{"label":"2pt ear1.6","value":133.0},{"label":"4pt ear0.3","value":131.4},{"label":"4pt ear0.9","value":130.7},{"label":"4pt ear1.6","value":126.5},{"label":"4pt rear-clear ear0.9","value":128.8}],
"uniformity_p5_p95_dB":[{"label":"2pt ear0.3","value":5.1},{"label":"2pt ear0.9","value":4.9},{"label":"2pt ear1.6","value":8.7},{"label":"4pt ear0.3","value":4.5},{"label":"4pt ear0.9","value":4.6},{"label":"4pt ear1.6","value":6.1}],
"arrival_spread_median_ms":[{"label":"2pt ear0.3","value":4.19},{"label":"2pt ear0.9","value":4.53},{"label":"2pt ear1.6","value":3.87},{"label":"4pt ear0.3","value":6.95},{"label":"4pt ear0.9","value":8.32},{"label":"4pt ear1.6","value":6.21}],
"floor_fraction_spread_gt5ms":[{"label":"2pt ear0.9","value":0.44},{"label":"4pt ear0.9","value":0.82},{"label":"2pt ear1.6","value":0.38},{"label":"4pt ear1.6","value":0.65}],
"vertical_angle_from_HF_1p75m_deg":[{"label":"lying d1.5","value":44.0},{"label":"lying d3","value":25.8},{"label":"seated d1.5","value":29.5},{"label":"seated d3","value":15.8},{"label":"standing d1.5","value":5.7}],
"hiss_SPL_1m_dB":[{"label":"DE250 pro chain","value":39.7},{"label":"DE250 amp only","value":29.0},{"label":"DE250 low-gain","value":21.9},{"label":"DE250 low-gain+pad","value":11.9},{"label":"10in cone pro chain","value":31.2},{"label":"2in horn pro chain","value":41.2}],
"commercial_tops":[{"label":"Danley SH50","H_mm":711,"W_mm":711,"kg":60,"peak_dB":133,"fits078":true},{"label":"KV2 ESD15","H_mm":700,"W_mm":450,"kg":35,"peak_dB":129,"fits078":true},{"label":"F1 Res 2","H_mm":975,"W_mm":484,"kg":48,"peak_dB":null,"fits078":false},{"label":"ATC SCM150","H_mm":884,"W_mm":498,"kg":75,"cont_dB":117,"fits078":false},{"label":"JBL 4344","H_mm":1051,"W_mm":635,"kg":96,"fits078":false},{"label":"Klipschorn AK6","H_mm":1346,"W_mm":794,"kg":100,"cont_dB":121,"fits078":false}],
"driver_cont_SPL_1m_computed":[{"label":"15NW100 1000W","value":127.0},{"label":"10MD26 350W","value":125.4},{"label":"12PE32 250W","value":125.0},{"label":"DE250 60W","value":126.3},{"label":"12CXN76 LF 350W","value":124.4},{"label":"12CXN76 HF 80W","value":124.0}],
"bass_horn_mouth_m2":[{"label":"80Hz","full":1.463,"half":0.731},{"label":"100Hz","full":0.936,"half":0.468},{"label":"150Hz","full":0.416,"half":0.208},{"label":"250Hz","full":0.15,"half":0.075}],
"amp_channels":[{"label":"2pt 3-way tops + 4 subs","value":10},{"label":"4pt 3-way tops + 4 subs","value":16}]
}}
```