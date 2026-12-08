## Sub power, processing, mains and level plan (systems engineer report)

**Method.** I took T/S data from the 00 Simulator catalogue (get_driver):
- 21DS115-4: Re 2.1 Ω, Bl 28.6, Mms 409 g
- 21SW152-4: Re 3.3 Ω, Bl 32.5
- 21IPAL: Re 0.7 Ω, Bl 19.1, Xmax 22 mm

I wrote my own lumped-parameter script (scratchpad `xmax_volts.py`, not committed). It models the electrical, mechanical and box parts plus radiation mass, with QL=7 for the reflex box. **I did not simulate any horn type**, so horn numbers below are labelled as rules of thumb.

### 1. Amplifier sizing

**Rated voltage.** AES rating = pink noise with 6 dB crest factor, P = V²/Znom. For the 21DS115-4 that gives 82.5 Vrms, so test peaks reach 165 Vpk. For the 21SW152-4 it is 89.4 Vrms.

**Voltage needed to reach Xmax, 21DS115-4 (sine, script output):**

| Box | 30 Hz | 35 Hz | 40 Hz | 50 Hz |
|---|---|---|---|---|
| Sealed 200 L | 63 V (Xmax) | 71 V (Xmax) | 80 V (Xmax) | thermal limit first, 13 mm |
| Reflex 250 L, fb 33 Hz | 88 V | 131 V | 98 V | 100 V |
| Reflex 200 L, fb 36 Hz | 71 V (Xmax) | 155 V | 129 V | 106 V |

- **Sealed:** Xmax arrives at 0.6–0.9× AES voltage (about 1000–1580 W "into 4 Ω"). At Xmax the coil still dissipates I²Re ≈ 2.2 kW, because Re (2.1 Ω) is well below Znom (4 Ω). So in a sealed box the excursion limit and the thermal limit land at about the same place.
- **Reflex near fb:** excursion is only 8–10 mm at rated voltage, so output is thermal-limited and you do need the full AES voltage. Below fb, Xmax arrives at about 70–88 V, so a high-pass filter is mandatory.
- **Horns (rule of thumb, not simulated):** loading keeps the cone well below Xmax in the passband, so they are thermal/voltage-limited there. Excursion rises fast below the horn's cutoff.
- **21SW152-4:** about 10–15 % more voltage than the DS115 at the same excursion (sealed 35 Hz: 82 V).

**Realistic spec:** ≥2000 W into 4 Ω per channel, one driver per channel. That is ≥90 Vrms and ≥127 Vpk, i.e. 1.2× AES. Using 1.5–2× AES (≥2500–3400 W) only buys peak headroom for reflex and horn boxes.

**Wiring (21DS115-4, Re 2.1 Ω):**
- **One driver per channel, 4 Ω:** recommended.
- **Two in parallel, 2 Ω (Re 1.05):** needs 82 Vrms into 2 Ω, i.e. 3400 W at 2 Ω (about 41 A rms). Only X4 / PLM / 44M20 class amps can do it; the T904 (1800 W at 2 Ω = 60 V) cannot.
- **Two in series, 8 Ω:** needs 165 Vrms. Only an X4L-class amp (4800 W at 8 Ω = 196 V).
- **Four drivers:** series-parallel to 4 Ω per channel works but wastes the amp's channel count.

**Cable (5 m run, Cu, ρ = 0.0172):**
- 4 mm²: 0.043 Ω loop, 0.18 dB loss into one driver, 0.35 dB into a 2 Ω pair.
- 2.5 mm²: 0.28 dB loss into one driver.
- Specify 4 mm², or 6 mm² for 2 Ω loads. Damping factor is irrelevant past about 20, because Re dominates Qes.

### 2. Amplifiers

Ratings come from manufacturer pages or datasheets via web search, per channel with all channels driven.

| Tier | Model | Rating | Notes |
|---|---|---|---|
| Premium | **Powersoft X4** | 4×3000 W @4 Ω, 5200 W @2 Ω | 1/8 power: 18 A @100 V, 9 A @240 V (2018 datasheet; another sheet says 16 A) |
| Premium | X4L | 4×6800 W @4 Ω | Overkill unless you run series pairs |
| Premium | **Lab.gruppen PLM 20K44** | 4×4400 W @2/4 Ω | Lake processing, FIR |
| Premium | **Linea Research 44M20** | 4×3000 W @4 Ω, 5000 W @2 Ω | |
| Mid | **Powersoft T904** | 4×2000 W @4 Ω, 1800 W @2 Ω | Exact match for 4× DS115-4, one per channel |
| Mid | **Quattrocanali 8804 DSP+D** | 4×2400 W @4 Ω, 1800 W @2 Ω | Install format, Dante |
| Mid | Crown I-Tech 4x3500HD | 4×2400 W @4 Ω, 2100 W @2 Ω (rated) | 3500 W figure is burst only |
| Budget | Behringer NX6000D | 2×3000 W @4 Ω | DSP up to 48 dB/oct; retailers say not 2 Ω stable and possibly discontinued |
| Budget | Sanway FP14000 | Marketplace claim 2×4400 W @4 Ω | **Unverified**: no official datasheet, no DSP, PFC unknown; needs external DSP |
| IPAL | **Powersoft IpalMod** | 1 ch, up to 8500 W @1 Ω | Has its own DSP and a differential pressure sensor; built into the cabinet |

