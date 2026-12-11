# 28 — Amplifier recommendations for the whole system (subs + tops)

Date: 2026-12-09. Author: amplifier specialist (AI agent, follow-up 4). Nothing here is measured.
Labels: **[S]** computed by me (script below), **[D]** datasheet or retailer page (URL in the source list), **[E]** estimate or rule of thumb.

Scripts and raw output: `scripts/followup4/amps/amps_calc.py` → `output.txt`, `results.json`, `chart_data.json`.

## The answer in five lines

1. **Buy two amplifiers, both Powersoft, both with built-in processing: one Quattrocanali 8804 DSP+D for the four subs and one Unica 8K8 (eight channels) for the two tops.** Two rack units, one software, about USD 11.6–16.3k [D, web prices].
2. **Do not put the horn on a big amplifier channel.** A 2 kW channel hisses about 20 dB SPL at 1.5 m even through a 12 dB pad [S]. The Unica is 10 dB quieter at its output and computes to **10.5 dB SPL per horn channel with a 12 dB pad** — inside the earlier 11 dB target [S].
3. **If the room must be as quiet as possible for lying listeners**, drive the horns from a small low-gain hi-fi-class amplifier (Hypex NCx500) fed by a small separate processor. That computes to **about 5.6 dB SPL with no pad at all** [S], and the amplifier physically cannot overpower the horn driver. It costs about the same but adds a second processor and software.
4. **The cheapest workable set is about USD 6–7k** (three Dynacord L3600FD + two Hypex plate amps). It gives up about 2 dB of kick headroom, network control, and a verified hiss figure.
5. **Mains:** the sub amplifier alone can fill the dedicated 220 V / 20 A circuit on a hard club night (16 A worst case [S]). Put the tops amplifier on a separate circuit (about 6 A at 110 V expected [S]).

## 1. What the amplifiers have to do

| Load | Count now (later) | Need | Source |
|---|---|---|---|
| Sub, B&C 21SW152-4, one per channel | 4 (4) | 90 Vrms into 4 Ω (2 kW) | sub study, fixed |
| Low-mid, B&C 12NW100 8 Ω | 4 (8) | 153 V peak needed at the top of the club brief; 179 V peak is the driver limit | report 23 |
| Horn mid, DCX464 MF | 2 (4) | 22 V peak at the driver (8 Ω) | report 23 |
| Horn high, DCX464 HF | 2 (4) | 10 V peak at the driver | report 23 |

Two things matter far more than "watts":
- **Peak voltage** for the subs and the 12-inch drivers.
- **Output noise** for the horn. The horn driver turns 1 W into 111 dB [D]. It makes any amplifier's background noise audible to someone lying 1.5 m away.

### DCX464: 8 Ω or 16 Ω?

B&C sells both [D]. Listed sensitivity is 111.1 / 111.4 dB (8 Ω, mid / high) and 112.7 / 113.3 dB (16 Ω). B&C does not state the test condition; I treat it as 1 W, as the earlier reports did.

| Version | Level at 2.83 V (mid) [S] | Hiss change [S] | Voltage needed for club level [S] |
|---|---|---|---|
| 8 Ω | 111.1 dB | 0 | 22 V peak |
| 16 Ω | 109.7 dB | **−1.4 dB** | 25.9 V peak |

The 16 Ω version is a free 1.4 dB of hiss reduction when the amplifier has voltage to spare (package A). Use the 8 Ω version with the low-gain amplifier (package B), which has little voltage to spare.

## 2. Control: the earlier hiss numbers reproduce

Method reused from report 24 (`scripts/tops/review-physics/check.py`): hiss = sensitivity at 2.83 V + 20·log(noise voltage / 2.83 V) − pad − 20·log(distance).

| Case | Recorded | Reproduced [S] |
|---|---|---|
| Typical DSP (−90 dBu) + 32 dB amp, 9 dB pad, 1.5 m | 29.4 dB SPL | **29.4** |
| Whole chain at −76 dBu, 9 dB pad, 1.5 m | 11.3 dB SPL | **11.3** |

All new hiss numbers use the same formula. Only the noise voltage and the pad change.

## 3. Amplifiers checked

Output noise is in dBu at the speaker terminals. Lower (more negative) is quieter.

