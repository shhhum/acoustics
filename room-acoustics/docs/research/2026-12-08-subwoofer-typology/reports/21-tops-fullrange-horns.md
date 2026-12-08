## Horn-designer report: full-range horn tops (MEH, kick bin, horn mid)

**Workspace:** "Sound room tops - full-range horns", https://simulator.00aud.io/app/workspaces/cmxeicvjo0007jn06w1xcl71s. It is a draft. Final revision is **11**; the session is ended.
**Runs:** cmxeigbuy000rkt06drcnol3e (rev 2), **cmxeiiibg000rjn0612kl3z2m (rev 10, all 9 candidates)**, cmxeij5om000zjn06fi19nngc (MEH2 entry at 5 cm), cmxeilpsg0007jw06p0hi94gx (entry side-branch test + MEH3b), cmxeimaoo0013kt06cc7mvxox (horn-mid and kick variants), cmxeip475000bjw06u73ox3kz (rev 11 check).
**Convention for every number:** simulated at **2.83 V per channel** (I×|Z| = 2.83 V checked in every band), 1 m, half-space. "118 dB at 3 m" means 127.5 dB at 1 m. Horns use the physical upper-response model. The direct-radiator (DR) baselines ran in the simulator's "estimated" mode, which ignores voice-coil inductance and so flatters them slightly above about 500 Hz. Sensitivities come from the curve, not from the catalogue figure.

### Drivers the catalogue did not have
- **No compression drivers at all:** DE750, DE780, DCX464, ND1460 and BMS 4550 all came back empty.
- **What I used instead:** a muted B&C 4NDF34 sits at the 1.4" throat (9.95 cm², 0 V) so the throat has a moving diaphragm. **The HF band is not simulated.**
- **Correction to the brief:** the DE750TN is a **2-inch-throat** driver (107.5 dB, 0.8 kHz recommended crossover, per bcspeakers.com DE750TN page). For 1.4" use the DE980TN, DE82TN or DE780TN (B&C URLs found, specs not verified).

### Geometry (computed)
- **MEH2:** conical horn 0.995 → 84 cm² over 0.07 m, then → 0.254 m² (0.635 × 0.40 m mouth) at 0.55 m. About 60°H × 40°V; depth about 0.64 m including the CD.
  - Mids: 4× **6NSM51** (wired 2s2p, 8 Ω). Front chamber 0.4 L total, 4 ports totalling 48 cm² × 25 mm, sealed rear 6 L total.
- **MEH3b (saved at rev 11):** same throat, then conical to 741 cm² at 0.28 m and 1750 cm² at 0.45 m, then exponential to 0.62 × 0.66 m (0.409 m²) at 0.65 m.
  - Mids enter at **5 cm**, where the horn is only 55 cm² across, so the 48 cm² of ports must be slots in all four walls.
  - 2× **10NW64** in parallel (4 Ω) enter at **0.28 m**. Front chamber 1 L, ports 60 cm² × 20 mm, rear 24 L.
  - Outside size about 0.70 m tall, so it fits either sub (top limit 0.78 m or 1.0 m). Depth is about 0.72 m with the CD, so the CD must sit in the triangle of space behind the toed-in cabinet.
- **Kick bins:**
  - 15NW76: throat 500 cm², exponential to 0.62 × 0.45 m over 0.52 m, front chamber 2 L, rear 35 L.
  - 12NDL76: throat 300 cm², to 0.62 × 0.40 m over 0.58 m, front 1 L, rear 20 L.
- **Horn mid:** 8MDN51, throat 130 cm², exponential to 0.45 × 0.30 m over 0.26 m.

