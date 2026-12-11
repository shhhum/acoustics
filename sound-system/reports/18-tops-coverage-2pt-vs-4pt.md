# Coverage model for the tops: 2-point vs 4-point, and the pattern the tops need

All numbers below come from my own numpy image-source model unless a line is marked as a formula or "from memory". **Nothing here is measured, and nothing comes from a datasheet.**

**How the model works.** Each source is a point with a separable Gaussian-in-dB directivity: −6 dB at the nominal H/V half-angles, and nothing below −20 dB. Where a horn loses pattern control, the beamwidth follows Keele's rule (mouth width = 25 300 / (θ·f), in metres, degrees and Hz). I assumed a 0.60 × 0.40 m mouth that fits a 0.78 m top. The "DR" pattern is a 0.10 m piston.

Each source has 25 paths: direct, floor (energy reflectance 0.9), ceiling (0.5) and floor–ceiling, each combined with none or one of the four first-order wall images. Wall reflectance is the project's per-band value (0.21 at 125 Hz, 0.11–0.16 above). Air absorption is from memory.

Sources sit 0.55 m in from both walls in each corner, aimed at the room centre. The grid is 0.2 m. The listening area (LA) is x 0.5–5.7 m, y 1.5–5.0 m, about 18.6 m². "Broadband" means pink programme, A-weighted, octaves 125 Hz–8 kHz. The club target is 103 dBA Leq + 15 dB crest = **118 dBA peak at every standing or seated position**.

**Limit:** below about 110 Hz the room is modal (Schroeder frequency estimated, not computed), and an image model is not valid there. The sub study's modal model governs that range.

## 1. 2-point vs 4-point (90×60, acoustic centre 1.6 m, tilt −10°)

| | 2-pt | 4-pt equal | Rear −6 dB / 5 ms | Rear −10 dB / 10 ms |
|---|---|---|---|---|
| Spatial spread at 1.6 m (std / P95−P5, dB) | 2.13 / 6.8 | 1.91 / 5.7 | 1.64 / 5.6 | 1.72 / 5.9 |
| Hottest LA point vs LA mean | +5.9 | **+9.8** (next to the rear stacks) | +6.8 | +5.3 |
| Required SPL per front top, on axis at 1 m (dBA peak) | **130.0** | 125.8 | 128.2 | 129.0 |
| Largest time gap between stacks in LA (ms) | 12.0 | 15.8 | 16.3 | 12.0 |
| Share of LA where a front stack wins precedence | 1.00 | **0.39** | 0.70 | 0.96 |
| Energy arriving from behind the listener | 0 | 0.56 | 0.32 | 0.19 |
| Level at the side openings vs LA mean | −5.3 | −6.5 | −5.8 | −5.5 |

- **Evenness.** In a room this small, 4-point improves evenness only marginally, by 0.2–0.5 dB of spread. The near-to-far distance ratio (about 1 m to 5.5 m) dominates whatever the layout.
- **Headroom.** 4-point mainly buys headroom: about 4 dB less per top. Total acoustic power is about the same (2×130 vs 4×126).
- **Where the hot spot goes.** 4-point moves the hot spot into the listening area. With 103 dBA in the room, listeners at y ≈ 5 m get about 113 dBA. In 2-point, 1 m in front of a stack is +7.4 dB (about 110 dBA), which is outside the LA. Keep people at least 1.5 m from stack faces.
- **Signal options (i), (ii) and (iii)** give identical level maps; only phase and imaging differ.
- **Stereo zone** (L and R within 1 ms and 3 dB), out of 18.6 m²:
  - 2-point: 1.8 m².
  - 4-point same-side: 1.4 m² (1.1 m² without smearing).
  - Diagonal: 3.3 m², but only 1.8 m² of it is "clean". The extra area hears each channel from two directions about 5–15 ms apart.
  - So 4-point buys envelopment, not imaging.
