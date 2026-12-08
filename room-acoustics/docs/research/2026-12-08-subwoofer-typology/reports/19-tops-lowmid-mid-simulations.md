## Low-mid and mid tops: simulation report

**Workspace:** "Sound room tops - low-mid and mid", https://simulator.00aud.io/app/workspaces/cmxeicoze0001jn06phjry7rb. It is a draft, final revision 21, and the session is ended.
**Runs:**
- `cmxeifh39000nkt06tyhqts2y`: low-mid, 11 enclosures
- `cmxeijbhb0017jn06nneacd40`: mids, 6 enclosures
- `cmxeikw1m0011kt06mh7vbkic`: coaxial LF sections, 2 enclosures

**How the numbers were made:**
- Every number below is simulated, or computed from simulated curves, unless it is labelled otherwise.
- Settings: half space, 1 m, physical upper-response model (voice-coil inductance included). The simulator adds 0.1 Ω series resistance by default.
- Drive was 2.83 V. I checked this as current × |Z| = 2.828 V for every enclosure. The simulator's own "sensitivity" and "maxSpl" figures are ignored; sensitivity here is the mean of the SPL curve.

**Drivers:**
- Every B&C model you named is in the catalogue: 8NDL51, 8PE21, 10NDL64, 10NW64, 12NDL76, 12NDL88, 12PE32, 12MH32, 15NDL76, 15NW100, 15TBX100. I simulated a subset.
- On catalogue T/S figures, 18 Sound's 12NLW9410, 15NLW9401 and 15LW1401 are not clearly better than the B&C equivalents.
- I did not search Faital.

### Method and assumptions (scripts in `/private/tmp/claude-501/s/233873943112/scratchpad/tops/lowmid/`)
- **Room allowance G** (on top of free field):
  - +6 dB at or below 150 Hz: floor plus corner walls whose reflected energy is only 0.4–0.6.
  - +3 dB at or above 250 Hz: floor only, because the walls are close to anechoic there.
  - Interpolated on a log scale in between.
  - So the required simulated level at 1 m in half space is L(3 m) + 9.54 + 6.02 − G.
- **Crossover:** LR4 high-pass at fc, with the system EQ'd flat to the target in the passband. Excursion is checked from 0.6·fc upward. Vented boxes also need a subsonic high-pass around 0.7·Fb, because the run shows excursion rising below Fb.
- **Thermal limit:** continuous AES voltage Vth = √(Pe·Znom). Peaks are allowed 4× AES power (+6 dB). That is a rating convention I am stating from memory, not datasheet values for these parts.
- **2-point vs 4-point** (`point_count_requirement.py`):
  - Assumes omnidirectional tops, an incoherent sum and the worst seat in the 1.5–5 m listening area.
  - For 118 dB at every seat, each top must make **120.1 dB at 3 m in a 2-point layout but only 113.8 dB in a 4-point layout**, which is 6.3 dB less per top.
  - The level spread across the area is about 10.4 dB in both layouts.

### Low-mid results (headroom in dB at fc = 100 Hz; positive means it passes)
"3-way" means the low-mid plays up to 400 Hz; "2-way" means it plays up to 1 kHz.

| Candidate | Net L / Fb | Sens. 2.83 V | 2-pt 3-way: voltage / excursion | 4-pt 3-way: voltage / excursion | 2-pt / 4-pt 2-way: voltage |
|---|---|---|---|---|---|
| 2×12NW100 vented | 110 / 52 | 99.1 | **+3.3 / +6.8** | +9.6 / +13.1 | −3.6 / +2.7 |
| 2×12NW100 sealed | 80 | 98.4 | +3.2 / +4.5 | +9.5 / +10.8 | −3.6 / +2.7 |
| 2×10NDL88 vented | 55 / 60 | 98.6 | +1.5 / +2.2 | +7.8 / +8.5 | −2.1 / **+4.2** |
| 1×15NW100 vented | 100 / 48 | 94.9 | −2.2 / +4.6 | **+4.1 / +10.9** | −8.9 / −2.6 |
| 1×12NW100 vented | 60 / 55 | 93.3 | −2.5 / +1.0 | +3.8 / +7.3 | −9.6 / −3.3 |
| 15CXN88 coaxial LF, vented | 90 / 52 | 98.2 | −1.2 / +5.4 | +5.1 / +11.7 | −5.1 / +1.2 |
| 15NW76 kick horn (0.6 m path, 0.30 m² mouth) | about 81 L horn + 40 L rear | 105.3 | +6.5 / +6.3 | +12.8 / +12.6 | −8.1 / −1.8 |