| Model | Ch | W at 8 / 4 / 2 Ω | Peak volts | Output noise | Processing | Network | Size | Price (USD) | Verified? |
|---|---|---|---|---|---|---|---|---|---|
| Powersoft Quattrocanali 8804 DSP+D | 4 | 1600 / 2400 / 1800 [D] | 175 [D] | −63.9 dBu **[E]** (S/N borrowed from T904) | FIR, peak + RMS + TruePower limiters, 100 ms delay [D] | Dante/AES67 | 1U, 7 kg | 6,220–6,692 [D] | power, volts, mains: yes. noise: no |
| Powersoft T904 | 4 | 1600 / 2000 / 1800 [D] | 175 [D] | −63.9 dBu [S] from 108 dB(A) S/N | same family, FIR to 42.6 ms [D] | Dante, AES3 | 1U, 7.8 kg | 7,159 [D] | power: yes. S/N, gain 32 dB: secondary copy |
| **Powersoft Unica 8K8** | 8 | 1000 / 1000 / 1000 (up to 1500 at 8 Ω on one channel if others are lightly used) [D] | 160 [D] | **−73.8 dBu [D]** (−76 dBV(A), Dante in; analog in is 4 dB worse) | FIR, peak + RMS + TruePower limiters, dynamic EQ, 50 snapshots, 2.6 ms latency [D] | Dante/AES67 | 1U, 7.9 kg | 5,208–9,350 [D, two listings disagree] | yes (datasheet read) |
| Powersoft Unica 4K8 | 8 | 500 / 500 / 500 [D] | 160 [D] | −73.8 dBu [D] | as 8K8 | Dante/AES67 | 1U | 7,743 [D] | yes |
| Powersoft Mezzo 604 AD | 4 | 150 / 150 / 150 [D] | 142 [D] | −61.8 dBu [S] from >102 dB(A) +2 dB | DSP | Dante/AES67 | half-rack | 2,163 [D] | power: yes. S/N: secondary copy |
| Linea Research 44M10 (Dante) | 4 | 1500 / 2500 / 2500 [D] | not published | −71.0 dBu [S] from 114 dB(A) dynamic range | LIR/FIR, multiband limiters, excursion limiter [D] | Dante, AES3 | 2U, 12.5 kg | ≈4,630–6,260 [D, from GBP] | power, range, gain 32 dB: yes |
| Linea Research 48M10 (Dante) | 8 | 1250 / 1250 / 1250 [D] | not published | −71.8 dBu **[E]** | as 44M | Dante, AES3 | 2U | ≈5,690–7,540 [D, from GBP] | power only |
| Dynacord L3600FD | 2 | 950–1100 / 1800 / — [D, sources disagree at 8 Ω] | ≈120 [S] | **not found** | FIR, limiters; USB only [D] | none | 2U, 18.2 kg | 1,699–2,009 [D] | power, gain 32 dB: yes. noise: no |
| Crown XTi 6002 | 2 | 1200 / 2100 / 3000 [D] | ≈139 [S] | −61.0 dBu [S] from 103 dB(A), unconfirmed | basic, no FIR [D] | USB | 2U | 3,089 [D] | power, price: yes |
| Hypex NCx500 module in a stereo chassis | 2 | 380 / 700 / 700 [D] | 78 at full gain | **−91.8 dBu** (20 µV buffered) or −100.9 dBu (7 µV unbuffered) [D] | none | none | 2U [E], fanless | 1,095 [D] | module: yes (datasheet read). Builder's gain steps (14.2 / 19.2 / 24.2 dB): secondary |
| Hypex FusionAmp FA252 (plate amp) | 2 | 150 / 250 / — [D] | ≈49 [S] | **not published** | 15 biquads, FIR option, delay, 3 presets [D] | AES/EBU, S/PDIF, analog in | plate, fanless | ≈510–620 [D, from EUR] | power, DSP: yes. noise: no |
| miniDSP Flex Eight (processor, not an amp) | 8 out | 2 Vrms out | — | ≈ −117 dBu [S] from 125 dB(A) | 4 presets; FIR and limiter details not verified | USB, S/PDIF, analog in | desktop | ≈870 [D] | retailer pages only |

Not evaluated in depth (no verified noise data found in the time available): Lab.gruppen PLM+ / D-series, Dynacord IPX / TGX, MC2 / XTA, Powersoft Ottocanali. Any of them can replace the 8804 on the subs if it delivers ≥ 90 Vrms into 4 Ω per channel.

## 4. Horn hiss per amplifier (the deciding table)