- **Echo risk.** Arrivals more than 20 ms late and within 6 dB of the first cover 0 m² in every option without added delay. Adding 10–15 ms of rear delay at only −3 dB creates 7–12 m² of strong arrivals 10 ms or more late. Rear fills must be at least 6 dB down and delayed no more than 5–10 ms.
- **Comb filtering with correlated (mono or centre-panned) content** is about the same in all layouts:
  - 2-point: 26 / 14 / 14 % of the LA is more than 6 dB below the incoherent sum at 250 Hz / 1 kHz / 4 kHz.
  - 4-point: 28 / 21 / 8 %.
  - Null spacing is about 0.9 m at 250 Hz, 0.23–0.27 m at 1 kHz and 8–10 cm at 4 kHz.
  - The floor bounce alone gives about the same figures (direct-only: 17–21 %).
- **What "immersion" means in a dead room.** It exists only if the rear feeds are decorrelated (quad mixes or reverb sends). Copying mono or stereo to the rear only adds comb filtering and front–back image confusion.

## 2. Coverage requirement

- **Horizontal: 90°.** Seen from a front corner aimed at the centre, the LA spans −32° to +50°. Results for 2-point, std over all three ear heights / std at 4 kHz:
  - 90×40: 1.78 / 1.96
  - 90×60: 1.78 / 1.85
  - 100×100: 1.69 / 1.70
  - 60×40: 2.05 / 2.44, and it needs 1.7 dB more SPL. Rejected.
- **Vertical: 40–60° nominal.** It hardly matters: going from 40° to 100° changes spread by no more than 0.3 dB, because near, steep listeners are also close (distance gain offsets off-axis loss).
  - 100×100 sends 3.6 dB more energy into the grating, LEDs and ceiling (−4.6 vs −8.2 dB relative to direct) and 0.5 dB more out of the openings.
  - The direct radiator beams: 4 kHz spread is 3.3 dB vs 1.85 dB, and 2.2 dB more goes out of the openings. **Negative result for cones without waveguides at high frequencies.**
  - **Recommendation: 90×60 (or 90×50) on a horn or waveguide.**
- **Vertical control below about 1 kHz is not possible in this box (Keele).** With a 0.4 m mouth, 60° holds only above 1.05 kHz and 40° above 1.58 kHz. Holding 60° down to 700 Hz would need a 0.6 m tall mouth. This is acceptable, because vertical control barely matters here.
- **Height and tilt.** Seen from a source at 1.6 m, listeners span 0° to −54° below horizontal: lying −11° to −54°, seated −6° to −36°. With 90×60, a high-frequency centre at 1.4 / 1.6 / 1.8 m with tilt −5 / −10 / −15° gives a spread of 1.79 / 1.78 / 1.77 dB. Height is free if the tilt follows the rule: **aim the axis at seated-ear height (0.9 m) at the room centre**, i.e. tilt ≈ atan((0.9 − hs) / 3.4).
- **Floor-bounce notches** (formula: f1 = c / (2·(r_reflected − r_direct)), notches at odd multiples):
  - A low-mid at 1.3–1.8 m puts the first notch at 89–222 Hz for standing listeners 2–5 m away (−6 to −15 dB), 147–384 Hz for seated, and 429–1140 Hz for lying.
  - Dropping from 1.8 m to 1.3 m raises the notch only about 30 %. The notch moves with every position, so it cannot be EQ'd out.
  - Put the low-mid at the **bottom** of the top. Set the low-mid-to-mid crossover at or above the horn's horizontal control frequency (about 470 Hz for 90° with a 0.6 m mouth). Keep centre spacing between bands below λ/2 at each crossover (0.34 m at 500 Hz, 0.17 m at 1 kHz), which favours a coaxial or single-centre mid/HF.
- **Point source vs short array.** A 0.6 m array is still in its near field out to L²f/(2c) = 2.1 m at 4 kHz and 4.2 m at 8 kHz, i.e. across most of the room. Use a **compact point source**, not a short array.

## 3. Interaction with the sub decision

