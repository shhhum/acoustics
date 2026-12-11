# 32 — Adversarial review of report 28 (amplifiers)

Date: 2026-12-09. Author: review agent (AI). Nothing here is measured.
Labels: **[S]** computed by me, **[D]** datasheet or web page I opened myself, **[E]** estimate.
My calculation: `scripts/followup4/amps/review/review_calc.py` → `review_output.txt`, `review_results.json`. It is written from scratch and does not import the specialist's script.

## Verdict

**The recommendation stands, with corrections.** Package A (Quattrocanali 8804 DSP+D for the subs, Unica 8K8 for two tops, 12 dB pad on each horn section) is a sound choice. Five things in the report must be fixed before it reaches the owner:

1. The price floor is too low. Expect about **USD 14.4–16.3k**, not 11.6k.
2. The 12-inch "headroom +0.4 dB" is really **"no margin"** (−1.0 to +0.4 dB), and the Unica does not meet the earlier "2.0 kW at 8 Ω per 12-inch" spec.
3. **Package B as written is not quieter than package A.** Its 12-inch channels sit on a noisy 8804. Only the "fallback" (horns moved to the quiet chain, 12-inch drivers left on the Unica) is quieter.
4. The limiter table protects the drivers but not people or the breaker. One value cannot work at all.
5. The 16 Ω driver advice and the 12 dB autoformer are unsupported as written.

## What I reproduced

| Item | Report 28 | My result [S] | Status |
|---|---|---|---|
| Specialist's script re-run in a scratch copy | — | `output.txt`, `results.json`, `chart_data.json` byte-identical | reproduces |
| Control: hiss 29.4 / 11.3 dB SPL | 29.4 / 11.3 | 29.4 / 11.3 (also matches `scripts/tops/review-physics/check.json`) | confirmed |
| Unica noise −76 dBV(A) → dBu | −73.8 dBu | −73.8 dBu (158.5 µV). Datasheet page 2 read directly [D] | confirmed |
| Package A horn hiss, 12 dB pad, 1.5 m | 10.5 (mid), 13.7 per stack | 10.5, 10.8 (high), 13.7 | confirmed |
| Horn level left after 12 dB pad (mid) | +5.2 dB | +5.2 dB | confirmed |
| Sub: 8804, 2400 W at 4 Ω vs 90 V | +0.7 dB | +0.7 dB (98 Vrms). Maker page read [D] | confirmed |
| 12-inch on Unica at 160 V peak vs 153 V | +0.4 dB | +0.4 dB at 160 V; +0.1 dB at the 1500 W datasheet limit; −1.0 dB at 1500 W into the driver's 6.2 Ω minimum | see finding 2 |
| Package B horn hiss, no pad | 5.6 dB SPL | 5.6 (20 µV amp noise); 0.4 if the amp is as quiet as the bare module (7 µV) | confirmed, input assumption matters |
| Package B maximum drive | 25.8 V peak, 41 W | 25.8 V peak, 41.6 W | confirmed |
| 8804 mains at 1/8 and 1/4 power, 220 V | 8.1 / 16.2 A | 8.0 / 15.9 A | confirmed |
| Tops expected mains at 110 V | 5.8 A | 5.8 A (611 W) | confirmed |
| NCx500 module: 7 / 20 µV, 11.5 / 26.8 dB, 380 / 700 / 700 W, 27 A | as stated | Datasheet R2 page 5 read directly [D] | confirmed |
| DCX464 8 Ω and 16 Ω sensitivity and power | 111.1 / 111.4, 112.7 / 113.3, 110 / 80 W | B&C pages read [D]; no test condition stated | confirmed |
| FB464V2: 3.6 kHz, 18/12 dB per octave, no lamps | as stated | B&C page read [D] | confirmed. The V2 page does not mention time alignment or power |

## Findings

### 1. [ERROR] Package A price floor: USD 11.6k is not supported