### Simulated results (full numbers in CHART_DATA)
| Band (crossover window) | dB @2.83 V | ripple | Zmin | V for 118@3 m | excursion at band bottom / Xmax |
|---|---|---|---|---|---|
| MEH2 mids 160–1000 Hz | **105.5** | 4.7 | 7.3 | 35.6 V | 1.2/2.8 mm |
| MEH3b low-mids 100–250 Hz (4 Ω) | **104.6** | 7.3 | 3.7 | 39.8 V | 4.4/6 mm |
| MEH3b mids 250–1000 Hz | **105.1** | 4.4 | 7.3 | 37.6 V | 0.7/2.8 mm |
| Kick 15NW76 100–400 Hz | 105.3 | 8.3 | 6.5 | 36.7 V | 2.9/8 mm |
| Kick 12NDL76 100–400 Hz | 105.3 | 10.2 | 7.1 | 36.5 V | 3.7/7 mm |
| Horn mid 8MDN51 300–1000 Hz | 103.4 | 6.2 | 5.8 | 45.7 V | 1.5/6 mm |
| DR 12NDL76 vented 50 L, 90–1200 Hz | 96.6 | 4.5 | 5.5 | **99.8 V** | **9.0/7 mm** |
| DR 15NW76 vented 90 L | 97.4 | 4.3 | 5.5 | 90.9 V | 6.6/8 mm |
| DR 10NW64 vented 25 L (3-way low-mid) | 92.0 | 2.8 | 5.6 | **169 V** | **16/6 mm** |
| DR 8MDN51 sealed 6 L (3-way mid) | 95.0 | 1.6 | 5.3 | 120 V | 2.7/6 mm |

- **Horns are about 8 dB more sensitive than direct radiators from 100 Hz to 1 kHz.** In amplifier terms that is about 6× less voltage and power. Excursions are before any high-pass filter.
- **Thermal load (computed):** the power behind a 118 dB peak divided by about 16 (12 dB crest). Every horn band is then under 30% of its rated power.
- **Group delay at the bottom of each band:** 2–4 ms for the horns; the highest is 4.7 ms near 200 Hz in MEH2.

**Entry notches set the crossovers (simulated):**
- **Mid entry at 7 cm:** notch at **1655 Hz**, about 20 dB deep. The quarter-wave estimate c/4d gives 1225 Hz.
- **Mid entry at 5 cm:** notch at **1957 Hz** (estimate 1715 Hz). So mids to CD crossover at **≤ 1 kHz, LR4**.
- **Low-mid entry at 0.28 m:** dips at 600 Hz (−10 dB) and 1.45 kHz (−29 dB). So low-mid to mid crossover at **about 250 Hz**.
- **Ports cost the throat (CD) path:** muted mid ports remove 4–5 dB from 400 Hz to 1 kHz and **9 dB at about 1.25 kHz**, falling to about 1 dB above 2.5 kHz. The stand-in is a cone, so treat this as a proxy for the CD loss.
- **Bandwidth limits:**
  - MEH2 mids reach only about 160 Hz at −6 dB. Used alone over the subs, it needs the subs crossed at about 150 Hz.
  - **Negative result:** the 8MDN51 horn mid never passes about 1.05–1.1 kHz at −6 dB, whatever the compression ratio (1.2/1.7) or front chamber (0.1–0.25 L). Its mass corner 2Fs/Qts is 700 Hz (computed), so 300–1500 Hz is not reachable with it.
  - The kick bin's rear-chamber size (35 → 60 L) changed almost nothing.

**Fit (fold tool):**
- The straight 15" kick bin does **not** fit 660 × 500 × 700 mm: the driver crosses the shell.
- For the 12" kick bin, the tool's smallest-cabinet search proposes about 660 × 539 × 510 mm (181 L). That size was not checked for errors, and the 720 mm-deep fold I tried showed collisions.
- The fold tool does not handle multiple-entry horns.

### Pattern control and coverage (computed)
- **Keele limit, f = 25300/(θ·W):**
  - MEH2: horizontal 664 Hz, vertical **1.58 kHz**.
  - MEH3b: 680 Hz / 958 Hz.
  - A 90° horizontal horn 0.64 m wide controls down to 439 Hz.
- **Needed coverage:** about ±40° horizontal and 0 to −43° vertical (tilt down about 15°).
- **2-point vs 4-point (direct field above about 300 Hz, 60×40 horn):**
  - Per-top on-axis level for the median seat to reach 118 dB: **130.9 dB @1 m (2-point) vs 126.6 dB (4-point)**.
  - Seat spread (P90−P10): 6.9 dB vs 5.5 dB.
  - With omnidirectional sources: 127.9 vs 124.0 dB, spread 4.9 vs 2.3 dB.
  - **4-point needs about 4 dB less per top and is more even.** In 2-point, the MEH3b low-mids would need about 59 V and about 6.6 mm excursion (over Xmax) at 100 Hz, so they need 2×12" or a 4-point layout.