- **IPAL note:** the 21IPAL (Re 0.7 Ω) is only sensible with the IpalMod, which means a powered box and mains to each sub.
- **IPAL output gain:** its excursion-limited advantage over the DS115 is 20log(22·168 / 15·162) = **+3.6 dB**.

### 3. Mains (Taiwan: 110 V / 60 Hz, 220 V available; Powersoft units are universal-PSU)

**Rule:** size on 1/8 of rated power with 2000 W channels. Input ≈ Pout/8 / 0.7 + 80 W idle. This is conservative: the X4 datasheet implies about 83 % overall efficiency.

| Drivers | Input power | 110 V | 230 V |
|---|---|---|---|
| 1 | 0.44 kW | 4.0 A | 1.9 A |
| 2 | 0.79 kW | 7.2 A | 3.5 A |
| 4 | 1.5 kW | 13.7 A | 6.6 A |
| 6 | 2.3 kW | 20.9 A | 10 A |

- **Club nights:** with limiters working, plan for 1/4 power, i.e. double these figures.
- **Recommendation:** a dedicated **220 V / 20 A** circuit for the subs, plus a separate circuit for the tops. Keep continuous load ≤80 % of the breaker rating. At 110 V, four drivers need two 20 A circuits.
- **Inrush:** PFC class-D amps soft-start. Power-sequence them anyway, with a 2–5 s stagger.
- **Peak draw:** the X4 maximum draw (60 A, per a secondary sheet) is unverified.

### 4. DSP

**High-pass filter, per box type:**
- **Sealed 200 L:** BW4 at about 25 Hz. A Linkwitz transform is optional, but Qtc is only 0.30 and fc 46 Hz, so each dB of extension costs voltage.
- **Reflex:** BW4 / LR4 at 0.8–0.85 fb, e.g. 27 Hz for fb 33.
- **Tapped horn, front-loaded horn, paraflex:** 4th–8th order at about 0.85× the lower passband edge (rule of thumb).

**HPF group delay (computed):**
- BW4 at 27 Hz: 18.7 / 13.1 / 5.3 ms at 30 / 35 / 50 Hz.
- BW8 at 25 Hz: 34.9 ms at 30 Hz.
- BW2 at 22 Hz: 6.6 ms at 30 Hz.
- Use the gentlest filter that the excursion budget allows. Box and horn delay add on top of this.

**Crossover:** LR4 at 80–100 Hz (LR4 at 90 Hz adds 5–6 ms of group delay). Reasons:
- Subs stop being localizable below about 100 Hz.
- The room is the absorptive regime above 100 Hz (reflected energy 0.21 at 100–150 Hz).
- It keeps horn ripple and quarter-wave notches above about 120 Hz out of band.
- It offloads cone excursion from the corner tops.

**Delay:** measure phase at the crossover at the main listening area and delay the tops. A folded horn adds its path length / c (a 3–4 m path is about 9–12 ms; estimate). Keep all subs within λ/4 of each other (2.5 m at 35 Hz), or delay-align each one.

**Limiters, 21DS115-4 on 4 Ω channels:**
- **RMS limiter:** 70–75 Vrms, time constant 2–5 s.
- **Peak limiter, sealed box:** ≈100–110 Vpk (the 35 Hz Xmax point).
- **Peak limiter, reflex or horn:** ≤140 Vpk (165 Vpk is the AES ceiling), with the HPF upstream.
- Use the amplifier's excursion/TruePower model if it has one.
- **Ambient preset:** RMS limiter 6 dB lower (about 37 Vrms).

**Room EQ:**
- Predicted modes: 27.7 (6.2 m axial), 29.6 (5.8 m axial), 40.5 (tangential), 55–59 Hz.
- Reverberation from Sabine with wall α ≈ 0.45 at 35 Hz: RT ≈ 0.48 s, so modal bandwidth ≈ 4.6 Hz and Schroeder frequency ≈ 136 Hz.
- Placement does most of the work: subs at the midpoints of opposite walls cancel the odd axial modes.
- Then EQ on a spatial average of 6–9 mic positions: cut peaks only, boost ≤3 dB, never fill nulls.
- Optional FIR phase linearization (X/T-series Armonia, Lake, Linea) is fine for playback but adds latency for a DJ.