Hiss of one horn channel (mid section, 8 Ω driver) at 1.5 m [S]. "Level left" is how many dB the amplifier still has above the club need after the pad. Target: about 11 dB SPL or less.

| Horn channel driven by | Pad | Hiss, dB SPL | Level left | Verdict |
|---|---|---|---|---|
| Typical DSP + 32 dB amp (the earlier warning case) | 9 dB | 29.4 | — | audible |
| Powersoft Mezzo 604 AD | 12 dB | 22.5 | +4.2 dB | fails |
| Powersoft T904 / 8804 | 12 dB | 20.4 | +6.0 dB | fails |
| Powersoft T904 / 8804 | 18 dB | 14.4 | 0.0 dB | fails, no level left |
| Linea 48M10 (noise estimated) | 12 dB | 12.5 | +4.2 dB | near miss |
| Powersoft Unica 8K8, Dante in | 9 dB | 13.5 | +8.2 dB | near miss |
| **Powersoft Unica 8K8, Dante in** | **12 dB** | **10.5** | **+5.2 dB** | **passes** |
| Unica 8K8 with the 16 Ω driver | 12 dB | 9.1 | +3.8 dB | passes |
| Unica 8K8 | 15 dB | 7.5 | +2.2 dB | passes, little level left |
| **Flex Eight → NCx500 at 19.2 dB gain** | **none** | **5.6** | **+1.4 dB** | **passes, quietest verified** |
| Flex Eight → NCx500 at 24.2 dB gain | none | 7.2 | +6.4 dB | passes |
| Flex Eight → NCx500 at 26.8 dB gain | 6 dB | 2.6 | +3.0 dB | passes |

- Mid + high channels together are 3 dB above these figures per stack (package A: 13.7 dB SPL; package B: 8.7) [S]. A listener between two stacks hears up to 6 dB above the single-channel figure (report 24).
- The Unica figure is a "typical", A-weighted datasheet number. Unweighted noise is about 2 dB higher [E].
- **The 12-inch channels do not hiss audibly.** On the Unica: −7 dB SPL per channel at 1.5 m; on an 8804: +2.5 dB SPL [S, assuming the cone radiates amplifier noise up to 3 kHz].

## 5. Can each amplifier drive the 12-inch drivers and the subs?

| Amplifier | One 12" per channel (8 Ω): vs need / vs driver limit | Pair in parallel (4 Ω): vs need | Sub (4 Ω) vs 90 V |
|---|---|---|---|
| Quattrocanali 8804 DSP+D | **+1.2 dB / −0.2 dB** | −0.9 dB at rated power | **+0.7 dB** (98 Vrms) |
| T904 | +1.2 dB / −0.2 dB | −1.7 dB | −0.1 dB |
| Unica 8K8 | **+0.4 dB / −1.0 dB** | −4.7 dB (and 48 A current limit) | −3.1 dB: not a sub amp |
| Linea 44M10 | +0.1 dB / −1.3 dB | −0.7 dB | +0.9 dB |
| Linea 48M10 | −0.7 dB / −2.0 dB | −3.7 dB | −2.1 dB |
| Dynacord L3600FD | −1.9 dB / −3.2 dB | **−2.1 dB** | **−0.5 dB** |
| Crown XTi 6002 | −0.9 dB / −2.2 dB | −1.4 dB | +0.2 dB |

All [S] from datasheet power and peak-voltage figures [D].

**One channel per 12" or both on one channel?**
- **One each (recommended).** Each driver sees the amplifier's full peak voltage at 8 Ω. The Unica has exactly the eight channels this needs for two tops.
- **Both in parallel on one channel.** Needs the same voltage into 4 Ω. Amplifiers are rated for less voltage at 4 Ω, so you lose 1–5 dB of kick headroom unless you buy a much larger amplifier. Peak current at the club need is about 48 A [E, assuming 3.2 Ω minimum], which is the Unica's limit. Only worth doing in the low-cost package.
- The "2 kW at 8 Ω" figure in the earlier reports is the voltage of the driver limit (179 V peak). A 175 V amplifier is 0.2 dB short of that, and a 160 V amplifier 1.0 dB short. Both still exceed the 153 V the club target needs.

## 6. B&C's passive crossover for the horn (FB464)