- **Vertical lobing at crossover, two equal sources (computed):**
  - 2-way DR (spacing 0.38 m, 1.2 kHz): first null at ±22°; −6 dB for a listener lying or seated at 1.5 m.
  - 8" mid + CD, stacked mouths: −15 to −29 dB nulls for lying listeners at 1.5 m.
  - Kick bin + mid/high horn crossed at 300 Hz: at most −2 dB.
  - MEH: under 0.2 dB, because the entries sit along the horn axis.

### What the 1-D simulator cannot tell you
- Polar response, beamwidth narrowing and mouth diffraction.
- Diffraction and reflection of CD sound at the port holes.
- Anything in the CD band: no CD model exists here, and plane waves only hold below about 2.3 kHz at the mid entry and about 570 Hz at the low-mid entry.
- Cone break-up: ka = 1 for the 6NSM51 is at 809 Hz (computed).
- Bend losses, power compression, and air nonlinearity at the throat.
- Near-field: for a 0.66 m mouth, D²/λ is about 5 m at 4 kHz, so listeners at 1.5–5 m are in the mouth's near field. A conical horn reduces this.

### Buildability, references and cost
- **MEH3b build:** about 8 panels at 3–4 compound angles; precise slots near the throat; front chambers need plugs so the cones' volume stays small; drivers serviced through rear chamber lids; 3 amplifier channels plus DSP delays.
- **Danley SH50 (danleysoundlabs.com, fetched):** 50°×50°, 28×28×25.5 in (0.71 m cube), 2×12" + 4×4" + 1" CD, 100 dB at 2.83 V in full space, 127 dB continuous / 133 dB peak, 60 kg. It nearly fits this envelope, but 50° is narrow for 2-point.
- **Danley SH96:** 4×15" + 6×4" + 1.4", 90×60°, 45 in tall. Too large.
- **SynTripP (diyAudio thread):** 2× B&C 10CL51 + CD. Builders call it hard to build. Not verified further.
- **PM60/PM90:** not found. Unverified.
- **Driver cost per MEH3b top, from memory and unverified:** about €1.2–1.4k (CD + 4×6NSM51 + 2×10NW64). A conventional 2-way (12" + 1.4") is about €0.5–0.6k.

### Verdict
- **Club nights:**
  - **Worth it: a MEH3-class top.** It is about 8 dB more efficient than any DR top that fits, keeps excursion and voltage low (low distortion), has one arrival with no crossover lobing, and needs 3 channels.
  - **Direct radiators fail the target.** A 2-way DR top needs about 100 V and over-Xmax excursion for 118 dB at 3 m. A single-10" 3-way is not viable.
  - **Kick bin + horn** matches the horns' kick-band sensitivity (105 dB) but does not fit the 0.78 m stack. On the 1.0 m sub it is possible, but then needs a separate mid/high horn.
- **Deep listening:** the MEH's coherence for lying listeners at 1.5 m is its strongest advantage. The risks:
  - It is only partly simulated (no CD, no polars).
  - Vertical control is weak below 1–1.6 kHz.
  - A DIY build needs prototype measurement and iteration.
  - Recommendation: build one MEH3b prototype, or audition an SH50, before committing. A 4-point layout halves the per-top demand.

**Files** in /private/tmp/claude-501/s/233873943112/scratchpad/tops/horn-meh/:
- Scripts: geometry.py, metrics.py, analyze.py, final_calc.py, points_2v4.py, chart_data.py
- Run outputs: run1.json, run2.json, run3_meh2_entry5cm.json, run4_sidebranch_meh3b.json, run5_hornmid_kick.json
- Computed tables: band_table.json, lobing.json, pattern_control.json, points_2v4.json, CHART_DATA.json