- **Rear subs as canceller with 4-point tops: no band conflict.** With LR4 filters, the top high-pass is −21 / −25 / −28 / −34 dB at 45 Hz for crossovers at 80 / 90 / 100 / 120 Hz (formula). The rear stacks would carry two different alignments: the subs inverted and 17.5 ms late, the tops at 0–5 ms.
- **Low-mid spread in 4-point mono.** At 80–125 Hz the coherent spread is 6.1 dB for 4-point mono vs 4.9 dB for 2-point. With rear fills (−10 dB / 10 ms) it returns to 4.9 dB.
- **Recommended hybrid** (coherent and cheap): 2-point main tops, rear fills high-passed at 150 Hz or above, and rear subs only in canceller mode.
- **Crossover frequency.**
  - At 120 Hz the sub low-pass leaks −10.7 dB at 150 Hz and −18.8 dB at 200 Hz; at 80 Hz it leaks −22.5 / −32.1 dB (formula). If rear subs ever run the full band, keep the crossover at 80–90 Hz so they can't be localised.
  - Front subs are co-located with the tops, so 100–120 Hz is acceptable there.
  - **Negative result:** raising the crossover to use the low sub driver (0.45 m) does not improve 80–200 Hz evenness by more than about 1 dB in this model (the ceiling notch replaces the floor notch).

## 4. Verdict

- **Club nights:** 2-point main plus rear tops as fills at −6 dB / 5 ms. Spread 1.64 dB, 70 % front localisation, about 0.4 m² of late-arrival risk, front tops need **128 dBA peak on axis at 1 m**.
  - Classic equal 4-point needs only 126 dBA per top, but listeners stop localising to the front (39 % front precedence) and the rear stacks create +9.8 dB hot spots inside the listening area.
- **Ambient sessions:** 2-point stereo, with rear tops off, or at −10 dB / 10 ms (96 % front localisation), or fed decorrelated quad content.
- **One hardware set can do both by preset:** four identical 90×60 point-source tops, each specified for at least **130 dBA peak on axis at 1 m**, so the front pair alone meets the club target.
  - Per-octave requirement for 2-point: 117 / 119 / 122 / 123 / 123 / 124 / 124 dB from 125 Hz to 8 kHz.
  - From memory: club spectra run about 6 dB above pink at 125–250 Hz, so allow about 123–125 dB in those octaves.

## Files

All are in /private/tmp/claude-501/s/233873943112/scratchpad/tops/coverage/:
- Scripts: model.py, sweep.py, analysis.py, extras.py, perband.py, chartdata.py
- Data: sweep.json, results_{60x40,90x40,90x60,100x100,DR}_1.6_-10.json, extras.json, perband.json, chart_data.json (full chart set, 13.7 kB)

**maps.json:** /private/tmp/claude-501/s/233873943112/scratchpad/tops/coverage/maps.json exists, **34 650 bytes**, in exactly the specified structure (8 maps of 29 rows × 31 values).
- Maps use 90×60, centre 1.6 m, tilt −10°. The "4pt" maps are the equal 4-point layout.
- In the delay maps the LA maximum is 12.0 ms (2-point) and 15.8 ms (4-point); the whole floor reaches 20.2 ms.
- Grey out cells within 0.75 m of an occupied corner. They lie inside the cabinet footprint, where distance was clamped to 0.35 m.