- The low figure uses USD 5,208 for the Unica 8K8. The same retailer lists the half-power Unica 4K8 at USD 7,743 (report 28's own table). An 8K8 cannot be cheaper than a 4K8.
- Listings I found for the 8K8: USD 7,957 (Solotech) and USD 9,350 (SoundPro) [D, search results; the SoundPro page itself blocked me].
- **Corrected:** package A costs about **USD 14.4–16.3k** [S] at web prices. The second Unica for four tops adds about USD 8.0–9.4k, not 5.2–9.4k.
- Consequence: package A and package B now cost about the same. Package C is less than half.

### 2. [QUALIFIER MISSING] 12-inch headroom on the Unica is "no margin", not "+0.4 dB"

- The Unica datasheet gives 1000 W per channel at 8 Ω with all channels driven, and **1500 W "maximum power-sharing capacity per channel"** [D]. 1500 W into 8 Ω is 154.9 V peak: **+0.1 dB** over the 153 V need [S].
- The 12NW100's minimum impedance is 6.2 Ω [D]. If the 1500 W limit holds at that impedance, the channel reaches 136 V peak: **−1.0 dB** [S].
- At the plain 1000 W rating it is −1.7 dB [S].
- Four 12-inch channels at 1500 W is 6 kW of the amplifier's 8 kW total, so the sharing is possible on paper [S]. How long the amplifier holds it is not published.
- The 153 V need itself rests on the least certain part of the tops model (report 24, finding 4). A 0.4 dB margin is far smaller than that uncertainty.
- The fixed spec from the tops study is "2.0 kW at 8 Ω per 12-inch" (179 V peak). The Unica is **1.0–1.2 dB below that spec** [S]. Report 28 says this in section 5 but not in the summary.
- **Corrected:** "The Unica just reaches the club need on the 12-inch drivers with no margin (−1.0 to +0.4 dB). It gives up about 1 dB of the tops' maximum level compared with a 175 V amplifier. Measuring item 3 in the report (peak volts on kick before clip) decides it."
- If that 1 dB matters to the owner, the fix is a second 8804 for the four 12-inch drivers (+1.2 dB vs need), with the Unica replaced by a smaller quiet amplifier for the horns only.

### 3. [ERROR] Package B is not "the quietest" as specified

- Report 28 computes 12-inch hiss with a sensitivity of 89.4 dB per driver. That is the simulated 100–400 Hz free-field figure. Amplifier noise is wideband, and above a few hundred hertz the cone works at its datasheet sensitivity, **96 dB** [D, B&C 12NW100 page].
- With 96 dB, one 12-inch channel on an 8804 gives **9.1 dB SPL** at 1.5 m, and the two channels of one top **12.1 dB SPL** [S, same 3 kHz bandwidth assumption as the report; 8804 noise is itself an estimate].
- Whole stack at 1.5 m, horn plus 12-inch channels [S/E]:

| Configuration | Horn channels | 12-inch channels | Whole stack |
|---|---|---|---|
| Package A (all on Unica, 12 dB pad) | 13.7 | 2.2 | **14.0 dB SPL** |
| Package B as written (12-inch on a second 8804) | 8.7 | 12.1 | **13.7 dB SPL** |
| Fallback (horns on NCx500, 12-inch stay on Unica) | 8.7 | 2.2 | **9.6 dB SPL** |

- **Corrected:** package B as written buys no audible hiss benefit over package A (0.3 dB). The quiet option is the fallback layout. Package B should be redefined as "8804 for subs + Unica for the 12-inch drivers + quiet horn chain", or dropped.
- The statement "the 12-inch channels do not hiss audibly: +2.5 dB SPL on an 8804" becomes "about 9 dB SPL per channel on an 8804, similar to a padded horn channel on the Unica" [S/E].

### 4. [QUALIFIER MISSING] The 5.6 dB SPL figure needs a digital feed into the small processor

- The calculation counts only the Flex Eight's output-converter noise.
- The Flex Eight has no Dante or AES3 input. Its inputs are USB, S/PDIF, optical and analog RCA [D, retailer pages; the maker page blocked me].
- If it is fed analog from a typical converter with −90 dBu of noise, the same chain gives **25.6 dB SPL** [S]. That is the original warning case from report 24.
- **Corrected:** "5.6 dB SPL only with a digital feed (S/PDIF or USB) and with level control done upstream in the digital domain. Budget one Dante-to-S/PDIF or AES3 converter."
- Other points the report does not state for this chain:
  - The NCx500 input is DC-coupled and its protection reacts only above 15 V DC at the output [D]. **Fit a series capacitor on the high section** here too, as in package A.
  - The 20 µV noise figure belongs to the Hypex buffer at 26.8 dB gain. The builder's 19.2 dB stage is unpublished. The result is between 0.4 and 5.6 dB SPL [S].
  - The builder's gain steps (14.2 / 19.2 / 24.2 dB) are confirmed only for the mono and three-channel models on a reseller page, not for the stereo model [D].
  - "The hardware protects the driver" is true only for heat. 41 W can still destroy the high diaphragm if a crossover filter is missing or wrong. It also allows 127 dB SPL continuous at 1 m from the mid section [S].
  - Limiters and delay in the Flex Eight are not verified. Its volume control is reachable by anyone (front knob, remote).

### 5. [ERROR] Limiter table: one value cannot act, and the table does not protect people or the breaker

- **Horn high:** peak limiter 56 V peak at the amplifier equals 39.6 Vrms for a sine. The RMS limiter is set at 50 Vrms. It can never engage [S]. Corrected starting value: about **28 Vrms at the amplifier** (7 Vrms, 6 W at the driver) [E].
- **Horn mid:** the RMS limiter (59 Vrms at the amp, 15 Vrms at the driver) equals the *peak* club need held continuously. That permits about **126 dB SPL at 1 m and 122 dB SPL at 1.5 m, continuously**, from one top [S]. It is a driver-heat limit, not a loudness limit. A level cap for the club target (peaks 12 dB above average) is about **22 Vrms at the amplifier** (5.5 Vrms at the driver) [S].
- **"A wrong setting cannot easily burn it":** through the 12 dB pad the Unica can still deliver 28 Vrms. That is 100 W into the high section, which is rated 80 W [S]. The statement holds for the mid section only. The system can reach about 131 dB SPL at 1 m with limiters off [S].
- **Subs and mains:** with all four sub RMS limiters at 63 Vrms, the 8804 can draw about **26 A at 220 V** (about 20.5 A with the rear pair at −2.5 dB) [S, linear from the datasheet 1/8-power point]. That is above the 20 A breaker. "16.2 A worst case" is the one-quarter-power case, not the worst case.
  - **Corrected:** to hold the circuit at 16 A continuous, set the long-term sub RMS limiter to about **49 Vrms per sub** (or 56 Vrms front with the rear pair 2.5 dB lower) [S]. Keep the peak limiter at 127 V.
- **Corrected statement for the owner:** "The limiter values protect the loudspeakers. A separate locked master level cap sets how loud the room can get."

### 6. [UNSUPPORTED] "Use the 16 Ω DCX464 for a free 1.4 dB less hiss"

- The saving assumes both sensitivities are at 1 W into the nominal impedance.
- B&C lists minimum impedance 6.4 Ω (8 Ω mid) and 8.6 Ω (16 Ω mid) [D]. The "16 Ω" unit is about 1.3 times the impedance, not 2 times [S].
- Depending on the unstated test condition, the 16 Ω version is anywhere from **1.4 dB quieter to 1.6 dB noisier** [S]. Report 28 lists this in its caveats, but the summary and package table present 9.1 dB SPL as a result.
- **Corrected:** choose the impedance version on availability and on the pad parts, not on hiss. Drop the 9.1 dB SPL figure from the summary.

### 7. [UNSUPPORTED] The 12 dB autoformer: no part identified

- The whole hiss result of package A depends on a 4:1 autoformer on each horn section. Report 28 names no product and estimates USD 50–75 [E].
- My search found no off-the-shelf 12 dB speaker-level autoformer for compression drivers. Candidates are 70 V line transformers used as autoformers, or a custom-wound part [E]. Neither is verified for 59 Vrms at 400 Hz.
- A resistor pad (6.0 Ω in series, 2.67 Ω across the driver) gives the same 12 dB and the same hiss [S]. It costs little. Its drawbacks: about 57 W of heat at club average and about 400 W if the amplifier is driven to the mid RMS limiter [S], and the driver sees 1.85 Ω instead of near zero, which changes its response slightly [E].
- **Corrected:** "A 12 dB pad is required at each horn section. The part is not yet chosen. Start with a 100 W resistor pad and the lower RMS limiter from finding 5; change to an autoformer if one is sourced and tested."

### 8. [ERROR, does not change the choice] Unica power figures at 4 Ω

- Report 28 uses 1000 W at 4 Ω and rejects the Unica for a parallel 12-inch pair (−4.7 dB) and for subs (63 Vrms, −3.1 dB).
- The datasheet's power-sharing figure at 4 Ω is **2000 W** [D]. That is 89.4 Vrms: **−1.7 dB** for the pair and **−0.05 dB** for a sub [S].
- Four subs at 2000 W use the whole 8 kW of one Unica, so it is still not the sub amplifier of choice. The rejection stands, but the reason is total power, not channel voltage.

### 9. [QUALIFIER MISSING] Mains for the tops amplifier

- "Datasheet ceiling 12 A at 115 V" is the draw at one-eighth power, not a ceiling [D]. The inlet is a 20 A IEC C20 [D].
- At 110 V the one-eighth-power figure is 12.5 A [S]. That is at the limit of a 15 A outlet circuit.
- **Corrected:** put the Unica on its own 110 V / 20 A circuit, or better on 220 V (6.1 A at one-eighth power [D]). It needs a C19 power cord.

### 10. [QUALIFIER MISSING] "Every key number comes from a datasheet"

- True for: Unica noise, voltage and power; 8804 power and voltage; driver sensitivity.
- Not true for: the 8804 noise (borrowed), the pad part (finding 7), the price (finding 1), and the test condition of the driver sensitivity.
- The Unica datasheet was read from a distributor's copy, not from the maker's site. Its noise figure is "typical" and A-weighted. A unit 3 dB worse gives 13.5 dB SPL; the analog input gives 14.5 dB SPL [S].
- The difference between package A (10.5) and the quiet chain (5.6) is 5 dB. Datasheet "typical" noise can be off by about 3 dB either way [E]. Both figures are near the threshold of hearing in a silent room and well below normal room noise [E]. Present the quiet chain as insurance, not as an audible upgrade.

### 11. Small points

- The "11 dB SPL target" is inherited from report 24. It is a design figure, not a hearing threshold.
- "Up to 6 dB above the single-channel figure between two stacks" requires being 1.5 m from both stacks at once. The stacks are about 5 m apart, so this cannot happen. Use the per-stack figure.
- Powersoft's name for the product is "Unica 8M 8K8" [D, retailer listings]. Use it when asking for a quote.
- T904 signal-to-noise (108 dB(A)) and 32 dB gain are confirmed in a Powersoft T-series sheet hosted by a distributor [D, via search].
- Taiwan: Seapower Technology is named as a Powersoft distributor in two trade articles [D]. I found no Powersoft statement. Confirm by phone.
- Flex Eight noise: retailers disagree (125 and 128 dB(A)). The report used the worse one. Fine.

## Chart data check (`chart_data.json` against the report text)

The JSON matches the report tables. It therefore carries the same errors:

| Field | In JSON | Should be |
|---|---|---|
| Package A `price_usd_low` | 11628 | about 14400 |
| Package A `upgrade_to_4_tops` | "+USD 5.2-9.4k" | "+USD 8.0-9.4k" |
| Package A `lowmid_margin_dB` | 0.4 | show as a range, −1.0 to +0.4 |
| Package B name | "quietest for lying/seated sessions" | not quieter per stack unless the 12-inch drivers move to the Unica |
| Unica 8K8 `W_8ohm`, `W_4ohm` | 1000, 1000 | add power-sharing values 1500, 2000 |
| Unica 8K8 `price_usd_low` | 5208 | about 7957 |
| Package C `hiss_note` | "about 4.6 dB SPL" | report text says "about 5 dB"; same thing, keep as an estimate |
| No field for whole-stack hiss | — | add 14.0 / 13.7 / 9.6 if the chart compares packages on hiss |

`hiss_bars` (nine values) match the report and my calculation.

## Practical check

- **Fit:** two 1U amplifiers, 400 mm deep [D]. No issue. Outputs are Phoenix terminal blocks, not speakON [D].
- **Buildable:** everything is a catalogue item except the 12 dB pad (finding 7).
- **Fans:** both amplifiers have fans. The rack must stay outside the room, as already planned.
- **Safety at full level:** the amplifier set can drive each top well past the club target (finding 5). The limiter table needs a loudness cap separate from the driver limits.

## Negative results of this review

- I could not open the maker pages for the miniDSP Flex Eight, the Buckeye stereo amplifier, or the SoundPro price pages (blocked or rate-limited). Those figures stay secondary.
- I did not find a published noise figure for the 8804, the Dynacord L3600FD or the Hypex FA252. Package C's hiss stays unknown.
- I did not find a ready-made 12 dB autoformer.

## The recommendation as it should be stated

Buy **one Powersoft Quattrocanali 8804 DSP+D for the four subs and one Powersoft Unica 8M 8K8 for the two tops**, with a **12 dB pad on each horn section** and a series capacitor on each high section. Two rack units, one brand, one software. Expect about **USD 14–16k** at web prices; get a quote.

- Sub voltage: +0.7 dB over the 90 V need [S].
- 12-inch drivers, one per channel: the Unica just reaches the club need with **no margin** (−1.0 to +0.4 dB) and is about 1 dB below the earlier 2 kW spec [S]. Check peak volts on kick with the first top.
- Horn hiss: about **10.5 dB SPL per channel, 14 dB SPL per stack at 1.5 m**, digital input only [S]. This is near the threshold of hearing in a silent room.
- Keep the horns off big amplifier channels (about 20 dB SPL even with the pad) [S].
- The 12 dB pad part is not yet chosen. Start with a resistor pad; move to an autoformer if one is found and tested.
- Choose the 8 Ω or 16 Ω DCX464 on availability. The hiss difference is not established.
- **If hiss is audible** with the first top: move only the horn sections to a small processor plus two Hypex NCx500 stereo amplifiers (about USD 3.1k plus a digital converter). That gives about **9.6 dB SPL per stack** [S/E]. It needs a digital feed.
- **Do not buy package B as written** (second 8804 on the 12-inch drivers). It is no quieter per stack than package A.
- **Mains:** the sub amplifier gets the 220 V / 20 A circuit to itself, with the long-term sub limiter at about 49 Vrms so it stays within 16 A [S]. The Unica goes on its own circuit, 220 V preferred.
- **Limiters:** the driver limits in report 28 are not a loudness limit. Add a locked master level cap. Correct the horn-high RMS limiter to about 28 Vrms at the amplifier.
- **Package C** (about USD 6–7k) only if budget rules: about 2 dB less kick headroom, no network, and a hiss figure nobody has published.

## Sources opened for this review

- Powersoft Unica datasheet (distributor copy, both pages read): https://www.audiovision.ro/static/files/ps-unicak8-ds-en.pdf
- Powersoft Quattrocanali 8804 DSP+D: https://www.powersoft.com/en/products/install-amps/quattrocanali-8804-dspd
- Hypex NCx500 OEM datasheet R2 (pages 1–8 read): https://www.hypex.nl/media/48/42/e3/1723282260/NCX500%20-%20Datasheet%20R2.pdf
- B&C DCX464 8 Ω: https://www.bcspeakers.com/en/products/coaxial-driver/1-4/8/dcx464-8 ; 16 Ω: https://www.bcspeakers.com/en/products/coaxial-driver/1-4/16/dcx464-16
- B&C FB464V2: https://bcspeakers.com/en/products/crossovers/0/8/FB464V2
- B&C 12NW100: https://www.bcspeakers.com/en/products/lf-driver/12-0/8/12nw100
- Unica 8K8 prices (search results): https://shop.solotech.com/products/powersoft-pf000682-unica-8m-8k8-8-channel-1000-watt-amplifier ; https://soundpro.com/products/powersoft-unica-8m-8k8
- T-series sheet with T904 column (search result): https://www.la-bs.com/ObjetsMultimedia/58248/FR/T304_POWERSOFT_dt.pdf
- Buckeye gain steps (reseller, mono and 3-channel): https://www.extremehifi.com/product/buckeye-amps-hypex-ncx500-31Bl-ni
- miniDSP Flex Eight (retailers): https://www.audiophonics.fr/en/dsp-av-processors/minidsp-flex-eight-digital-audio-processor-dsp-2x8-channels-sharc-adsp21489-xmos-bluetooth-50-aptx-hd-ldac-p-16775.html ; https://www.audiohobby.eu/en/minidsp-box/18283-minidsp-flex-eight-audio-processor.html
- Taiwan distributor mentions: https://www.prosoundweb.com/1-sound-opens-distribution-in-taiwan-with-the-appointment-of-seapower-technology/ ; https://lsionline.co.uk/news/1-sound-partners-with-seapower-in-taiwan