```json CHART_DATA
{"spl_at_2V83_1m_halfspace_simulated":{"freq_Hz":[63,80,100,125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500],"series":{"MEH3b low-mids 2x10NW64 (4 ohm, 2 W)":[91.4,94.9,98.5,102.5,106.3,105.9,104.0,103.0,101.9,97.5,93.7,98.1,101.6,94.7,79.8,74.9,67.5],"MEH3b mids 4x6NSM51":[76.4,81.5,87.2,93.8,101.4,103.8,104.2,104.4,105.1,105.0,105.9,105.8,101.6,102.7,100.7,80.1,86.5],"MEH2 mids 4x6NSM51 (entry 7 cm)":[76.2,81.0,86.4,92.9,100.4,105.5,105.5,104.9,105.4,106.2,106.2,106.2,105.0,103.0,89.2,91.0,89.0],"MEH2 mids 4x6NSM51 (entry 5 cm)":[null,null,86.5,92.6,101.2,105.6,105.6,104.5,105.0,106.0,106.1,106.4,105.4,102.9,101.2,80.3,86.6],"Kick bin 15NW76":[91.7,95.4,99.2,103.3,106.9,107.0,105.1,104.8,105.1,102.0,100.0,96.6,92.5,87.6,82.8,77.4,71.8],"Kick bin 12NDL76":[89.2,93.1,97.3,102.1,106.7,106.9,105.2,105.7,105.8,103.6,102.1,99.3,95.7,91.5,86.8,81.8,76.6],"Horn mid 8MDN51":[81.3,84.5,87.6,90.7,93.8,97.1,100.8,104.2,104.8,103.7,103.6,100.8,98.6,95.0,90.9,86.6,82.0],"DR 12NDL76 vented 50 L":[94.3,93.6,93.5,94.0,94.8,95.5,96.2,96.8,97.2,97.5,97.7,97.9,97.9,97.9,97.4,95.0,89.4],"DR 15NW76 vented 90 L":[93.9,93.9,94.4,95.2,96.0,96.7,97.3,97.7,98.0,98.2,98.4,98.5,98.5,98.4,97.9,95.5,89.9],"DR 10NW64 vented 25 L":[92.4,91.3,90.6,90.8,91.4,92.0,92.6,93.1,93.4,93.7,93.9,94.0,94.0,94.1,94.0,93.5,91.0],"DR 8MDN51 sealed 6 L":[79.1,82.0,84.7,87.0,89.0,90.7,92.1,93.2,94.0,94.5,94.9,95.2,95.4,95.5,95.5,95.6,95.5]}},"throat_path_loss_from_mid_entries_simulated":{"freq_Hz":[200,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000],"delta_dB":[-0.5,-2.1,-4.2,-4.4,-4.1,-4.2,-5.5,-9.0,-0.9,-4.0,-1.1,-0.4,-0.6]},"mid_entry_notch_simulated":[{"label":"entry 5 cm","value_Hz":1957,"quarter_wave_calc_Hz":1715},{"label":"entry 7 cm","value_Hz":1655,"quarter_wave_calc_Hz":1225}],"band_table":[{"label":"MEH2 mids 4x6NSM51 (2s2p)","band_Hz":[160,1000],"sens_dB_2V83_1m_halfspace":105.5,"ripple_dB":4.7,"Zmin_ohm":7.3,"V_for_118dB_at_3m":35.6,"x_mm_at_band_low":1.16,"Xmax_mm":2.8},{"label":"MEH3b low-mids 2x10NW64 (par)","band_Hz":[100,250],"sens_dB_2V83_1m_halfspace":104.6,"ripple_dB":7.3,"Zmin_ohm":3.7,"V_for_118dB_at_3m":39.8,"x_mm_at_band_low":4.41,"Xmax_mm":6.0},{"label":"MEH3b mids 4x6NSM51 (2s2p)","band_Hz":[250,1000],"sens_dB_2V83_1m_halfspace":105.1,"ripple_dB":4.4,"Zmin_ohm":7.3,"V_for_118dB_at_3m":37.6,"x_mm_at_band_low":0.69,"Xmax_mm":2.8},{"label":"Kick bin 15NW76 FLH","band_Hz":[100,400],"sens_dB_2V83_1m_halfspace":105.3,"ripple_dB":8.3,"Zmin_ohm":6.5,"V_for_118dB_at_3m":36.7,"x_mm_at_band_low":2.86,"Xmax_mm":8.0},{"label":"Kick bin 12NDL76 FLH","band_Hz":[100,400],"sens_dB_2V83_1m_halfspace":105.3,"ripple_dB":10.2,"Zmin_ohm":7.1,"V_for_118dB_at_3m":36.5,"x_mm_at_band_low":3.71,"Xmax_mm":7.0},{"label":"Horn mid 8MDN51 FLH","band_Hz":[300,1000],"sens_dB_2V83_1m_halfspace":103.4,"ripple_dB":6.2,"Zmin_ohm":5.8,"V_for_118dB_at_3m":45.7,"x_mm_at_band_low":1.52,"Xmax_mm":6.0},{"label":"DR 12NDL76 vented 50L","band_Hz":[90,1200],"sens_dB_2V83_1m_halfspace":96.6,"ripple_dB":4.5,"Zmin_ohm":5.5,"V_for_118dB_at_3m":99.8,"x_mm_at_band_low":9.02,"Xmax_mm":7.0},{"label":"DR 15NW76 vented 90L","band_Hz":[90,1200],"sens_dB_2V83_1m_halfspace":97.4,"ripple_dB":4.3,"Zmin_ohm":5.5,"V_for_118dB_at_3m":90.9,"x_mm_at_band_low":6.57,"Xmax_mm":8.0},{"label":"DR 10NW64 vented 25L","band_Hz":[90,400],"sens_dB_2V83_1m_halfspace":92.0,"ripple_dB":2.8,"Zmin_ohm":5.6,"V_for_118dB_at_3m":169.2,"x_mm_at_band_low":16.35,"Xmax_mm":6.0},{"label":"DR 8MDN51 sealed 6L","band_Hz":[400,1500],"sens_dB_2V83_1m_halfspace":95.0,"ripple_dB":1.6,"Zmin_ohm":5.3,"V_for_118dB_at_3m":119.5,"x_mm_at_band_low":2.65,"Xmax_mm":6.0}],"points_2v4_computed":{"2-point omni":{"need_1m_P50":127.9,"need_1m_P10":130.1,"P90_minus_P10_dB":4.9},"4-point omni":{"need_1m_P50":124.0,"need_1m_P10":124.6,"P90_minus_P10_dB":2.3},"2-point 60x40 horn":{"need_1m_P50":130.9,"need_1m_P10":134.3,"P90_minus_P10_dB":6.9},"4-point 60x40 horn":{"need_1m_P50":126.6,"need_1m_P10":130.5,"P90_minus_P10_dB":5.5}},"lobing_computed":[{"label":"2-way DR 12in+1.4in horn","spacing_m":0.38,"xo_Hz":1200,"first_null_deg":22,"lying_1p5m_dB":-6.2,"seated_1p5m_dB":-6.9},{"label":"3-way DR 10in/8in","spacing_m":0.27,"xo_Hz":400,"first_null_deg":null,"lying_1p5m_dB":-1.1,"seated_1p5m_dB":-0.2},{"label":"3-way DR 8in/CD","spacing_m":0.23,"xo_Hz":1500,"first_null_deg":30,"lying_1p5m_dB":-29.0,"seated_1p5m_dB":-4.8},{"label":"Kick bin/mid-high horn (1.0 m sub)","spacing_m":0.48,"xo_Hz":300,"first_null_deg":null,"lying_1p5m_dB":-2.0,"seated_1p5m_dB":-0.4},{"label":"Horn mid 8in/CD stacked","spacing_m":0.30,"xo_Hz":1000,"first_null_deg":35,"lying_1p5m_dB":-15.0,"seated_1p5m_dB":-3.2},{"label":"MEH in-line entries","spacing_m":0.05,"xo_Hz":1000,"first_null_deg":null,"lying_1p5m_dB":-0.2,"seated_1p5m_dB":-0.1}],"pattern_control_computed":[{"label":"MEH2 60deg H 0.635 m","f_Hz":664},{"label":"MEH2 40deg V 0.40 m","f_Hz":1581},{"label":"MEH3 60deg H 0.62 m","f_Hz":680},{"label":"MEH3 40deg V 0.66 m","f_Hz":958},{"label":"90deg H in 0.64 m","f_Hz":439},{"label":"Danley SH50 50deg 0.71 m","f_Hz":713},{"label":"8in horn mid 0.45 m H 90deg","f_Hz":625},{"label":"1.4in CD horn 0.30 m H 90deg","f_Hz":937}]}
```