**Sealed vs vented:**
- Same driver, vented gives +2.5 to +4 dB of excursion headroom near 80–100 Hz.
- Group delay at 100 Hz from the box alone: 1.5–2.0 ms vented vs 1.2–1.6 ms sealed. The LR4 crossover sum adds far more: 5.6 / 4.5 / 3.75 ms at fc = 80 / 100 / 120 Hz.
- Port speed at fc for the 2-point demand: 3–8 m/s at 100 Hz, but 14–17 m/s at 80 Hz for the 100 mm ports.

**Choice of fc:**
- At 80 Hz, 2-point excursion headroom goes negative for the single 12" (−1.5 vented, −5.4 sealed) and the dual 10" (−0.1).
- 100 Hz is the sensible crossover. 120 Hz adds 2–5 dB more but asks more of the subs.

**Negative results:**
1. **The 15" kick horn does not fit.** The fold tool failed in a 660 × 520 × 720 mm section: path 36% too long, driver collides with the walls, and the throat chamber ends up 24 L against a 3 L target. Its total volume is above the 40–120 L budget. It also falls 3 dB by 560 Hz.
2. **The 12" kick horn** response is peaky (106.5 dB at 200 Hz, 93.7 dB at 100 Hz).
3. **Heavy kick cones cannot reach 1 kHz.** The 12NW100 and 15NW100 (Le 1.9 mH, Mms 119–173 g) are −3 dB at about 590–750 Hz in the lumped model. With a 1 kHz top end they fall −9 to −10 dB short in 2-point use.

### Mid (300 Hz to 1.0 kHz, LR4; headroom in dB)

| Candidate | Rear chamber | Sens. 2.83 V | 2-pt: voltage / excursion | 4-pt: voltage / excursion | 8.5 V(pk) per driver, 2-pt |
|---|---|---|---|---|---|
| **8NSM64 on 0.35 m horn, 0.5×0.25 m mouth** | 3 L | 104.5 | **+0.4 / +3.9** | **+6.7 / +10.2** | 85 V |
| 10NSM76 on 0.4 m horn, 0.6×0.3 m mouth | 4 L | 104.5 | −0.1 / +10.6 | +6.2 / +16.9 | 115 V |
| 8MDN51 on the same horn | 6 L | 103.0 | −5.3 / +13.5 | +1.0 / +19.8 | 147 V |
| 8MDN51 direct radiator | 8 L | 95.5 | −9.2 / +3.4 | −2.9 / +9.7 | 230 V |
| 10NW64 direct radiator | 12 L | 94.1 | −8.6 / +6.6 | −2.3 / +12.9 | 263 V |
| 6MDN44 direct radiator | 3 L | 94.6 | −9.0 / −8.7 | −2.7 / −2.4 | 224 V |

- **Direct-radiating mids fail both layouts on voltage.** The 6.5" also fails on excursion.
- **Extending the mid to 1.2 kHz** costs the 8NSM64 horn 1.5 dB and the 10NSM76 horn 4 dB, because the horn's response falls above 1 kHz.
- **Below the horn's flare cutoff (about 183 Hz)** the 8NSM64 unloads. With fc = 250 Hz its excursion headroom drops to +0.7 dB, so use fc of 300 Hz or higher.

**Beaming (computed: rigid piston, −6 dB where 2J1(v)/v = 0.5; break-up is not modelled):**

| Cone | ka = 1 / ka = 2 | −6 dB beamwidth |
|---|---|---|
| 12" | 424 / 847 Hz | 139° at 1 kHz, 103° at 1.2 kHz |
| 15" | 331 / 662 Hz | 94° at 1 kHz |
| 10" | 541 / 1082 Hz | — |
| 8" | 652 / 1305 Hz | — |
| 6.5" | 842 / 1684 Hz | — |