What it is [D]: a small board that splits one amplifier channel into mid and high for the DCX464 on the ME464 horn. Crossover 3.6 kHz, 18 dB/octave on the mid, 12 dB/octave on the high, 8 Ω or 16 Ω versions. B&C says it time-aligns the two sections with no loss of sensitivity. The first version has lamp protection (a retailer lists 250 W); the V2 has stronger coils and no lamps.

| | Active (two channels per horn) | FB464 (one channel per horn) |
|---|---|---|
| Amp channels, two tops / four tops | 8 / 16 | 6 / 12 |
| Mid and high level, EQ, delay | separate | fixed by the board |
| Limiters | one per section (110 W mid, 80 W high) | one shared; must be set for the weaker high section |
| Crossover | 4 kHz, steep, adjustable | 3.6 kHz, gentle on the high side: more stress on the high section at club level [E] |
| Mid high-pass at 400 Hz | in the amp | **still needed in the amp** (the board has none) |
| Hiss per stack | two channels | one channel: 3 dB less [S] |
| Lamp version at high level | — | lamps compress the level slightly [D] |

**Verdict.** It works and B&C designed it for exactly this horn. Use it where channels are scarce: the low-cost package, or rear tops. Do not use it on the main tops in package A, because the Unica already has the channels and separate limiters protect the driver better.

## 7. Three complete packages

Prices are web retailer prices, not quotes. Mains "worst case" uses the datasheet figure at one-eighth of rated power [D]; "expected" is computed from the club target with 15 dB peaks [S].

| | **A — one brand, install** | **B — quietest** | **C — lowest cost** |
|---|---|---|---|
| Sub amp | Quattrocanali 8804 DSP+D | Quattrocanali 8804 DSP+D | 2 × Dynacord L3600FD |
| 12" amp | Unica 8K8, ch 1–2 and 5–6 | second 8804 DSP+D, one 12" per channel | 1 × L3600FD, each top's pair in parallel |
| Horn amp | Unica 8K8, ch 3–4 and 7–8, with 12 dB autoformers | 2 × Hypex NCx500 stereo amp at 19.2 dB gain, no pad | 2 × Hypex FusionAmp FA252, one inside each horn box |
| Extra processor | none | miniDSP Flex Eight for the horns | none (each amp has its own) |
| Channels | 12 | 12 | 10 |
| Rated power | 17.6 kW | 20.7 kW | 11.4 kW |
| Horn hiss at 1.5 m, per channel [S] | **10.5 dB SPL** (9.1 with 16 Ω drivers) | **5.6 dB SPL** | **not computable** (FA252 noise unpublished). About 5 dB SPL if it matches the NCx500 module [E] |
| 12" headroom vs club need [S] | +0.4 dB | +1.2 dB | **−2.1 dB** |
| Sub voltage vs 90 V [S] | +0.7 dB | +0.7 dB | −0.5 dB |
| Rack units | 2 | about 7 | 6 (plate amps live in the tops) |
| Mains, sub circuit at 220 V | 8.1 A typical, **16.2 A worst case** | same | 6.9 A, 13.8 A worst case [E] |
| Mains, tops circuit | 5.8 A expected at 110 V (13.1 A datasheet ceiling) | 6.0 A expected at 110 V (16.7 A ceiling) | 6.4 A expected at 110 V |
| Whole system on 220 V, one-eighth power | 14.6 A | 16.5 A | 10.6 A |
| Fans | both amps have fans | 8804s have fans; horn amps silent | L3600FD have fans; plate amps silent |
| Network / remote presets | Dante + ArmoníaPlus, one snapshot recall | Powersoft as A, plus a second preset switch on the Flex Eight | none; three separate recalls |
| Price now (USD) | **11.6–16.3k** | **15.5–16.4k** | **6.1–7.3k** |
| Upgrade to four tops | + 1 Unica 8K8 (+1U, +5.2–9.4k) | + 1 8804 + 2 NCx500 amps (+8.4–8.9k); processor already has the outputs | + 1 L3600FD + 2 FA252 (+2.7–3.2k) |
| Taiwan availability | Powersoft: trade press names Seapower Technology (New Taipei) as distributor [D]; confirm | Powersoft as A; Hypex-based amps and miniDSP are mail order — unchecked | unchecked |

### Channel map, package A

