# HF section and hand-over to the mid: tweeter and waveguide specialist report

**Scripts and data:**
- `/private/tmp/claude-501/s/233873943112/scratchpad/tops/hf/hf_calcs.py`, which writes `/private/tmp/claude-501/s/233873943112/scratchpad/tops/hf/hf_results.json`
- `/private/tmp/claude-501/s/233873943112/scratchpad/tops/hf/lobing.py`, which writes `/private/tmp/claude-501/s/233873943112/scratchpad/tops/hf/lobing_results.json`

The 00audio simulator was not used because HF horns are outside its enclosure models. Every number below is tagged: [DS] datasheet (with URL), [C] computed by my scripts, [M] from memory, [O] opinion.

## 1. Driver options

| Driver | Exit / diaphragm | Sens. 1W/1m | Range, rec. crossover | Power nom/cont | Price |
|---|---|---|---|---|---|
| B&C DE250 | 1" / polyimide | 108.5 | 1–18 kHz, 1.6 kHz | 60/120 W | $85 (Thomann US) |
| B&C DE360 | 1" / HT polymer ring | 110 | 1.2–20 kHz, 1.8 kHz | 35/70 W | £70 (Thomann UK) |
| B&C DE12 | 1" / Mylar | 106 | 1.5–18 kHz, 2.2 kHz | 25/50 W | – |
| B&C DE980TN | 1.4" / Ti | 108.5 | 0.5–18 kHz, 1.2 kHz | 110/220 W | €282 ex VAT (Sonovente) |
| B&C DE900TN | 1.4" / Ti | 108.5 | 1–18 kHz, 1.2 kHz | 110/220 W | – |
| B&C DE750TN | Ti, 75 mm coil | 107.5 | 0.5–18 kHz, 0.8 kHz | 110/220 W | – (the page shows a 50 mm throat; check this) |
| 18 Sound NSD1480N / ND1460A | 1.4" | 111 / 110 (16 Ω) | 0.8 kHz | 100/200 W / 80 W nom | – |
| B&C DCX464 coax | 1.4" / polymer ring ×2 | MF 111.1, HF 111.4 | MF 0.3–5.5 kHz (cross at 0.3 kHz); HF 3.5–18 kHz (cross at 4 kHz) | MF 110/220 W, HF 80/160 W | €459 ex VAT (Sonovente) |
| BMS 4594 coax | 1.4" | 118 on a 40×20 horn | 300 Hz; MF/HF 6.3 kHz | – | possibly discontinued (Adam Hall lists it as archived) |
| Beyma TPL-150 AMT | – | ~99 bare / ~104 on an 80×30 horn | crossover ≥1 kHz, 12 dB/oct | 80 W AES | one retailer lists it as discontinued |
| Mundorf AMT U160W1.1 | – | 93 dB/2.83 V (4 Ω) | 1.5 kHz (12 dB/oct) | 15 W RMS / 140 W max | – |
| SB Satori TW29BN (Be dome) | – | 95 dB/2.83 V (4 Ω) | 2.6 kHz, 12 dB/oct | 80 W (IEC) | – |