```json
{"CHART_DATA":{"layout_options":[{"label":"2-point stereo","std_bbA_1p6":2.13,"p95_p5_1p6":6.8,"LA_max_re_mean":5.9,"req_front_spl1m_dBA":130.0,"delay_spread_max_ms":12.0,"echo_area_dt10_dLm6_m2":0.2,"front_localised_frac":1.0,"rear_energy_frac":0.0,"spill_re_LA_dB":-5.3},{"label":"4-point equal","std_bbA_1p6":1.91,"p95_p5_1p6":5.7,"LA_max_re_mean":9.8,"req_front_spl1m_dBA":125.8,"delay_spread_max_ms":15.8,"echo_area_dt10_dLm6_m2":1.1,"front_localised_frac":0.39,"rear_energy_frac":0.56,"spill_re_LA_dB":-6.5},{"label":"4-point rear -3 dB, 15 ms","std_bbA_1p6":1.71,"p95_p5_1p6":5.8,"LA_max_re_mean":8.5,"req_front_spl1m_dBA":127.2,"delay_spread_max_ms":29.0,"echo_area_dt10_dLm6_m2":11.6,"front_localised_frac":0.91,"rear_energy_frac":0.43,"spill_re_LA_dB":-6.1},{"label":"4-point rear -6 dB, 5 ms","std_bbA_1p6":1.64,"p95_p5_1p6":5.6,"LA_max_re_mean":6.8,"req_front_spl1m_dBA":128.2,"delay_spread_max_ms":16.3,"echo_area_dt10_dLm6_m2":0.4,"front_localised_frac":0.7,"rear_energy_frac":0.32,"spill_re_LA_dB":-5.8},{"label":"4-point rear -10 dB, 10 ms","std_bbA_1p6":1.72,"p95_p5_1p6":5.9,"LA_max_re_mean":5.3,"req_front_spl1m_dBA":129.0,"delay_spread_max_ms":12.0,"echo_area_dt10_dLm6_m2":0.2,"front_localised_frac":0.96,"rear_energy_frac":0.19,"spill_re_LA_dB":-5.5}],"stereo_zones_m2_of_18.6":[{"label":"2pt L/R","zone_m2":1.8,"clean_m2":1.8},{"label":"4pt same-side","zone_m2":1.41,"clean_m2":1.07},{"label":"4pt diagonal","zone_m2":3.27,"clean_m2":1.77},{"label":"4pt diagonal, rear -6 dB 5 ms","zone_m2":3.02,"clean_m2":2.65}],"patterns":[{"label":"60x40","std_all_ears_2pt":2.05,"std_all_ears_4pt":1.97,"std_4k_2pt":2.44,"req_spl1m_2pt":131.7,"req_spl1m_4pt":128.5,"spill_2pt":-5.9,"ceiling_re_direct":-8.1},{"label":"90x40","std_all_ears_2pt":1.78,"std_all_ears_4pt":1.63,"std_4k_2pt":1.96,"req_spl1m_2pt":130.8,"req_spl1m_4pt":126.2,"spill_2pt":-5.2,"ceiling_re_direct":-8.9},{"label":"90x60","std_all_ears_2pt":1.78,"std_all_ears_4pt":1.6,"std_4k_2pt":1.85,"req_spl1m_2pt":130.0,"req_spl1m_4pt":125.8,"spill_2pt":-5.3,"ceiling_re_direct":-8.2},{"label":"100x100","std_all_ears_2pt":1.69,"std_all_ears_4pt":1.33,"std_4k_2pt":1.7,"req_spl1m_2pt":128.6,"req_spl1m_4pt":124.1,"spill_2pt":-4.8,"ceiling_re_direct":-4.6},{"label":"DR","std_all_ears_2pt":1.54,"std_all_ears_4pt":1.12,"std_4k_2pt":3.3,"req_spl1m_2pt":129.0,"req_spl1m_4pt":124.1,"spill_2pt":-3.1,"ceiling_re_direct":-3.1}],"comb_correlated_ear1.6":[{"label":"2pt 250 Hz","p5_dB":-13.3,"frac_below_m6dB":0.26,"null_spacing_m":0.9},{"label":"2pt 1000 Hz","p5_dB":-10.9,"frac_below_m6dB":0.14,"null_spacing_m":0.273},{"label":"2pt 4000 Hz","p5_dB":-10.7,"frac_below_m6dB":0.14,"null_spacing_m":0.076},{"label":"4pt equal 250 Hz","p5_dB":-14.4,"frac_below_m6dB":0.28,"null_spacing_m":0.95},{"label":"4pt equal 1000 Hz","p5_dB":-9.0,"frac_below_m6dB":0.21,"null_spacing_m":0.231},{"label":"4pt equal 4000 Hz","p5_dB":-7.1,"frac_below_m6dB":0.08,"null_spacing_m":0.097},{"label":"4pt fill -6/5ms 250 Hz","p5_dB":-13.5,"frac_below_m6dB":0.24,"null_spacing_m":0.87},{"label":"4pt fill -6/5ms 1000 Hz","p5_dB":-10.4,"frac_below_m6dB":0.17,"null_spacing_m":0.258},{"label":"4pt fill -6/5ms 4000 Hz","p5_dB":-8.7,"frac_below_m6dB":0.11,"null_spacing_m":0.101}],"kick_spatial_std_dB":{"freq_Hz":[63.0,70.7,79.4,89.1,100.0,112.3,126.0,141.4,158.8,178.2,200.0,224.5,252.0,282.9,317.5,356.4,400.0,449.0,504.0],"top_1.6m_single":[2.68,3.1,3.42,3.47,3.2,3.54,4.57,5.66,6.56,6.41,5.99,5.77,4.96,4.75,4.51,4.38,4.3,4.64,5.17],"sub_driver_0.45m_single":[4.49,5.59,6.13,5.95,4.99,4.56,4.91,5.39,5.39,4.7,4.08,3.96,3.84,3.86,3.84,3.93,4.61,5.83,6.34],"2pt_correlated":[5.95,5.72,4.93,3.94,4.69,5.9,5.99,6.12,6.38,6.49,6.31,6.78,6.44,6.14,6.03,5.7,5.68,5.52,5.45],"4pt_mono":[6.25,6.16,6.35,7.14,5.77,5.85,5.1,5.64,6.28,6.14,6.02,5.97,5.86,5.57,5.51,5.09,4.96,5.66,6.02],"4pt_fill_-10dB_10ms":[6.07,5.03,4.38,4.17,5.14,5.47,5.58,6.46,6.57,6.32,5.98,5.94,6.05,5.42,5.82,5.68,5.67,5.45,5.95]},"floor_first_notch_Hz_d3.5m":[{"label":"src 0.45 / ear 0.3","f1":2249,"depth":-22.9},{"label":"src 0.45 / ear 0.9","f1":771,"depth":-19.4},{"label":"src 0.45 / ear 1.6","f1":461,"depth":-17.2},{"label":"src 1.4 / ear 0.3","f1":772,"depth":-19.5},{"label":"src 1.4 / ear 0.9","f1":263,"depth":-14.0},{"label":"src 1.4 / ear 1.6","f1":155,"depth":-11.1},{"label":"src 1.6 / ear 0.3","f1":689,"depth":-19.1},{"label":"src 1.6 / ear 0.9","f1":234,"depth":-13.4},{"label":"src 1.6 / ear 1.6","f1":138,"depth":-10.5},{"label":"src 1.8 / ear 0.3","f1":626,"depth":-18.8},{"label":"src 1.8 / ear 0.9","f1":213,"depth":-13.0},{"label":"src 1.8 / ear 1.6","f1":125,"depth":-9.9}],"height_tilt_90x60_2pt_std_all":[{"label":"1.4 m / -5","value":1.79},{"label":"1.6 m / -10","value":1.78},{"label":"1.8 m / -15","value":1.77},{"label":"1.8 m / 0","value":1.89}],"req_onaxis_peak_spl_1m_per_octave_per_top":{"bands_Hz":[125,250,500,1000,2000,4000,8000],"2pt":[117.4,119.2,121.9,123.3,123.3,123.5,123.9],"4pt_equal":[111.9,113.6,117.6,120.4,120.4,120.5,120.9],"4pt_fill_g-6_d5":[115.1,116.3,119.8,122.1,122.0,122.1,122.6],"4pt_fill_g-10_d10":[116.1,117.3,120.8,122.5,122.4,122.6,123.0]}}}
```