| Amp | Channel | Drives | Processing |
|---|---|---|---|
| 8804 DSP+D | 1 | Sub, front left | high-pass 27–29 Hz, low-pass 100 Hz |
| | 2 | Sub, front right | same |
| | 3 | Sub, rear left (canceller) | polarity inverted, −2.5 dB, 17.5 ms delay |
| | 4 | Sub, rear right (canceller) | same as 3 |
| Unica 8K8 | 1, 2 | Left top, the two 12" (one each) | 100–400 Hz |
| | 3 | Left top, horn mid, through a 12 dB autoformer | 400 Hz–4 kHz |
| | 4 | Left top, horn high, through a 12 dB autoformer + series capacitor | above 4 kHz |
| | 5, 6 | Right top, the two 12" | 100–400 Hz |
| | 7 | Right top, horn mid, through autoformer | 400 Hz–4 kHz |
| | 8 | Right top, horn high, through autoformer + capacitor | above 4 kHz |
| second Unica 8K8 (later) | 1–8 | Rear tops, same pattern | −6 dB, ≤ 5 ms (Addendum 4) |

## 8. Gain structure: where to set what

**The rule.** Noise made *after* the processor (converter and power stage) cannot be turned down in software. Only three things lower it: a quieter amplifier, less analog gain, or a pad between amplifier and driver. Turning a channel down in the processor does not reduce hiss.

**Package A (Powersoft).**
- Feed the amplifiers digitally (Dante or AES3). The Unica is 4 dB quieter that way than through its analog inputs [D].
- Leave amplifier gain at default. Do all level matching in the processor.
- Fit a **12 dB autoformer (4:1 voltage)** at each horn section. This is 3 dB more than the earlier reports' 9–10 dB, because the Unica's noise is −73.8 dBu, not −76 dBu.
- Set limiters in volts at the amplifier output. With the pad, amplifier volts = driver volts × 4.

| Channel | Club: peak limiter | Club: RMS limiter | Ambient preset |
|---|---|---|---|
| Sub (each) | 127 V peak [E] | 63 Vrms, 2–5 s [E] | RMS 32 Vrms |
| 12" (each) | amplifier ceiling (160 V; driver limit is 179 V) | 63 Vrms [E] | 10 dB lower |
| Horn mid, 8 Ω, after 12 dB pad | 124 V peak at the amp = 31 V at the driver [S] | 59 Vrms at the amp = 15 V at the driver [S] | 39 V peak at the amp |
| Horn high, 8 Ω, after 12 dB pad | 56 V peak at the amp = 14 V at the driver [S] | 50 Vrms at the amp = 12.6 V at the driver [S] | 18 V peak at the amp |

- Horn peak limiters sit 3 dB above the computed club need. RMS limiters sit 6 dB below the driver's nominal power voltage [E]. Refine both with the first prototype.
- With the 12 dB pad the Unica can deliver at most 28 Vrms to the mid driver, which is about its 110 W nominal rating [S]. A wrong setting cannot easily burn it.
- Use the amplifier's TruePower limiter on the subs and the 12" drivers if the driver data is entered.

**Package B (low-gain horn amplifier).**
- Choose the amplifier gain so that the processor at full output just reaches the club need: 2 Vrms × 19.2 dB = 25.8 V peak, against 22 V needed [S].
- That ceiling is 41 W into 8 Ω [S]. The mid section is rated 110 W and the high section 80 W [D], so the hardware itself protects the driver.
- No pads. Use the 8 Ω DCX464. (The 16 Ω version needs the 24.2 dB gain step: 5.8 dB SPL hiss [S].)
- Match the processor's delay to the Powersoft amplifiers (2.5–2.6 ms fixed latency [D]) when aligning the 400 Hz crossover.

**Presets (all packages).**
- **Ambient:** all limiters 6–10 dB lower, gentler sub high-pass if excursion allows, 2-point stereo.
- **Club:** full limiters, a locked master ceiling.
- The pads and the amplifier gain stay the same in both. Hiss is therefore the same in both presets, which is why it has to be solved in hardware.

## 9. Mains

- Taiwan: 110 V / 60 Hz, 220 V available. All Powersoft units accept 100–240 V [D]. Check the voltage setting of Hypex and Dynacord units when ordering.
- **Sub circuit (220 V / 20 A, already planned).** The 8804 draws 1,676 W at one-eighth power [D] = 8.1 A at 220 V. With limiters working hard (one-quarter power) it is about 16.2 A [S], right at the 16 A continuous limit of a 20 A breaker. **Nothing else should share this circuit.**
- **Tops circuit.** Expected draw at club level is about 610 W = 5.8 A at 110 V [S]. The datasheet ceiling for the Unica is 12 A at 115 V [D]. One ordinary 110 V / 20 A circuit is enough; 220 V is better if available.
- Switch amplifiers on in sequence, a few seconds apart.