**Pattern-control limit of a horn mouth (Keele rule, from memory): f = 25,000 / (W[m] × θ[deg]):**
- 0.5 m mouth: 90° holds down to 556 Hz, 60° down to 833 Hz.
- 0.6 m mouth: 90° holds down to 463 Hz.

**Upper frequency limits from the 00 Bits catalogue** (the datasheet frequency range, not a break-up measurement): 12NW100 and 15NW100 1.5 kHz; 12NDL76 2 kHz; 8NSM64 2 kHz; 10NSM76 3.5 kHz; 8MDN51 4 kHz.

### 2-way vs 3-way (cone side)
- **Directivity:** a 15" matches a 90° horn at about 1 kHz (94°). A 12" is still 139° wide at 1 kHz and needs about 1.2 kHz to match, which is at or above its rated range.
- **Doppler intermodulation** (computed, β = 2πf₂x/c; each sideband ≈ 20·log10(β/2)):

| Case | Sideband level |
|---|---|
| 2-way 12": kick at 5 mm modulating a 1 kHz vocal | −26.8 dB (about 6%) |
| 2-way 15": kick at 4 mm modulating a 1 kHz vocal | −28.7 dB |
| 3-way low-mid carrying 300 Hz | −37.2 dB |
| 3-way horn mid at 0.6 mm, 1 kHz | −45 dB |

- The 3-way also takes the kick excursion out of the vocal band. That matters most for the quiet ambient sessions.
- **Efficiency:** the 2-way woofer needs 92–111 V at 1 kHz even in a 4-point layout. The 3-way mid horn needs 41 V (4-point) or 85 V (2-point).

### Recommendations (ranked)

| Rank | Layout | Top | Low-mid | Mid | Crossovers | Amp V(pk) / about W per driver at 8 Ω |
|---|---|---|---|---|---|---|
| 1 | 2-point | 3-way, 1.0 m variant | 2×12NW100 vented 110 L, Fb 52 | 1×8NSM64 horn, 3 L rear | 100 Hz / 300 Hz / about 1 kHz to the compression driver | Low-mid 122 V (about 1.9 kW each); mid 85 V (about 0.9 kW) |
| 2 | 4-point | 3-way, 0.78 m variant | 1×15NW100 vented 100 L, Fb 48 (or 1×12NW100 vented 60 L) | 8NSM64 horn | 100 / 300 / about 1 kHz | Low-mid 111 V (about 1.5 kW); mid 41 V (about 0.2 kW) |
| 3 | 4-point only | 2-way | 15CXN88 coaxial, vented 90 L, a point source | — | 100 Hz / coax HF at about 1 kHz | 110 V (about 1.5 kW); headroom +1.2 dB |
| 3 (alt.) | 4-point only | 2-way | 2×10NDL88 vented 55 L | — | 100 Hz / 1.4" compression driver at about 1 kHz | Headroom +4.2 dB |
| Not advised | 2-point | 2-way | — | — | — | Every candidate is −2 to −10 dB short |

- **Average power** at a 12 dB crest factor is about 1/16 of the peak figures above.
- **Fit caveats:** two 12" drivers (315 mm frames) need about 650 mm of baffle height, so option 1 only fits the 1.0 m variant.
- **Seats close to the tops:** the 4-point tops still give 10 dB of level spread across the area.

### Limits of the model
The simulator is lumped/1-D. It does not model break-up, directivity, the horn's high-order modes, Bl(x) nonlinearity or port noise. Everything above the 8"–12" ka = 1 frequencies should be checked by measurement.

**Files** (all in `/private/tmp/claude-501/s/233873943112/scratchpad/tops/lowmid/`):
- `analyse_lowmid.py`
- `analyse_mid.py`
- `summarize.py`
- `point_count_requirement.py`
- `point_count_requirement.json`
- `run1_lowmid_curves.json`
- `run2_mid_curves.json`
- `run3_coax_curves.json`
- `run1_lowmid_analysis.json`
- `run2_mid_analysis.json`
- `run2_mid_analysis_fu1000.json`
- `run2_mid_analysis_fu1200.json`
- `run3_coax_analysis.json`
- `summary.json`
- `CHART_DATA.json`
- `bc_12_15_search.json`

