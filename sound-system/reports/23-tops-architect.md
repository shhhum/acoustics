# Tops for the sound room: integrated recommendation (lead system architect)

**Scripts and data** are in `/private/tmp/claude-501/s/233873943112/scratchpad/tops/architect/`: `integrate.py` → `integrate.json`, and `scores.py` → `scores.json`. Labels: [S] simulated (from the specialists' 00audio runs), [C] computed by me, [DS] datasheet, [M] from memory or an assumption.

## 0. Contradictions between the reports, and what I adopted

1. **Per-top requirement.** The four reports give 125.8 to 136 dB at 1 m.
   - **Adopted:** the coverage report's per-octave on-axis peak requirement. It is the only model that includes directivity, per-band wall reflectance and every ear height. I reshaped it to a club spectrum [M] (+6/+6/+1/0/−2/−5/−8 dB vs pink, 125 Hz–8 kHz) and renormalised it to the same dBA (+1.42 dB) [C].
   - **2-point result:** 124.8 / 126.6 / 124.3 / 124.7 / 122.7 / 119.9 / 117.3 dB, so the kick octaves set the demand.
   - The low-mid report's mid-band requirement double-counts the half-space +6 dB above the baffle step. At 300 Hz that makes it 4.9 dB too strict [C], so I re-derived every margin.
   - Effect: the horn-mid 8NSM64 goes from +0.4 to +6.8 dB, and direct-radiator mids still fail (−6.5 dB).
2. **How much 4-point saves per top:** 4.2 dB broadband (coverage), or 5.5 dB at 125–250 Hz [C]. The 6.3 dB in the low-mid report is an omni/incoherent worst-seat figure, so I did not use it.
3. **DE750TN** has a 2" throat (per the horn report's B&C page). For 1.4" use the DE980TN.
4. **Hiss:** I design to the worse case, the historian's DSP + 32 dB gain chain (about 36–40 dB SPL). Remedy: a 9–10 dB autoformer pad plus an amp channel at ≤ −76 dBu output noise, which gives about 10 dB SPL at 1.5 m (HF report table).
5. **12" vs 15" in a 2-way:** this no longer matters, because every 2-way fails 2-point club (see below).

## A. Candidates (per stack, all over the decided 21SW152 vented subs)

Margins come from the octave-power-sum voltage demand versus 4× AES peak voltage, then the lower of the thermal and excursion limits [C from S/DS].

| # | Top | Loading / net volume | Crossovers (LR4) | Sens. FF 2.83 V, lowest band | Max peak FF 1 m (LM / MF / HF) | Margin 2-pt / 4-pt / hybrid | Height → sub | Ch. | € / stack | Build (1–5) |
|---|---|---|---|---|---|---|---|---|---|---|
| K1 | 2-way: 12NDL76 + DE980TN on ME90 | vented 50 L, Fb 60 / 80×60 horn | 100 / 1k | 94.3 | 120.8 / — / 131.9 | **−5.7** / −0.5 / −3.3 | 0.64 m → 1.2 m sub | 2 | 722 | 2 |
| K2 | 3-way: 2×12NW100 + 8NSM64 horn + DE980TN on ME90 | vented 110 L, Fb 52 / 0.35 m horn, 3 L rear / 80×60 | 100 / 300 / 1k | 94.0 | 127.3 / 132.9 / 131.9 | +1.9 / +7.4 / +4.3 | 0.87 m → 1.0 m sub | 3 | 1,252 | 3 |
| **K3** | **Coax 3-way: 2×12NW100 + DCX464 on ME464** | **vented 110 L, Fb 52 / 70×55 horn, 300 Hz cutoff** | **100 / 400 / 4k** | **95.4** | **127.3 / 137.5 / 133.4** | **+1.4 / +6.9 / +3.9** | **0.86 m → 1.0 m sub** | **3–4** | **1,839** | **2** |
| K4 | MEH3b: 2×10NW64 + 4×6NSM51 + 1.4" CD | multiple-entry horn, rear chambers 24 L / 6 L | 100 / 250 / 1k | 98.8 | 127.3 / 137.6 / 130.5 | −0.6 / +4.9 / +1.7 | 0.70 m → both subs | 3 | ~1,550 | 5 |
| K5 | Coax 2-way: 15CXN88 | vented 90 L, Fb 52 | 100 / 1.2k (HF 106 dB, 80 W [DS](https://bcspeakers.com/en/products/coaxial/15/8/15CXN88)) | 94.8 | 124.5 / — / 128.0 | −3.4 / **+1.4** / −1.2 | 0.43–0.6 m → both subs | 2 | ~700 | 1 |
| K0 | Hi-fi direct radiator (reference): 15NW100 + 8MDN51 + TW29BN dome | 100 L / 8 L sealed / dome | 100 / 400 / 2.6k | 91.2 | 124.5 / 118.5 / 117.0 | **−6.5** / −3.4 / −5.1 | 0.65 m | 3 | ~837 | 2 |

**Costs.** Sourced prices: DCX464 €459 and DE980TN €282 (Sonovente), ME464 $780 (Parts Express), 15NW100 $279 (Thomann). **Assumed [M]:** 12NW100 €230, 12NDL76 €200, ME90 €90, 8NSM64 €200, 15CXN88 €550, and wood €150–250.

**Vertical crossover lobes (first null) [C], against listeners at 7–44° below the HF:**
- K1: 36°
- K2: 41° (the horn report gives −15 dB for lying listeners at 1.5 m)
- K0: 26°
- K3 / K4 / K5: none. K3 has 0.41 m spacing at 400 Hz, which gives no real null angle.

**Scores (0–10).** Scoring logic:
- **Club** = 5 + 5·(2-point margin)/6, using the 2-point margin.
- **Low-level quality** starts at 10, minus 3 for a lobe inside the listener angles, minus 2 for a 2-way woofer that carries vocals (Doppler −27 dB), minus 1 for a CD hiss/pad requirement, and minus 1 for unverified acoustic paths.
- **Evenness** uses lobing plus horizontal pattern; 60×40 is penalised per the coverage report.
- **Build** = 10 − 2·(difficulty − 1).
- **Cost** is linear from €500 (10) to €2,000 (0).
- **Fit:** a top ≤0.78 m scores 10; one that needs the 1.0 m top scores 7.
- **Club ≥5 in the chosen layout is a gate,** not a term to be averaged away.

| | Club | Low-level | Evenness | Build | Cost | Fit |
|---|---|---|---|---|---|---|
| K1 | 0.2 | 4 | 5 | 8 | 8.5 | 10 |
| K2 | 6.6 | 6 | 5 | 6 | 5.0 | 7 |
| **K3** | 6.2 | **8** | **8** | 8 | 1.1 | 7 |
| K4 | 4.5 | 7 | 6 | 2 | 3.0 | 8 |
| K5 | 2.2 | 6 | 7 | 10 | 8.7 | 10 |
| K0 | 0 | 5 | 4 | 8 | 7.8 | 9 |

**Notes:**
- **Every 2-way fails 2-point club** (K1 −5.7, K5 −3.4). This is a negative result. K5 passes only in 4-point or as a −6 dB rear fill (+4.8 dB [C]).
- **K2** has the same output as K3 and costs €590 less, but its stacked mid horn and CD lobe lands on lying and seated listeners.
- **K4 (MEH)** is coherent, but it is marginal on excursion in 2-point, and its 60×40 pattern is the one the coverage report rejected. It is a research option only.
- **K0** is the quietest for hiss but is 3–6.5 dB short even in 4-point.

## B. 2-point vs 4-point (coverage model; per-top margins are for K3)

| | 2-point | 4-point equal | **Hybrid: 2 mains + rear fills −6 dB / 5 ms, high-pass ≥150 Hz** |
|---|---|---|---|
| Spread at 1.6 m (std / P95−P5) | 2.13 / 6.8 | 1.91 / 5.7 | **1.64 / 5.6** |
| Hottest point vs mean | +5.9 | **+9.8** (next to the rear stacks) | +6.8 |
| Required per front top (dBA at 1 m) | 130.0 | 125.8 | 128.2 |
| K3 lowest margin | +1.4 | +6.9 | +3.9 |
| Largest arrival gap in the listening area | 12.0 ms | 15.8 ms | 16.3 ms |
| Front precedence / clean stereo area | 100 % / 1.8 m² | 39 % / 1.1 m² | 70 % / 2.65 m² (diagonal) |
| Stacks with tops | 2 | 4 | 4 |
| Top amp channels | 8 | 16 | 12 |
| Drivers + wood | €3.7k | €7.4k | €5.1k (fills = K5) |

**Takeaways:**
- **Uniformity gains are only 0.2–0.5 dB.** The near-to-far distance ratio (about 1 m to 5.5 m) dominates. What 4-point mainly buys is about 4 dB of headroom, at the cost of hot spots inside the listening area and lost front localisation.
- **Rear stacks:** they already exist as subs, so fills add no floor space.
- **Sub canceller:** no conflict. The rear subs stay inverted at −2.5 dB / 17.5 ms below about 45 Hz; the fills run at +5 ms and only above 150 Hz, which is −34 dB or more at 45 Hz.
- **Comb filtering** with mono content is similar in every layout (24–28 % of the area is more than 6 dB down at 250 Hz). Give the rears decorrelated feeds where possible.

**Presets:**
- **Club:** hybrid, with fills at −6 dB / 5 ms. Never use more than about −3 dB or more than 10 ms of delay: that creates 7–12 m² of late arrivals.
- **Ambient:** 2-point stereo. Rear fills off, or at −10 dB / 10 ms (96 % front localisation), or fed decorrelated ambience. Subs stay in canceller mode.

**What to buy:** two K3 mains now, plus two cheaper K5 coaxial fills (phase 2, after measurement). Four identical K3s would cost €2.8k more for headroom the hybrid already provides. This overrides the coverage report's suggestion of four identical tops; the reason is cost.

## C. Recommended system: K3 on four 1.0 m subs (705×717×975 mm)

**Per front stack:**
- **Top:** 1.00 H × 0.70 W × 0.72 D m, 18 mm birch ply, about 65–75 kg [C est.]. The stack is 2.00 m tall, under the 2.10 m clear height. Toe in 45° and tilt the HF axis to aim at 0.9 m height at the room centre.
  - 2× B&C 12NW100, side by side, in a 110 L net vented chamber at Fb 52 Hz.
  - 1× B&C DCX464 on a B&C ME464 horn (70×55°) above it.
  - Spacing between the 12" centres and the coax is 0.41 m.

**Band plan:**

| Band | Hz | Driver | Sens. | Max peak FF | Amp (2-point need / limiter) |
|---|---|---|---|---|---|
| Sub | <100 | 21SW152 vented 300 L | (sub study) | (sub study) | existing plan |
| Low-mid | 100–400 | 2×12NW100 | 95.4 FF [S→C] | 127.3 | 153 V needed / 179 V peak; 2 ch × ≥1.6 kW @ 8 Ω |
| MF | 400–4k | DCX464 MF | 111.1 [DS] | 137.5 | 22 V needed (61 V with 9 dB pad); ≥250 W @ 8 Ω |
| HF | 4k–18k | DCX464 HF | 111.4 [DS] | 133.4 | 10 V needed (28 V with pad); 150 W @ 8 Ω |

- **Crossovers:** LR4 everywhere, on DSP with per-channel delay and limiters. The sub low-pass moves to 100 Hz; at 80 Hz the low-mid excursion margin goes negative.
- **MF and HF channels:** a pad plus amp noise ≤ −76 dBu.
- **Room total:**
  - **Top channels:** 8 for the two mains (one 4-channel DSP amp per stack). Adding the K5 fills brings it to 12.
  - **Sub channels:** 4 more for the subs.
  - **Drivers + wood:** €3.68k for the mains, €5.08k with the fills [mixed DS/M].
  - **Mains power:** average club draw for the tops is about 0.8 kW from the wall [C: peak/16, 65 % efficiency, assumed]. Give the tops and the subs separate 16 A circuits.

**Prototype and measure first:**
1. One K3 top, measured in a corner of the room:
   - polars (does 70° horizontal cover the −32° to +50° span?);
   - floor-bounce response at 0.3 / 0.9 / 1.6 m ear heights;
   - low-mid compression and excursion at 125–250 Hz on kick material.
2. Hiss at 1.5 m with the real amp and pad.
3. The 100 Hz sub/top alignment in the room.
4. Re-run the coverage model with the measured polars.

**Three biggest uncertainties:**
1. **2-point low-mid headroom is only +1.4 dB.** It rests on an assumed club spectrum, a 4×-AES peak convention and no power compression. The hybrid fills give +3.9 dB, and raising the crossover to 120 Hz adds 2–5 dB.
2. **DCX464 at 400 Hz under club peaks.** Its throat distortion, and the ME464's 70° vs the 90° wanted (≈ +0.2 dB std), were not simulated. There is no CD model in 00audio.
3. **The requirement itself:** the club tilt, the unconfirmed opening size, and the modal region below about 110 Hz, where the image model is invalid.

```json CHART_DATA
{"CHART_DATA":{
"candidates":[
{"name":"K1 2-way 12NDL76 + DE980TN/ME90","club":0.2,"lowlevel":4,"evenness":5,"build":8,"cost":8.5,"fit":10,"sens_ff_lowest_band":94.3,"maxspl_ff_lowest_band":120.8,"margin_2pt":-5.7,"margin_4pt":-0.5,"margin_hybrid":-3.3,"cost_eur":722,"channels":2,"top_height_m":0.78,"first_null_deg":36.3},
{"name":"K2 3-way 2x12NW100 + 8NSM64 horn + DE980TN","club":6.6,"lowlevel":6,"evenness":5,"build":6,"cost":5.0,"fit":7,"sens_ff_lowest_band":94.0,"maxspl_ff_lowest_band":127.3,"margin_2pt":1.9,"margin_4pt":7.4,"margin_hybrid":4.3,"cost_eur":1252,"channels":3,"top_height_m":1.0,"first_null_deg":41.3},
{"name":"K3 coax 3-way 2x12NW100 + DCX464/ME464","club":6.2,"lowlevel":8,"evenness":8,"build":8,"cost":1.1,"fit":7,"sens_ff_lowest_band":95.4,"maxspl_ff_lowest_band":127.3,"margin_2pt":1.4,"margin_4pt":6.9,"margin_hybrid":3.9,"cost_eur":1839,"channels":3,"top_height_m":1.0,"first_null_deg":null},
{"name":"K4 MEH3b","club":4.5,"lowlevel":7,"evenness":6,"build":2,"cost":3.0,"fit":8,"sens_ff_lowest_band":98.8,"maxspl_ff_lowest_band":127.3,"margin_2pt":-0.6,"margin_4pt":4.9,"margin_hybrid":1.7,"cost_eur":1550,"channels":3,"top_height_m":0.70,"first_null_deg":null},
{"name":"K5 coax 2-way 15CXN88","club":2.2,"lowlevel":6,"evenness":7,"build":10,"cost":8.7,"fit":10,"sens_ff_lowest_band":94.8,"maxspl_ff_lowest_band":124.5,"margin_2pt":-3.4,"margin_4pt":1.4,"margin_hybrid":-1.2,"cost_eur":700,"channels":2,"top_height_m":0.78,"first_null_deg":null},
{"name":"K0 hi-fi DR 3-way (reference)","club":0,"lowlevel":5,"evenness":4,"build":8,"cost":7.8,"fit":9,"sens_ff_lowest_band":91.2,"maxspl_ff_lowest_band":124.5,"margin_2pt":-6.5,"margin_4pt":-3.4,"margin_hybrid":-5.1,"cost_eur":837,"channels":3,"top_height_m":0.78,"first_null_deg":26.1}],
"requirement_ff_1m_peak_per_top_club":{"bands_Hz":[125,250,500,1000,2000,4000,8000],"2pt":[124.8,126.6,124.3,124.7,122.7,119.9,117.3],"4pt_equal":[119.3,121.0,120.0,121.8,119.8,116.9,114.3],"hybrid_fill_-6dB_5ms":[122.5,123.7,122.2,123.5,121.4,118.5,116.0]},
"layouts":[
{"label":"2-point","std_1p6_dB":2.13,"p95_p5_dB":6.8,"hot_re_mean_dB":5.9,"req_front_dBA_1m":130.0,"K3_margin_dB":1.4,"max_delay_ms":12.0,"front_precedence":1.0,"clean_stereo_m2":1.8,"tops":2,"top_channels":8,"cost_eur":3678},
{"label":"4-point equal","std_1p6_dB":1.91,"p95_p5_dB":5.7,"hot_re_mean_dB":9.8,"req_front_dBA_1m":125.8,"K3_margin_dB":6.9,"max_delay_ms":15.8,"front_precedence":0.39,"clean_stereo_m2":1.07,"tops":4,"top_channels":16,"cost_eur":7356},
{"label":"Hybrid K3 mains + K5 fills -6 dB/5 ms","std_1p6_dB":1.64,"p95_p5_dB":5.6,"hot_re_mean_dB":6.8,"req_front_dBA_1m":128.2,"K3_margin_dB":3.9,"max_delay_ms":16.3,"front_precedence":0.70,"clean_stereo_m2":2.65,"tops":4,"top_channels":12,"cost_eur":5078}],
"recommended_band_plan":[
{"band":"Sub","low_Hz":20,"high_Hz":100,"driver":"B&C 21SW152-4 vented 300 L Fb 34","sens":null,"max_spl":null},
{"band":"Low-mid","low_Hz":100,"high_Hz":400,"driver":"2x B&C 12NW100 vented 110 L Fb 52","sens_ff_2p83V":95.4,"max_spl_ff_peak_1m":127.3},
{"band":"Mid","low_Hz":400,"high_Hz":4000,"driver":"B&C DCX464 MF on ME464","sens_1W1m":111.1,"max_spl_ff_peak_1m":137.5},
{"band":"High","low_Hz":4000,"high_Hz":18000,"driver":"B&C DCX464 HF on ME464","sens_1W1m":111.4,"max_spl_ff_peak_1m":133.4}]
}}
```