## 10. Fans

- Every amplifier that can drive a sub or a 12" has a fan. The rack stays outside the room, as already planned.
- The Mezzo's fan data [D]: off below 1 W per channel, ≤ 30 dBA at 1 m up to 4 W, ≤ 45 dBA beyond. No fan curves were found for the Unica or the 8804.
- The Hypex NCx500 and FusionAmp units have no fans. They are the only ones that could sit inside the room.

## 11. Recommendation

**Package A: Quattrocanali 8804 DSP+D + Unica 8K8, with 12 dB autoformers on the horn sections.**

Why:
- It is the only package where every key number is verified from a datasheet and still passes: sub voltage +0.7 dB, 12" headroom +0.4 dB, horn hiss 10.5 dB SPL.
- Two rack units, one brand, one software, one preset recall for ambient and club.
- The eight Unica channels match two tops exactly. A second Unica later runs the rear tops.
- The Unica's output noise is the best *published* figure among the multi-channel install amplifiers checked.

**Planned fallback.** If the first top's hiss is audible to someone lying at 1.5 m, move only the horn sections to package B's chain (Flex Eight + two NCx500 amps, about USD 3.1k). That drops hiss to about 5.6 dB SPL and frees four Unica channels.

What would change the choice:
- **Rack has to be inside the room:** none of the big amplifiers is quiet enough. Rethink the rack location first.
- **Four tops from day one:** buy two Unica 8K8, or use the FB464 on the rear tops to save four channels.
- **Budget under about USD 8k:** package C, accepting −2 dB kick headroom, no network, and an unverified hiss figure.
- **Quiet sessions are the main use and the owner accepts two processors:** package B from the start.
- **A measured Unica noise figure worse than about −71 dBu:** package B's horn chain.
- **A local distributor offers Linea Research at a clearly lower price:** 44M10 + 48M10 is a similar one-brand package, but its noise figure here is an estimate and its 12" headroom is 1 dB lower.

## 12. Negative results

- **Horns on a 2 kW-class channel (T904, 8804):** 20.4 dB SPL with a 12 dB pad. Reaching the target needs a 21 dB pad, and then the amplifier is 3 dB short of club level [S]. Rejected.
- **Powersoft Mezzo 604 AD for the horns** (the obvious "small Powersoft"): highest noise of the group, 22.5 dB SPL with a 12 dB pad [S, from a secondary datasheet copy]. It also has a fan. Rejected.
- **Unica 8K8 on the subs:** 63 Vrms into 4 Ω, 3.1 dB short. Rejected.
- **Both 12" on one channel:** costs 0.9–4.7 dB of headroom on every amplifier checked. Kept only for package C.
- **Lowest-gain step (14.2 dB) with a 2 Vrms processor:** hiss is no better (4.9 vs 5.6 dB SPL) and it is 3.6 dB short of club level [S]. The processor's own noise is already below the amplifier's.
- **"Best possible" chain** (4 Vrms balanced processor into an unbuffered NCx500, 11.5 dB gain): −0.6 dB SPL, but 0.3 dB short of club level, and I verified no specific processor for it [E].
- **Crown XTi 6002 as the budget choice:** now about USD 3,089 each, and noisy. Not cheap any more.
- **Could not open:** the Quattrocanali and Mezzo datasheet PDFs (blocked), the miniDSP page, and any multi-channel NCx500 chassis listing. The affected figures are marked.
- **Budget amplifiers without a maker datasheet** (Behringer NX, FP-style clones): not re-examined; report 06 already marked them unverified.

## 13. Caveats

- Nothing is measured. Every hiss figure is a datasheet noise number run through the report 24 formula.
- The 8804's noise is borrowed from the T904. It only matters if someone puts a horn on it.
- Datasheet noise is "typical" and A-weighted. Real units vary by a few dB.
- B&C does not state the test condition for DCX464 sensitivity. If the figures are at 2.83 V rather than 1 W, the 16 Ω version is 1.6–1.9 dB louder and noisier than the 8 Ω one instead of 1.4 dB quieter.
- The Unica 8K8 price differs between two listings of the same retailer (USD 5,208 and 9,350). Get a quote.
- The Buckeye gain steps and the miniDSP noise figure come from retailer and review listings, not maker datasheets.
- Autoformers for a 12 dB pad are not costed in detail (about USD 50–75 each [E]). They must be rated for the mid section from 400 Hz.
- The low-mid and sub limiter values are starting points [E].
- Peak current for a parallel 12" pair assumes a 3.2 Ω minimum impedance [E].