```json CHART_DATA
{"lowmid_spl_2p83V_halfspace_1m":{"freq_Hz":[60,80,100,120,150,200,300,400,500,700,1000,1500],"series":{"LM1 1x12NW100 sealed 45L":[82.9,85.6,87.8,89.4,91.3,93.3,94.4,93.7,92.4,89.8,87.0,83.3],"LM2 1x12NW100 vented 60L Fb55":[94.9,91.2,90.8,91.4,92.5,93.9,94.7,93.8,92.4,89.9,87.1,83.3],"LM3 1x15NW100 sealed 70L":[87.0,89.7,91.7,93.0,94.4,95.3,95.2,94.1,92.7,90.4,87.7,84.1],"LM4 1x15NW100 vented 100L Fb48":[95.0,93.6,93.9,94.4,95.1,95.7,95.3,94.2,92.8,90.4,87.7,84.1],"LM5 2x10NDL88 sealed 40L":[87.0,90.0,92.3,94.0,96.0,97.9,99.7,100.0,99.7,98.2,96.1,92.8],"LM6 2x10NDL88 vented 55L Fb60":[98.1,96.9,96.1,96.5,97.3,98.6,100.0,100.2,99.8,98.3,96.1,92.8],"LM7 2x12NW100 sealed 80L":[88.8,91.6,93.8,95.4,97.3,99.2,100.3,99.6,98.3,95.8,93.0,89.4],"LM8 2x12NW100 vented 110L Fb52":[99.1,96.4,96.5,97.1,98.3,99.7,100.5,99.7,98.3,95.8,93.1,89.4],"LM9 1x12NDL76 vented 50L Fb60":[94.2,94.7,94.2,94.6,95.5,96.7,98.0,98.4,98.3,97.2,95.5,92.5],"LM10 15NW76 kick horn 0.6m mouth 0.30m2":[91.2,95.9,100.2,103.8,107.3,106.2,106.0,104.6,102.9,97.8,90.8,80.7],"LM11 12NW100 kick horn 0.5m mouth 0.25m2":[86.1,90.0,93.7,97.3,103.1,106.5,103.2,102.5,97.7,91.6,84.6,73.8],"C1 12CXN88 coax LF vented 50L Fb60":[94.5,94.5,93.9,94.2,95.1,96.4,97.7,98.0,97.7,96.5,94.4,91.3],"C2 15CXN88 coax LF vented 90L Fb52":[96.0,96.6,97.0,97.4,98.0,98.5,98.7,98.4,97.8,96.5,94.6,91.6]}},"mid_spl_2p83V_halfspace_1m":{"freq_Hz":[150,200,250,300,400,500,700,1000,1200,1500,2000,2500],"series":{"M1 8MDN51 sealed 8L direct":[88.7,91.1,92.9,94.1,95.4,95.8,95.6,94.1,93.3,91.7,89.5,87.6],"M2 6MDN44 sealed 3L direct":[85.7,88.9,91.0,92.4,93.8,94.4,94.8,94.5,94.2,93.4,92.0,90.6],"M3 10NW64 sealed 12L direct":[90.2,92.0,93.1,93.8,94.3,94.4,94.1,93.0,92.4,91.2,89.4,87.7],"M4 8NSM64 mid horn 0.35m 0.012-0.125m2":[90.2,97.5,104.7,105.2,104.0,105.2,104.1,102.5,101.5,97.6,91.5,85.6],"M5 10NSM76 mid horn 0.4m 0.018-0.18m2":[93.7,102.9,106.1,105.1,106.0,106.3,104.6,99.6,96.5,91.3,84.3,78.2],"M6 8MDN51 on mid horn 0.35m rear 6L":[94.7,100.2,105.6,106.8,104.7,105.0,102.3,97.4,95.3,90.3,83.7,77.8]}},"lowmid_margins_fc100_dB":[{"label":"LM1 1x12NW100 sealed 45L","sens_2p83V":92.5,"V_2pt_3way":-2.7,"X_2pt_3way":-1.5,"V_4pt_3way":3.6,"X_4pt_3way":4.8,"V_2pt_2way":-9.6,"V_4pt_2way":-3.3,"X_2pt_fc80":-5.4,"X_2pt_fc120":1.6},{"label":"LM2 1x12NW100 vented 60L Fb55","sens_2p83V":93.3,"V_2pt_3way":-2.5,"X_2pt_3way":1.0,"V_4pt_3way":3.8,"X_4pt_3way":7.3,"V_2pt_2way":-9.6,"V_4pt_2way":-3.3,"X_2pt_fc80":-1.5,"X_2pt_fc120":3.4},{"label":"LM3 1x15NW100 sealed 70L","sens_2p83V":94.4,"V_2pt_3way":-2.3,"X_2pt_3way":2.6,"V_4pt_3way":4.0,"X_4pt_3way":8.9,"V_2pt_2way":-8.9,"V_4pt_2way":-2.6,"X_2pt_fc80":-1.3,"X_2pt_fc120":5.8},{"label":"LM4 1x15NW100 vented 100L Fb48","sens_2p83V":94.9,"V_2pt_3way":-2.2,"X_2pt_3way":4.6,"V_4pt_3way":4.1,"X_4pt_3way":10.9,"V_2pt_2way":-8.9,"V_4pt_2way":-2.6,"X_2pt_fc80":1.8,"X_2pt_fc120":7.1},{"label":"LM5 2x10NDL88 sealed 40L","sens_2p83V":97.7,"V_2pt_3way":1.0,"X_2pt_3way":-0.9,"V_4pt_3way":7.3,"X_4pt_3way":5.4,"V_2pt_2way":-2.1,"V_4pt_2way":4.2,"X_2pt_fc80":-4.7,"X_2pt_fc120":2.3},{"label":"LM6 2x10NDL88 vented 55L Fb60","sens_2p83V":98.6,"V_2pt_3way":1.5,"X_2pt_3way":2.2,"V_4pt_3way":7.8,"X_4pt_3way":8.5,"V_2pt_2way":-2.1,"V_4pt_2way":4.2,"X_2pt_fc80":-0.1,"X_2pt_fc120":4.5},{"label":"LM7 2x12NW100 sealed 80L","sens_2p83V":98.4,"V_2pt_3way":3.2,"X_2pt_3way":4.5,"V_4pt_3way":9.5,"X_4pt_3way":10.8,"V_2pt_2way":-3.6,"V_4pt_2way":2.7,"X_2pt_fc80":0.6,"X_2pt_fc120":7.6},{"label":"LM8 2x12NW100 vented 110L Fb52","sens_2p83V":99.1,"V_2pt_3way":3.3,"X_2pt_3way":6.8,"V_4pt_3way":9.6,"X_4pt_3way":13.1,"V_2pt_2way":-3.6,"V_4pt_2way":2.7,"X_2pt_fc80":4.1,"X_2pt_fc120":9.3},{"label":"LM9 1x12NDL76 vented 50L Fb60","sens_2p83V":96.8,"V_2pt_3way":-2.9,"X_2pt_3way":-0.8,"V_4pt_3way":3.4,"X_4pt_3way":5.5,"V_2pt_2way":-5.1,"V_4pt_2way":1.2,"X_2pt_fc80":-3.1,"X_2pt_fc120":1.4},{"label":"LM10 15NW76 kick horn 0.6m mouth 0.30m2 (does not fit)","sens_2p83V":105.3,"V_2pt_3way":6.5,"X_2pt_3way":6.3,"V_4pt_3way":12.8,"X_4pt_3way":12.6,"V_2pt_2way":-8.1,"V_4pt_2way":-1.8,"X_2pt_fc80":0.9,"X_2pt_fc120":11.2},{"label":"LM11 12NW100 kick horn 0.5m mouth 0.25m2","sens_2p83V":102.3,"V_2pt_3way":6.1,"X_2pt_3way":1.8,"V_4pt_3way":12.4,"X_4pt_3way":8.1,"V_2pt_2way":-12.0,"V_4pt_2way":-5.7,"X_2pt_fc80":-3.2,"X_2pt_fc120":6.3},{"label":"C1 12CXN88 coax LF vented 50L Fb60","sens_2p83V":96.4,"V_2pt_3way":-2.2,"X_2pt_3way":2.7,"V_4pt_3way":4.1,"X_4pt_3way":9.0,"V_2pt_2way":-5.2,"V_4pt_2way":1.1,"X_2pt_fc80":0.4,"X_2pt_fc120":5.0},{"label":"C2 15CXN88 coax LF vented 90L Fb52","sens_2p83V":98.2,"V_2pt_3way":-1.2,"X_2pt_3way":5.4,"V_4pt_3way":5.1,"X_4pt_3way":11.7,"V_2pt_2way":-5.1,"V_4pt_2way":1.2,"X_2pt_fc80":2.7,"X_2pt_fc120":7.8}],"mid_margins_fc300_fu1000_dB":[{"label":"M1 8MDN51 sealed 8L direct","sens_2p83V":95.5,"V_2pt":-9.2,"X_2pt":3.4,"V_4pt":-2.9,"X_4pt":9.7},{"label":"M2 6MDN44 sealed 3L direct","sens_2p83V":94.6,"V_2pt":-9.0,"X_2pt":-8.7,"V_4pt":-2.7,"X_4pt":-2.4},{"label":"M3 10NW64 sealed 12L direct","sens_2p83V":94.1,"V_2pt":-8.6,"X_2pt":6.6,"V_4pt":-2.3,"X_4pt":12.9},{"label":"M4 8NSM64 mid horn","sens_2p83V":104.5,"V_2pt":0.4,"X_2pt":3.9,"V_4pt":6.7,"X_4pt":10.2},{"label":"M5 10NSM76 mid horn","sens_2p83V":104.5,"V_2pt":-0.1,"X_2pt":10.6,"V_4pt":6.2,"X_4pt":16.9},{"label":"M6 8MDN51 on mid horn","sens_2p83V":103.0,"V_2pt":-5.3,"X_2pt":13.5,"V_4pt":1.0,"X_4pt":19.8}],"per_top_level_needed_at_3m_dB":[{"label":"4-point","value":113.8},{"label":"2-point","value":120.1}],"cone_beamwidth_minus6dB_deg_180_means_no_minus6_point":[{"label":"6.5in","ka1_Hz":842,"ka2_Hz":1684,"bw6_1000":180,"bw6_1200":180,"bw6_1500":180},{"label":"8in","ka1_Hz":652,"ka2_Hz":1305,"bw6_1000":180,"bw6_1200":180,"bw6_1500":149},{"label":"10in","ka1_Hz":541,"ka2_Hz":1082,"bw6_1000":180,"bw6_1200":174,"bw6_1500":106},{"label":"12in","ka1_Hz":424,"ka2_Hz":847,"bw6_800":180,"bw6_1000":139,"bw6_1200":103,"bw6_1500":77},{"label":"15in","ka1_Hz":331,"ka2_Hz":662,"bw6_800":133,"bw6_1000":94,"bw6_1200":75,"bw6_1500":59}],"keele_pattern_control_Hz":[{"W_m":0.3,"theta60":1389,"theta75":1111,"theta90":926},{"W_m":0.4,"theta60":1042,"theta75":833,"theta90":694},{"W_m":0.5,"theta60":833,"theta75":667,"theta90":556},{"W_m":0.6,"theta60":694,"theta75":556,"theta90":463}],"lr4_summed_group_delay_ms":[{"label":"80 Hz","value":5.63},{"label":"100 Hz","value":4.5},{"label":"120 Hz","value":3.75}],"doppler_sideband_dB":[{"label":"2-way 12in kick 5mm / 1kHz","value":-26.8},{"label":"2-way 15in kick 4mm / 1kHz","value":-28.7},{"label":"3-way low-mid 5mm / 300Hz","value":-37.2},{"label":"3-way mid horn 0.6mm / 1kHz","value":-45.2}]}
```