**Presets:**
- **Ambient:** 75–85 dBA LAeq, sub shelf +3 dB, gentler HPF if excursion allows, limiters −6 dB.
- **Club:** 95–98 dBA, LCeq ≤115 dBC, sub shelf +6–10 dB below 80 Hz, full limiters, a master cap locked.

**Feed:** mono sub (L+R summed below the crossover). Wavelengths are ≥3.4 m, and summing avoids cancellation of out-of-phase bass in electronic masters.

### 5. Hearing safety

- **Public ceiling:** WHO Global Standard (2022) sets **100 dB LAeq,15 min** (verified). Run a house cap of **97 dBA** at the hottest public spot so that 100 holds everywhere.
- **C-weighted (from memory):** **LCeq,15 ≤ 115 dBC** and LCpeak < 135 dBC, which is the EU 2003/10 lower action value for peaks.
- **Staff:** they will exceed 85 dBA over 8 h, so provide hearing protection.
- **Monitoring:** a fixed Class 1/2 mic logging LAeq/LCeq,15 at the mix position, calibrated as an offset to the dance floor, with a display for the DJ.
- **Venue spill (not modelled):** wall transmission loss is only 12–17 dB below 100 Hz. About 120 dB of sub level inside means roughly 103–108 dB in the venue outside. I have not checked Taiwan's boundary noise limits.

### 6. Summary (21DS115-4, one driver per amp channel)

SPL is at 3 m: half-space direct field from the script, plus wall-reflection gain 20log(1+√R): +4.8 dB at 35 Hz and +4.3 dB at 50 Hz. N drivers add coherently, +20log N. Sealed = Xmax/thermal-limited. Reflex 250 L fb 33 = AES Vrms sine.

| N | Sealed, 35 / 50 Hz | Reflex, 35 / 50 Hz | Amp to specify | Mains (1/8 power) at 110 / 230 V |
|---|---|---|---|---|
| 1 | 113 / 118 dB | 124 / 122 dB | 1 ch ≥2 kW @4 Ω | 4 / 2 A |
| 2 | 119 / 124 dB | 130 / 128 dB | 2 ch ≥2 kW @4 Ω | 7 / 3.5 A |
| 4 | 125 / 130 dB | 136 / 134 dB | 4 ch (T904 / 8804 / X4) | 14 / 7 A |
| 6 | 129 / 133 dB | 140 / 138 dB | 4 ch + 2 ch | 21 / 10 A |

**Caveats on the table:**
- **In-room level is uncertain.** A diffuse-field estimate adds another +7 dB on top of these numbers, but the room is modal below 136 Hz, so expect ±6 dB from position to position.
- **Horns are not in the table.** They typically gain a few dB over reflex in their passband, but that is a rule of thumb I have not simulated.
- **Target and recommendation:** a target of about 120 dB in the sub band with 6 dB headroom calls for roughly 126–130 dB capability. That means **2 drivers in an efficient box (reflex, tapped horn, or other horn), or 4 drivers sealed / push-pull**, on a 4-channel ≥2 kW/ch amplifier with built-in DSP and a 220 V supply.

Sources: [T604](https://powersoft.com/en/products/touring-amps/t604), [T904](https://www.powersoft.com/en/products/touring-amps/t-series/t904), [X4](https://powersoft.com/en/products/touring-amps/x4), [X4 datasheet](https://heliart.ee/static/custom/File/Tooteinfo/powersoft/powersoft_X4_data_en_WEB.pdf), [X4L](https://powersoft.com/en/products/touring-amps/x4l), [Quattrocanali 8804](https://powersoft.com/en/products/install-amps/quattrocanali-8804-dspd), [IpalMod](https://powersoft.com/en/products/amp-modules/ipalmod), [PLM 20K44](https://www.fullcompass.com/common/files/16923-TechnicalDataSheet.pdf), [44M20](https://www.prosoundweb.com/road-test-linea-research-44m20-dsp-amplifier-in-review/), [I-Tech 4x3500HD](https://jblpro.com/en/products/i-tech-4x3500hd), [NX6000D](https://behringer.com/en/products/0106-AAQ), [Sanway listing](https://www.sonicelectronix.com/item-32569-Lab-Gruppen-FP14000.html), [WHO standard](https://www.who.int/publications/i/item/9789240043114).