## 14. What to measure

1. Hiss at 1.5 m and 0.3 m ear height from the first top, with the real chain, music muted. A-weighted and in third-octaves at 2–8 kHz.
2. Amplifier output noise at the terminals (dBu), Dante input, to check the −73.8 dBu figure.
3. Peak voltage at the 12" terminals on kick material before the clip light, on the Unica.
4. Mains current of each circuit on a club night (clamp meter, 15-minute maximum).
5. Fan noise at the rack position and whether it is audible in the room with the door closed.
6. Latency of each processor path, then set the delays.

## Sources

- Powersoft Quattrocanali 8804 DSP+D: https://www.powersoft.com/en/products/install-amps/quattrocanali-8804-dspd
- Powersoft T904: https://www.powersoft.com/en/products/touring-amps/t-series/t904 ; T Series datasheet copy: https://heliart.ee/static/custom/File/Tooteinfo/powersoft/powersoft_TSeries_spec_sheet.pdf
- Powersoft Unica datasheet: https://www.audiovision.ro/static/files/ps-unicak8-ds-en.pdf ; product page: https://www.powersoft.com/en/products/install-amps/unica-series/unica-4k8
- Powersoft Mezzo 604 AD: https://www.powersoft.com/en/products/install-amps/mezzo-604-ad ; user guide: https://www.la-bs.com/objetsmultimedia/58294/FR/MEZZO324AD_POWERSOFT_me.pdf
- Linea Research 44M brochure: https://www.pacificav.co.nz/wp-content/uploads/2019/04/44M-Brochure.pdf ; prices: https://stagesupply.co.uk/?p=43436 , https://stagesupply.co.uk/?p=43412
- Dynacord L3600FD: https://products.dynacord.com/na/de/l3600fd ; https://www.musiciansfriend.com/pro-audio/dynacord-l3600fd-dsp-power-amplifier ; https://www.fullcompass.com/prod/537124-dynacord-l3600fd-us-dsp-power-amplifier-2-x-1800w
- Crown XTi 6002: https://www.fullcompass.com/prod/183615-crown-xti-6002-2-channel-power-amplifier-2100w-at-4-ohms
- Hypex NCx500 datasheet R2: https://www.hypex.nl/media/48/42/e3/1723282260/NCX500%20-%20Datasheet%20R2.pdf ; stereo build listing: https://equipboard.com/items/buckeye-amps-hypex-ncx500-2-channel
- Hypex FusionAmp FA252: https://www.hypex.nl/products/amplifier-families/fusion-amplifier-family/fusionamp-fa252 ; https://www.soundimports.eu/en/hypex-fa252.html
- miniDSP Flex Eight: https://www.soundimports.eu/en/minidsp-flex-eight.html
- B&C DCX464 8 Ω: https://www.bcspeakers.com/en/products/coaxial-driver/1-4/8/dcx464-8 ; 16 Ω: https://www.bcspeakers.com/en/products/coaxial-driver/1-4/16/dcx464-16
- B&C FB464 / FB464V2: https://www.bcspeakers.com/en/print/crossovers/0/8/FB464 ; https://bcspeakers.com/en/products/crossovers/0/8/FB464V2 ; https://www.parts-express.com/B-C-FB464-8-2-Way-3-500-Hz-Passive-Crossover-For-DCX464-8-Coaxial-Compression-Driver-294-6061
- Prices: https://www.sweetwater.com/store/detail/Quat8804DSPD--powersoft-quattrocanali-8804-dspd-9600-watt-4-channel-power-amplifier-with-dante ; https://www.economik.com/powersoft/quattrocanali-8804-dsp-plus-d/ ; https://soundpro.com/collections/powersoft-unica ; https://soundpro.com/products/powersoft-t904 ; https://soundpro.com/products/powersoft-mezzo-604-ad
- Taiwan distributor mention: https://www.prosoundweb.com/1-sound-opens-distribution-in-taiwan-with-the-appointment-of-seapower-technology/