**Sources:**
- B&C product pages: [DE250](https://bcspeakers.com/en/products/hf_driver/1.0/8/DE250), [DE360](https://bcspeakers.com/en/products/hf_driver/1.0/8/DE360), [DE12](https://bcspeakers.com/en/products/hf_driver/1.0/8/DE12), [DE980TN](https://bcspeakers.com/en/products/hf_driver/1.4/8/DE980TN), [DE900TN](https://bcspeakers.com/en/products/hf_driver/1.4/8/DE900TN), [DE750TN](https://bcspeakers.com/en/products/hf_driver/1.4/8/DE750TN), [DCX464](https://bcspeakers.com/en/products/coaxial_hf/1.4/8/DCX464), [DCX50](https://bcspeakers.com/en/products/coaxial_hf/1.4/8/DCX50) (its HF section starts at 10 kHz, so I rejected it).
- [18 Sound ND1460A](https://www.eighteensound.it/en/products/hf-driver/1-4/8/ND1460A); [BMS 4594ND sheet](https://www.toutlehautparleur.com/media/catalog/product/datasheet/bms/4594ND-8+8.pdf); [Beyma TPL-150](https://img.audiomania.ru/data/beyma_tpl150_9495.pdf); [Mundorf U160](https://hificollective.co.uk/sites/default/files/2025-01/134_datasheet_20220515_u_amt160w1.1-en.pdf); [SB TW29BN](https://willys-hifi.com/products/sb-acoustics-satori-tw29bn-tweeter).
- Prices: [Thomann DE250](https://www.thomannmusic.com/bc_de_250.htm), [Thomann DE360](https://thomann.co.uk/bc_de_360.htm), [Sonovente DE980TN](https://www.sonovente.com/en-gb/b-and-c-de980tn-8-ohm-p104253.html), [Sonovente DCX464](https://www.sonovente.com/en-gb/b-and-c-dcx464-p72923.html).

**Character [O]:**
- Titanium domes have breakup in the upper treble and carry the "harsh" reputation.
- Ring radiators (DE360, DCX464) reach 20 kHz with the smoothest top octave.
- Polyimide (DE250) sounds soft but rolls off at about 16–18 kHz.

## 2. Horns and coverage

I estimated where each horn stops controlling its pattern with Keele's rule [M]: f ≈ 25,000 / (θ°·W in m). Results [C]:

| Horn | Size | Pattern control holds down to |
|---|---|---|
| [ME20](https://bcspeakers.com/en/products/horn/1.0/0/ME20) 90×60 | 145×145 mm | H 1.9 kHz |
| [ME45](https://bcspeakers.com/en/products/horn/1.4/0/ME45) 90×40 | 310×140 mm | H 0.9 kHz, V 4.5 kHz |
| [ME90](https://bcspeakers.com/en/products/horn/1.4/0/ME90) 80×60, 1.4" | 270×270×138 mm | H 1.16 / V 1.54 kHz |
| [ME60](https://bcspeakers.com/en/products/horn/1.4/0/ME60) 60×40, 2" | 270×237×202 mm | H 1.54 kHz |
| [XT1086](https://www.eighteensound.it/en/products/horn/1-0/0/XT1086) 80×60, 1" | 260×215×126 mm | H 1.2 kHz |
| [XT1464](https://eighteensound.it/en/products/horn/1-4/0/XT1464) 60×50 | 380×304×257 mm | H 1.1 kHz (about €82, Thomann AE guideline price) |
| [ME464](https://marketing.bcspeakers.com/ME464.pdf) 70×55, cutoff 300 Hz | 575×505×460 mm, 4.8 kg | H 0.62 / V 0.90 kHz (about $780, [Parts Express](https://www.parts-express.com/B-C-ME464-1.4-Constant-Directivity-Horn-70x55-4-Bolt-294-6184)) |

To hold a 90° pattern down to 700 Hz the mouth must be 0.40 m wide; holding 50° vertical needs 0.71 m [C]. Vertical control below about 1.5 kHz is not possible in a 0.78 m top that also holds a woofer.

**Fit:**
- ME464 fits only the 1.0 m top. It is 505 mm tall, plus about 330 mm for the woofer and the panels, for about 0.89 m in total. It is 575 mm wide against a ≥0.64 m box.
- ME90, XT1464 and XT1086 all fit the 0.78 m top above a 12".

**Recommended coverage: 90° H × 50–60° V, axis tilted about 10° down, aimed at the room centre.** This comes from my incoherent toy model at about 3 kHz: Gaussian directivity, floor image at R = 0.5, horn at 1.75 m. Spread across a 1.5–5 m listening grid at all three ear heights [C]:

| Layout | 90×60 | 70×55 | 60×40 |
|---|---|---|---|
| 2-point | std 2.1 dB, P10–P90 5.2 dB | 2.3 dB | 2.65 dB |
| 4-point | std 1.9 dB, but range 15.3 dB | – | – |
| 4-point, area limited to y ≤ 4.5 m | std 1.4 dB, range 9.1 dB | – | – |

- The 4-point range is large because listeners at y = 5 m are within about 0.6–1 m of the rear stacks.
- 4-point gives +3.9 dB mean level at the same drive.
- Lying ears at 1.5 m are 44° below the horn; standing ears at 5 m are 7° below.

## 3. Hiss

Formula [C]: SPL = S(2.83 V) + 20·log(Vn/2.83) + 10·log(band share above 1 kHz) − 20·log(r).

At 1.5 m with a 110 dB horn:

| Amp output noise | Hiss (1–20 kHz) |
|---|---|
| −70 dBu | 25 dB SPL (DCX464: 26.4) |
| −76 dBu | 19 dB SPL |
| −85 dBu | 10 dB SPL |

The 4 kHz third-octave band is 13 dB below the total, so −70 dBu gives about 12 dB in that band. That is at or above an NR20 background (about 14 dB at 4 kHz [M]), so lying listeners will hear it between tracks. A 92 dB dome on the same amp hisses at only 7 dB SPL.

**Target ≤ 10 dB SPL at 1.5 m.** Options:
- An amp channel at ≤ −85 dBu.
- A 9–10 dB pad or autoformer at the driver. An autoformer keeps the source impedance low.
- Lower amp gain only helps if the DSP/DAC noise dominates.

What the pad costs in amp power (2-point, 103 dBA) [C]:

| Pad | Peak power needed | Hiss at 1.5 m (−70 dBu amp) |
|---|---|---|
| 0 dB | 42 W | 25 dB SPL |
| 6 dB | 168 W | 19 dB SPL |
| 9 dB | 336 W | 16 dB SPL |
| 12 dB | 670 W | 13 dB SPL |

Add a series protection capacitor: 28 µF for 8 Ω or 14 µF for 16 Ω gives a 700 Hz first-order high-pass [C].

## 4. Level and hearing comfort

Assumptions: HF band Leq = total − 8 dB [M], 15 dB crest, far listener at 6.5 m, second stack adds 1.5 dB.

- **Need:** 122–125 dB peak at 1 m, which is 21–42 W peak and 0.7–1.3 W average on a 108.5 dB driver [C]. A 150–300 W channel is enough unpadded; use about 400 W with a 9 dB pad.
- **Thermal maximum peak SPL at 5 m vs the 107–110 dB need [C]:**

| Driver | Max peak at 5 m | Verdict |
|---|---|---|
| DE980TN | 121 dB | passes |
| DCX464 | 122.5 dB | passes |
| TPL-150 on horn | 115 dB | marginal |
| TW29BN dome | 103 dB | fails |
| Mundorf U160 | 94 dB | fails |

- **Throat distortion:** second harmonic per the Thuras/Klipsch formula [M], D2 ≈ 1.73·(f/fc)·√I. At 4 kHz on an 80×50 horn [C]:

| Case | 1.4" throat | 1" throat |
|---|---|---|
| Club peak | 5% | 7% |
| Ambient 85 dBA peak | 0.5% | 0.7% |
| Ambient 85 dBA average | <0.1% | 0.12% |

  Compression drivers are clean at ambient levels. The 1.4" throat beats the 1" at club level.
- **Where a hi-fi tweeter wins:** hiss and the wide, smooth top octave at 70–85 dBA. It fails at club level by 7–16 dB, so a dome or AMT only makes sense in a dual-mode build with separate HF systems, and I do not recommend that.

## 5. Vertical lobing (key finding)

First null = asin(λ/2d) [C]:

| Top | Crossover | Centre-to-centre | First null |
|---|---|---|---|
| 2-way, 12" + horn | 900 Hz | 0.40 m | ±28° |
| 2-way, 15" + horn | 900 Hz | 0.48 m | ±23° |
| 3-way, 8" mid + 1" horn | 2.2 kHz | 0.22 m | ±21° |
| Coax, MF/HF | 4 kHz | 0 m | none |
| Coax, 12" to MF | 400 Hz | 0.45 m | ±72° |

Listeners span 7–44° below the horn, so the 2-way and 3-way nulls fall right on seated and lying listeners. In the 2-way, delay-steer the summed lobe about 25° down (0.49 ms on the 12") so the nulls land at +3° and −53°. The coax avoids this.

## 6. Recommendations (cost per stack, ex VAT)

**(a) 2-way top (0.78 m):**
- B&C DE980TN on an 80–90° × 50–60° 1.4" horn: ME90, or XT1464 if 60° is accepted.
- 12" low-mid, not 15". A 12" reaches ka = 2 at 840 Hz, which matches the horn.
- Crossover 900 Hz LR24 (LR48 by FIR if possible), delay-steered.
- 9 dB autoformer and a 28 µF capacitor; 400 W/8 Ω channel.
- About €400.
- Main risk: no vertical control below about 1.5 kHz, and the crossover lobe.

**(b) 3-way top:**
- DE360 ring on XT1086 (80×60, 1"), crossed at 2–2.5 kHz LR24.
- Pad 6–9 dB; 150–250 W channel.
- About €170 (horn price not found).
- Main risk: 1" headroom, with 7% D2 at club peaks and a 35 W nominal rating. Hold it with a limiter, or use a DE980TN on ME90 crossed at 1.5 kHz instead.

**(c) Coaxial "MEH-lite" (1.0 m top only):**
- DCX464 on ME464 (70×55). Cross a 12"/15" kick driver at 400 Hz LR24; MF/HF at 4 kHz on DSP. B&C's passive FB464 crosses at 3.6 kHz.
- Pads on both sections. Two channels, about 300 W and 150 W.
- About €1,200.
- Main risks: cost, the 1.0 m stack only, and 70° is slightly narrow.
- It has the best vertical coherence for mixed ear heights, and it is my first choice if the 1.0 m sub variant is chosen. [O]

**2-point vs 4-point (HF view):** 2-point is cleaner. 4-point only helps if nobody sits within about 1 m of the rear stacks, i.e. if the listening area stops at y ≤ 4.5 m.

```json
{"CHART_DATA":{
"hiss_1m5_dBSPL":[{"label":"-66 dBu","nopad":29.0,"pad10":19.0},{"label":"-70 dBu","nopad":25.0,"pad10":15.0},{"label":"-76 dBu","nopad":19.0,"pad10":9.0},{"label":"-85 dBu","nopad":10.0,"pad10":0.0},{"label":"-95 dBu","nopad":0.0,"pad10":-10.0}],
"max_peak_spl_5m_vs_need":{"need_100dBA":107,"need_103dBA":110,"drivers":[{"label":"DCX464 HF","value":122.5},{"label":"DE980TN","value":120.9},{"label":"DE250","value":118.3},{"label":"TPL-150 horn","value":115.1},{"label":"TW29BN dome","value":103.1},{"label":"Mundorf U160","value":93.8}]},
"pad_vs_amp_peak_W":[{"pad":0,"W":42,"hiss":25.0},{"pad":3,"W":84,"hiss":22.0},{"pad":6,"W":168,"hiss":19.0},{"pad":9,"W":336,"hiss":16.0},{"pad":12,"W":670,"hiss":13.0}],
"horn_pattern_control_Hz":[{"label":"ME464 70x55","H":621,"V":900},{"label":"ME45 90x40","H":896,"V":4464},{"label":"XT1464 60x50","H":1096,"V":1645},{"label":"ME90 80x60","H":1157,"V":1543},{"label":"XT1086 80x60","H":1202,"V":1938},{"label":"ME60 60x40","H":1543,"V":2637},{"label":"ME20 90x60","H":1916,"V":2874}],
"coverage_std_all_heights_dB":[{"label":"2pt 90x60","std":2.09,"range":10.5},{"label":"2pt 90x40","std":2.28,"range":12.4},{"label":"2pt 70x55","std":2.32,"range":12.1},{"label":"2pt 60x40","std":2.65,"range":15.0},{"label":"4pt 90x60","std":1.90,"range":15.3},{"label":"4pt 70x55","std":2.26,"range":16.5},{"label":"4pt<=4.5m 90x60","std":1.44,"range":9.1},{"label":"4pt<=4.5m 70x55","std":1.80,"range":9.7}],
"lobing_first_null_deg":[{"label":"2-way 12in xo900 ctc0.40","value":28.4},{"label":"2-way 15in xo900 ctc0.48","value":23.4},{"label":"3-way 8in+1in xo2.2k ctc0.22","value":20.8},{"label":"Coax MF/HF","value":null},{"label":"Coax 12in xo400 ctc0.45","value":72.3}],
"listener_angle_below_horn_deg":[{"ear":0.3,"r1.5":44.0,"r5":16.7},{"ear":0.9,"r1.5":31.0,"r5":9.6},{"ear":1.6,"r1.5":5.7,"r5":1.7}],
"throat_D2_pct_4kHz":[{"label":"club peak","1in":7.06,"1.4in":5.04},{"label":"club avg","1in":1.24,"1.4in":0.89},{"label":"ambient peak","1in":0.71,"1.4in":0.5},{"label":"ambient avg","1in":0.12,"1.4in":0.09}]
}}
```