# 36 — Is the ME464 the right horn shape? Loading, crossover, hand-over to the 12-inch pair, and the custom-horn option

Date: 2026-12-10. Author: horn-physics specialist (Claude subagent, Fable 5.2), for the lead engineer. Owner: shhhum.
Scripts, raw outputs and chart data: `scripts/followup5/loading/` (`chart_data.json` for plots).

**Labels.** [DS] = datasheet or manufacturer page (URL given). [C] = computed by the scripts in that folder. [M] = from memory, unverified. [E] = estimate. **Nothing is measured.**

**Scope.** The coverage model (reports 18, 26) only sees the horn's beam. This report covers what that model cannot see: how well each horn size *loads* the driver at the bottom of its band, how low the crossover can safely go, how the horn hands over to the two 12-inch cones, what the ME464 shape actually is, and whether a custom horn is worth it.

## Answer in eight lines

1. **Keep the ME464.** Among horns you can buy, it is the only size that lets the DCX464 cross low enough (about 450–500 Hz) for the coaxial idea to work. The property that does this is its **depth (0.46 m)**, not its mouth size or its coverage angles [C].
2. **Raise the crossover from 400 Hz to about 450–500 Hz.** At 400 Hz, club peaks move the mid diaphragm as far as B&C's own full-power test does (margin +1.6 dB). At 450 Hz the margin is +5.3 dB, at 500 Hz +8.6 dB [C]. The cost to the 12-inch pair is 0.5–0.9 dB of its already thin headroom [C].
3. **A smaller horn forces a higher crossover:** about 630 Hz for an XT1464-size horn and about 710 Hz for an ME90-size horn [C], and in practice 800–1,200 Hz. That breaks the design: a 5–19 dB hole for people lying close, the 12-inch pair beaming to 38–48° horizontally, and 2–3 dB more demand on a cone pair that has +1.4 dB to give [C].
4. **Horn length sets the lowest crossover; mouth area hardly does.** Every horn 0.46 m deep gets to 500 Hz whatever its mouth; every horn 0.26 m deep stops at 630 Hz; 0.60 m deep reaches 400 Hz [C].
5. **No crossover frequency matches the beam shape of horn and cones in both planes.** The side-by-side pair is narrow sideways and wide up-down; the horn is the reverse. But the *total* directivity (how much sound goes forward versus everywhere else) matches within 1 dB from about 530 to 950 Hz for the ME464; it is 1.1 dB apart at 500 Hz and 2–3 dB apart at 400–450 Hz [C].
6. **The ME464 is a classic constant-directivity horn**: a 0.17 m throat section that opens into a narrow vertical slot, then a straight-sided bell at about 82° × 62° [DS drawing, my reading]. Its price is the usual one for this type: it needs equalisation, has some ripple from mouth reflections, and is deep.
7. **A custom horn could gain three things:** horizontal control down to about 400 Hz instead of 590 Hz, about 5–6 dB more excursion margin at a 400 Hz crossover (if 0.55–0.60 m deep), and a true 90° pattern. None of these fixes a problem that the ME464 plus a 450–500 Hz crossover does not already handle.
8. **Verdict: buy the ME464, do not build a custom horn now.** A custom horn costs roughly the same or more [E], cannot be verified without measurement gear, and its main risk (the top octave of the coaxial driver) is exactly what cannot be simulated here.

## 1. Sources and what the datasheets say

| Item | Value | Source |
|---|---|---|
| DCX464 mid section | 111.1 dB, 110 W nominal / 220 W continuous, 0.3–5.5 kHz, recommended crossover 0.3 kHz (12 dB/oct or steeper), 100 mm aluminium coil, 1.9 T, 0.21 mH, minimum impedance 6.4 Ω, HT polymer ring diaphragm | [DS] https://www.bcspeakers.com/en/products/coaxial-driver/1-4/8/dcx464 |
| DCX464 HF section | 111.4 dB, 80 / 160 W, 3.5–18 kHz, recommended crossover 4 kHz, 65 mm coil | [DS] same page |
| DCX464 construction | Two ring diaphragms on one 1.4" (36 mm) exit; a "patented midrange integrator" combines the two paths *inside the driver* (patents EP3644623B1, US11343608B2, US11683636) | [DS] same page |
| DCX464 on ME464 | Mid 109.4 dB, HF 105.8 dB at 2.83 V / 1 m; 575 × 505 × 539 mm with driver; 8.5 kg | [DS] https://marketing.bcspeakers.com/ME464-464-8.pdf |
| ME464 | 1.4" throat, "Constant Directivity", cutoff 0.3 kHz, polyurethane, 575 × 505 × 460 mm, baffle cut-out 538 × 470 mm, 4.8 kg. "The 22-inch wide mouth loads an attached driver to 300 Hz." Coverage 70° × 55° in the PDF, 80° × 60° on the web page ("revised 20/10/20") | [DS] https://marketing.bcspeakers.com/ME464.pdf and https://www.bcspeakers.com/en/products/horn/1-4/0/ME464 |
| FB464 passive crossover | Mid/high split at 3.6 kHz, asymmetric 18 / 12 dB per octave, phase-aligns the two diaphragms, "specifically designed for use in conjunction with the ME464", filament-bulb protection | [DS] https://www.bcspeakers.com/en/products/crossovers/0/8/FB464 |
| 12NW100 | Sd 531 cm², Re 5.1 Ω, Le 1.9 mH, rated range 45–1,500 Hz, overall diameter 319 mm | [DS] https://www.bcspeakers.com/en/products/lf-driver/12/8/12NW100 |
| Response and impedance curves of the DCX464 | Digitised from the two graphs on the DCX464 page (`digitise_dcx464.py`; copies in `source/`) | [DS] graph URLs in the script |

**Not published:** B&C gives no moving mass, force factor (Bl), diaphragm area or excursion limit for the DCX464. I had to fit those from the published curves (section 2). The FB464 page gives no information about the 400 Hz end; it only deals with the 3.6 kHz split.

**Read from the datasheet curves [DS, digitised, ±0.3 dB]:** mid-section response at 2.83 V is 96.8 dB at 300 Hz, 108.3 dB at 400 Hz, 109.3 dB at 500 Hz, 111.8 dB at 800 Hz, 113.6 dB at 1 kHz and 114.9 dB at 1.6 kHz. So the "111 dB" driver is **5–6 dB down at 400 Hz** relative to 1–1.6 kHz and needs that much equalisation. The impedance has its main resonance at 243 Hz (47 Ω) and a ripple with peaks at 447, 666 and 954 Hz; those peaks are the fingerprint of sound reflecting back from the horn mouth.

## 2. The model, its controls, and how well it matches the datasheet

**Jargon, once.**
- *Loading*: a horn makes the air in front of the diaphragm "heavier" to push against, so the diaphragm makes more sound for less movement. Below some frequency the horn stops doing this and the diaphragm moves a lot for little sound.
- *Throat resistance*: the number that measures loading. 1 = ideal; 0.1 = the horn is hardly helping.
- *Excursion*: how far the diaphragm moves. A compression driver's diaphragm has well under a millimetre of room.
- *Flare rate / cutoff*: how quickly the horn's cross-section grows. Slow growth (a long horn) loads to a lower frequency.
- *LR24*: the crossover filter type used in this project (Linkwitz-Riley, 24 dB per octave; the earlier reports call it LR4).

**What I wrote** (`horn1d.py`): a one-dimensional horn model. The horn is cut into 300 thin slices; each is a short tube; chaining them (transfer matrices) from the mouth back to the throat gives what the driver "feels". The mouth is terminated by the radiation load of a piston of the same area. Profiles: exponential, hyperbolic (hypex), conical, tractrix, oblate-spheroid, and a slot-plus-bell shape. The driver is a standard moving-coil model.

**Controls, run before anything else** (`control.py` → `control_out.txt`) [C]:
- The existing aiming control still reproduces `tops/coverage/model.py` to **0.0000 dB**.
- My beamwidth rule equals `model.py`'s to 0.0000° (same Keele constant).
- A uniform tube with a matched end returns the textbook impedance to 1e-15.
- An exponential horn with a 300 Hz cutoff returns the textbook throat resistance (0.417 / 0.661 / 0.800 / 0.879 / 0.927 / 0.968 at 330–1,200 Hz) to three decimals.
- Piston radiation resistance matches the textbook limits.
- My crossover-lobe calculation gives −1.9 to −2.2 dB at 400 Hz and −2.4 to −2.8 dB at 500 Hz for a lying listener at 1.5 m (0.41 m spacing); report 24 has −2.0 and −2.7 dB. Reproduced within 0.3 dB (the exact alignment point of report 24 is not stated).

**Validation against the published ME464 + DCX464 curves** (`fit_validate.py` → `fit_validate_out.txt`) [C vs DS]:

| Frequency | Response, model | Response, datasheet | Impedance, model | Impedance, datasheet |
|---|---|---|---|---|
| 250 Hz | 92.4 dB | 90.0 dB | 49.8 Ω | 42.6 Ω |
| 300 Hz | 98.2 | 96.8 | 12.5 | 12.4 |
| 400 Hz | 103.5 | 108.0 | 7.0 | 8.1 |
| 500 Hz | 109.8 | 109.6 | 8.1 | 9.1 |
| 630 Hz | 110.9 | 110.8 | 7.5 | 9.9 |
| 800 Hz | 112.8 | 111.9 | 9.8 | 9.2 |
| 1 kHz | 112.7 | 113.6 | 13.2 | 9.8 |
| 1.6 kHz | 113.0 | 115.0 | 9.7 | 9.6 |
| 2 kHz | 112.9 | 114.1 | 10.7 | 11.6 |

- Response: 1.7 dB rms error over 300 Hz–2 kHz, worst 4.5 dB (at 400 Hz, where the model is low). Impedance: 1.3 dB rms (16 %), worst 3.1 dB.
- Mouth-reflection peaks: model 487 / 740 / 1,016 Hz, datasheet 447 / 666 / 954 Hz. Right pattern, 7–11 % too high in frequency.
- **How far to trust it:** good enough to compare horn sizes and to rank crossover frequencies. Not good enough for absolute excursion in millimetres: the force factor is not pinned down by the curves (fits range from 12 to 18.5 T·m), which is about ±3 dB on absolute excursion. That is why the crossover criterion below is a *ratio* against B&C's own power rating; the ratio moved the answer by at most one step (50–70 Hz) across that range [C].

**Negative results from the validation (kept on record):**
- **The profile I read off the B&C drawing fits worse than a smooth curve.** Slot-plus-straight-bell: 3.7 dB rms on impedance, 3.5 dB on response. A smooth hypex profile (T = 2, between exponential and conical) of the same throat, aperture and depth: 1.3 and 1.7 dB. Mechanism: a 1-D model treats the slot-to-bell junction as an abrupt change and exaggerates the reflection there; in the real horn the wave spreads sideways out of the slot. A plain exponential (3.2 / 2.3 dB) and a cone (3.1 / 4.4 dB) also fit worse. I used the best-fitting profile as "the ME464" from here on.
- **A baffled mouth over-predicts the bottom end.** With the mouth treated as set in a large wall, the model was 5–9 dB too loud below 350 Hz. Treating the horn as free-standing (as a datasheet measurement would be) fixed this. All tables below use the free-standing case; the baffled case is given where it matters.
- **Above 2 kHz the model is not used.** It has no phase plug detail and no directivity physics.

A cross-check on "cutoff 300 Hz": a plain exponential horn with the ME464's throat, aperture and depth has a flare cutoff of 327 Hz [C]. B&C's 300 Hz figure is consistent with the horn's overall area growth.

## 3. Low-frequency loading by horn size

Four sizes, same driver, same profile family (`loading.py` → `loading_out.txt`) [C]. "ME464" uses the real aperture (538 × 470 mm), not the outer flange.

| Horn | Mouth, depth | Throat resistance at 400 / 500 / 630 / 800 Hz (1 = ideal) | Sensitivity at 400 / 500 / 630 / 800 / 1k Hz (dB, 2.83 V, 1 m) |
|---|---|---|---|
| ME464 | 0.253 m², 0.46 m | 0.29 / 0.53 / 0.41 / 0.74 | 108.9 / 111.4 / 111.8 / 113.6 / 113.7 |
| XT1464-size | 0.114 m², 0.26 m | 0.04 / 0.12 / 0.30 / 0.66 | 100.8 / 105.4 / 108.4 / 111.5 / 112.1 |
| ME90-size | 0.073 m², 0.14 m | 0.01 / 0.02 / 0.05 / 0.09 | 92.5 / 98.1 / 101.9 / 104.3 / 107.5 |
| Biggest that fits, 0.70 × 0.56 m, 0.46 m deep | 0.392 m², 0.46 m | 0.15 / 0.55 / 0.35 / 0.78 | 108.9 / 112.3 / 111.8 / 113.8 / 113.7 |
| Biggest that fits, 0.60 m deep | 0.392 m², 0.60 m | 0.48 / 0.39 / 0.69 / 0.79 | 111.4 / 111.5 / 113.2 / 113.7 / 114.1 |

Reading it: at 400 Hz the ME90-size horn gives 16 dB less than the ME464 and the XT1464-size 8 dB less. The driver would have to be driven 6–40 times harder in power to make the same sound, and its diaphragm would move several times further.

### The crossover criterion

- **Demand:** the per-top club requirement of report 23 (2-point layout): peak level at 1 m on axis of 124.3 / 124.7 / 122.7 / 119.9 dB in the 500 Hz / 1 k / 2 k / 4 k octaves, with a 15 dB crest factor (average 15 dB below peaks). This already contains the 1.5–5 m distances and the 103 dBA target.
- **Signal:** noise with that spectrum, through an LR24 high-pass at the crossover and equalised flat. So a horn that sags at the bottom is charged for the equalisation boost it needs.
- **Limit:** B&C rate the mid section at 110 W (AES) with a 0.3 kHz crossover [DS]. I ran that test in the model on the ME464: pink noise 300 Hz–3 kHz, 26.5 V rms, 6 dB crest [M for the AES test conditions]. The diaphragm moves **0.29 mm rms, 0.58 mm peak** [C; absolute value ±3 dB]. I take that peak as "what B&C say the driver survives".
- **Margin** = how far the club-peak excursion stays below that. 0 dB means club peaks push the diaphragm as far as the full-power rating test. I call a crossover "safe" at **≥ 6 dB**, to cover the model error and because distortion rises well before the limit.

| Horn | Margin at crossover 400 / 450 / 500 / 630 / 800 / 1,000 Hz (dB) | Lowest crossover, 0 dB margin | **Lowest safe crossover (≥ 6 dB)** | Peak volts at that crossover | Thermal margin |
|---|---|---|---|---|---|
| ME464 | +1.6 / +5.3 / +8.6 / +15.5 / +21.3 / +25.4 | 400 Hz | **500 Hz** (450 Hz if the box face acts as a baffle) | 15 V | +22 dB |
| XT1464-size | −5.8 / −2.2 / +1.1 / +8.5 / +15.9 / +22.1 | 500 Hz | **630 Hz** (560 Hz baffled) | 15 V | +22 dB |
| ME90-size | −9.8 / −6.5 / −3.4 / +3.7 / +10.9 / +17.1 | 560 Hz | **710 Hz** | 22 V [E, between rows] | +19 dB |
| Biggest, 0.46 m deep | +2.0 / +5.6 / +8.8 / +15.7 / +21.5 / +25.6 | 400 Hz | **500 Hz** | 15 V | +23 dB |
| Biggest, 0.60 m deep | +7.3 / +10.7 / +13.7 / +19.3 / +23.4 / +26.5 | 350 Hz | **400 Hz** | 16 V | +22 dB |

- **Heat is never the limit.** Average power into the mid section at club level is about 1 W against a 110 W rating (+20 dB or more). Movement at the bottom of the band is the limit, and with it distortion.
- **The earlier design's 400 Hz crossover is on the edge**, not wrong: +1.6 dB (free-standing) to +3.0 dB (baffled). Report 24 already flagged "DCX464 distortion at 400–600 Hz" as something to measure; this is the number behind that worry.

### What sets the lowest crossover: length, not mouth

Sweep of depth against mouth area, same profile family. Each cell: throat resistance at 500 Hz / sensitivity at 500 Hz / lowest safe crossover [C].

| Mouth area ↓, depth → | 0.14 m | 0.26 m | 0.36 m | 0.46 m | 0.60 m |
|---|---|---|---|---|---|
| 0.073 m² (ME90 mouth) | 0.02 / 98.6 / 710 | 0.26 / 106.3 / 630 | 0.35 / 107.2 / 560 | 0.48 / 107.0 / 500 | 0.70 / 107.7 / 400 |
| 0.114 m² (XT1464 mouth) | 0.02 / 98.4 / 710 | 0.12 / 105.4 / 630 | 0.40 / 108.3 / 560 | 0.51 / 108.4 / 500 | 0.70 / 108.9 / 400 |
| 0.253 m² (ME464 mouth) | 0.01 / 97.5 / 710 | 0.03 / 103.2 / 630 | 0.22 / 109.4 / 560 | 0.53 / 111.5 / 500 | 0.49 / 111.2 / 400 |
| 0.392 m² (biggest) | 0.00 / 96.3 / 710 | 0.01 / 101.7 / 630 | 0.11 / 108.9 / 560 | 0.55 / 112.8 / 500 | 0.39 / 112.1 / 400 |

- **The lowest safe crossover depends only on depth** in this model: 710 → 630 → 560 → 500 → 400 Hz as the horn goes from 0.14 to 0.60 m.
- **A bigger mouth on a short horn makes loading worse**, not better (0.26 m deep: 0.26 with the small mouth, 0.01 with the biggest), because the horn then opens too fast.
- What the bigger mouth buys is sensitivity on a deep horn (107 → 113 dB at 500 Hz on a 0.46 m horn; part of that is simply a narrower beam) and pattern control to a lower frequency (section 4).
- **Negative result:** "a bigger mouth lets you cross lower" is not supported. The 0.70 × 0.56 m mouth at the ME464's depth gives the same 500 Hz.

### Profile at fixed size (biggest mouth, 0.60 m deep) [C]

| Profile | Throat resistance at 400 / 500 Hz | Sensitivity at 400 / 500 / 1k Hz | Margin at 400 Hz crossover | Note |
|---|---|---|---|---|
| Hypex T = 0.6 | 1.32 / 0.69 | 110.9 / 112.0 / 114.4 | +7.2 dB | best loading; beams like any exponential-type horn |
| Exponential | 0.93 / 0.57 | 111.4 / 111.8 / 114.4 | +7.2 | same |
| Hypex T = 2 (ME464-like growth) | 0.48 / 0.39 | 111.4 / 111.5 / 114.1 | +7.3 | |
| Oblate spheroid | 0.06 / 0.09 | 106.0 / 108.1 / 112.7 | +4.1 | 5 dB less output at 400 Hz |
| Conical | 0.06 / 0.08 | 105.4 / 107.7 / 111.8 | +3.3 | 6 dB less output at 400 Hz |
| Round tractrix | 0.50 / 1.06 | 109.9 / 111.2 / 116.7 | +7.1 | **does not fit:** a tractrix this deep ends at a 0.51 m round mouth; at 0.46 m deep, 0.43 m. Rising response = narrowing beam |

Straight-walled shapes (conical, oblate spheroid) hold their pattern best but load the driver worst at the bottom; curved shapes (exponential, tractrix) load best but beam. The ME464's two-stage shape is the standard compromise (section 5).

## 4. Hand-over to the two 12-inch cones

Layout from reports 23/24: two 12NW100 side by side in the 0.70 m wide box, centres about 0.335 m apart, mounted high so their centre is 0.41 m below the horn centre. (`handover.py` → `handover_out.txt`.)

### Beamwidth of each source [C]

"Beamwidth" = the angle over which level stays within 6 dB of on-axis. 180° = no control.

| Frequency | 12-inch pair, horizontal | 12-inch pair, vertical | ME464 H / V (digitised B&C map) | XT1464-size H / V | ME90-size H / V | Custom 90 × 50, 0.70 × 0.56 m mouth H / V |
|---|---|---|---|---|---|---|
| 400 Hz | 109° | 180° | 180 / 180 | 166 / 180 | 180 / 180 | 90 / 113 |
| 500 Hz | 82° | 180° | 124 / 129 | 133 / 169 | 180 / 180 | 90 / 90 |
| 630 Hz | 62° | 180° | 91 / 96 | 106 / 134 | 149 / 149 | 90 / 72 |
| 800 Hz | 48° | 180° | 86 / 77 | 83 / 105 | 117 / 117 | 90 / 56 |
| 1 kHz | 38° | 137° | 97 / 66 | 67 / 84 | 94 / 94 | 90 / 50 |
| 1.25 kHz | 30° | 96° | 87 / 87 | 60 / 67 | 80 / 75 | 90 / 50 |

Limits: the cones are modelled as flat pistons in a large wall, the box is only 0.70 m wide, and the small-horn columns come from the mouth-size rule (Keele), not from data. The ME464 column inherits the ±3° and bell-shape assumption of report 26.

- **Side by side, the pair is a short horizontal line:** it narrows sideways early (82° at 500 Hz, 48° at 800 Hz, 38° at 1 kHz) and stays wide vertically until about 900 Hz.
- **The horn does the opposite** just above its control limit: roughly square, 124° × 129° at 500 Hz.
- **So no crossover frequency matches both planes.** At 500 Hz the ME464 is 43° wider than the pair horizontally and 51° narrower vertically. Stacking the two cones instead only swaps the planes (and two 12-inch do not fit one above the other in the 0.42 m box).

### Total directivity is what can be matched [C]

Directivity index (DI) = how many dB louder the source is on axis than the same sound power spread evenly. If horn and cones have the same DI at the crossover, the total sound in the room has no step there, even though the beam shapes differ.

| Frequency | 12-inch pair | ME464 | XT1464-size | ME90-size | Custom 90 × 50 |
|---|---|---|---|---|---|
| 400 Hz | 5.2 dB | 3.0 | 3.4 | 3.0 | 7.0 |
| 500 Hz | 6.4 | 5.3 | 4.4 | 3.0 | 7.8 |
| 630 Hz | 7.6 | 7.5 | 5.8 | 4.2 | 8.7 |
| 800 Hz | 8.7 | 8.5 | 7.5 | 5.9 | 9.6 |
| 1 kHz | 10.1 | 8.7 | 9.2 | 7.5 | 10.2 |
| 1.25 kHz | 12.0 | 8.0 | 10.5 | 8.9 | 10.2 |

- **ME464:** DI within 1 dB of the pair from about **530 to 950 Hz**; 1.1 dB apart at 500 Hz, 2.9 dB at 450 Hz, 2.2 dB at 400 Hz. Best match 630–800 Hz. (The 400–500 Hz horn values rest on interpolating between "no pattern at all" at 400 Hz and 124° × 129° at 500 Hz in the digitised map, so they are soft.)
- **XT1464-size:** within 1 dB only at about 870–1,110 Hz. **ME90-size:** never within 1 dB (2.6–3.4 dB less directional than the pair everywhere from 500 Hz to 1.2 kHz).
- **Custom 90 × 50 with a 0.70 m mouth:** horizontal beamwidth matches the pair at about 460 Hz; DI is 1.3–1.8 dB *higher* than the pair at 400–500 Hz.
- On directivity alone the ME464 would like 550–800 Hz. The vertical lobe (next) pulls the other way.

### Vertical lobe at the crossover [C]

Around the crossover both sources play. Their sound adds fully only where the two path lengths are matched; elsewhere it partly cancels. Sources are time-aligned for a seated listener 3 m away. Values are the level at the crossover frequency relative to a perfect sum. Listeners sit 2–44° below the horn.

Horn 0.41 m above the cone centres (ME464):

| Crossover | Lying, 1.5 m | Seated, 1.5 m | Standing, 1.5 m | Standing, 3 m | Standing, 5 m | Cancellation angle inside the 2–44° listener range? |
|---|---|---|---|---|---|---|
| 400 Hz | −1.9 dB | −0.3 | −0.7 | −0.5 | −0.5 | no |
| 450 Hz | −2.5 | −0.4 | −0.9 | −0.7 | −0.6 | no |
| 500 Hz | −3.2 | −0.5 | −1.1 | −0.8 | −0.7 | no |
| 630 Hz | −5.5 | −0.8 | −1.8 | −1.3 | −1.2 | no (nearest is 68° down) |
| 800 Hz | −10.9 | −1.2 | −3.0 | −2.2 | −2.0 | no (52° down) |
| 1 kHz | **−30** | −2.0 | −5.0 | −3.7 | −3.2 | **yes, 43° down = lying at 1.5 m** |
| 1.2 kHz | −9.2 | −3.0 | −8.2 | −5.8 | −5.0 | **yes, 38° down** |

Small horn directly above the cones (0.31 m):

| Crossover | Lying, 1.5 m | Seated, 1.5 m | Standing, 1.5 m | Standing, 5 m | Cancellation angle inside the listener range? |
|---|---|---|---|---|---|
| 630 Hz | −2.8 dB | −0.5 | −0.8 | −0.7 | no |
| 800 Hz | −5.0 | −0.8 | −1.4 | −1.2 | no (72° down) |
| 1 kHz | −9.1 | −1.3 | −2.3 | −1.9 | no (55° down) |
| 1.2 kHz | **−18.9** | −1.9 | −3.4 | −2.8 | just outside (46° down) |

A 0.56 m tall custom horn puts the centres 0.44 m apart: −2.2 / −2.9 / −3.7 dB for the lying listener at 400 / 450 / 500 Hz, slightly worse than the ME464.

- **Every step up in crossover frequency deepens the hole for people lying close.** With the ME464 it is 2–3 dB at 400–500 Hz (acceptable), 5.5 dB at 630 Hz, 11 dB at 800 Hz.
- A small horn sits closer to the cones, which helps, but it has to cross higher, which hurts more: 5–19 dB at 800–1,200 Hz.

### What an 800–1,200 Hz crossover does to the whole design [C unless marked]

| Crossover | One cone's size in wavelengths (ka) | Pair beamwidth H / V | Extra output asked of the pair | What is left of the pair's +1.4 dB margin (report 23) |
|---|---|---|---|---|
| 400 Hz | 0.95 | 109° / 180° | 0 | +1.4 dB |
| 450 Hz | 1.07 | 93° / 180° | +0.5 dB | +0.9 |
| 500 Hz | 1.19 | 82° / 180° | +0.9 | +0.5 |
| 630 Hz | 1.50 | 62° / 180° | +1.6 | −0.2 |
| 800 Hz | 1.91 | 48° / 180° | +2.2 | −0.8 |
| 1 kHz | 2.38 | 38° / 137° | +2.6 | −1.2 |
| 1.2 kHz | 2.86 | 32° / 102° | +3.0 | −1.6 |

(The margin column assumes the pair is equally sensitive across the added band. Its on-axis gain from beaming helps a little; its voice-coil inductance, with a corner at 427 Hz [C from DS], hurts a little.)

- **Coverage:** the room wants about 90° horizontally (Addendum 4). At 800 Hz–1 kHz the cone pair covers 38–48°. The upper midrange (voices) would be beamed down the room diagonal and missing at the sides.
- **Headroom:** the 12-inch pair was the weakest link already (+1.4 dB, realistically 0 ± 3 dB). Handing it another octave turns the margin negative.
- **Heat:** more of the programme goes through the two voice coils that already run hottest, so their power compression (the 1–1.5 dB [M] of report 24) grows. Not computed.
- **Cone behaviour:** B&C rate the 12NW100 to 1,500 Hz [DS]. A 1–1.2 kHz crossover leaves less than half an octave before the cone stops behaving as a piston [E]; the kick drum's cone movement also modulates more of the midrange (report 24: sidebands −27 dB for a woofer carrying vocals, −37 dB with the coax at 400 Hz).
- **Coherence, the reason for choosing the coax, is lost:** report 25 gave −2 dB for the coax at 400 Hz against −10 to −17 dB for a 2-way at 1 kHz for the lying listener; this report's independent numbers agree (−1.9 vs −9 to −30 dB).
- **Net:** with a small horn, the top stops being "a coaxial 3-way" and becomes the 2-way with two woofers that reports 23–25 already rejected for coherence, with a much more expensive driver.

### Putting loading and hand-over together for the ME464

| Crossover | Excursion margin, mid diaphragm | 12-inch pair margin left | Lying listener at 1.5 m | DI step, horn minus pair |
|---|---|---|---|---|
| 400 Hz (current) | +1.6 dB (+3.0 baffled) | +1.4 dB | −1.9 dB | −2.2 dB |
| **450 Hz** | **+5.3 (+6.6)** | **+0.9** | **−2.5** | −2.9 |
| **500 Hz** | **+8.6 (+9.8)** | **+0.5** | **−3.2** | −1.1 |
| 560–630 Hz | +12 to +15.5 | +0.1 to −0.2 | −4.3 to −5.5 | −0.5 to −0.1 |

**Recommendation: design for 450–500 Hz, start the prototype at 500 Hz and try 450 Hz.** Going from 400 to 500 Hz buys 7 dB of excursion margin for the expensive driver and a better directivity match (the horn has some pattern at 500 Hz and essentially none at 400–450 Hz), and costs 0.9 dB on the cone pair and 1.3 dB for the closest lying listeners. Above about 550 Hz the costs grow faster than the gains. The final choice between 450 and 500 Hz should come from a distortion measurement on the first top (already on the measurement list in Addendum 4).

## 5. What the ME464 shape is, and what else exists

### The ME464 [DS drawing https://bcspeakers.com/uploads/products/dataSheetDrawings/2020_10_26_15_42_09_507_ME464_drawing.png; dimensions are my reading, ±10 mm]

- **Throat section, about 0.17 m long.** Starts as the 36 mm round entry. It stays narrow sideways (about 40–50 mm) while opening vertically to about 155 mm. It ends as a tall, narrow vertical slot. Area grows from 10 cm² to about 70 cm².
- **Bell, the remaining 0.29 m.** Four nearly straight walls from the slot to the 538 × 470 mm aperture, at about 82° included angle horizontally and 62° vertically, with a slight outward curve near the mouth and large rounded corners.
- This is the classic **constant-directivity (CD) horn** recipe (the family that began with Keele's and Henricksen/Ureda's designs around 1975–1980 [M]): a slow-opening throat for loading, a narrow slot that sets the wide plane's angle by diffraction, then straight walls that hold the angle.
- B&C call it "Constant Directivity" and give no profile name [DS]. A forum post (unverified, not read in full) says B&C's driver reference data mention an exponential horn with a 320 Hz cutoff: https://www.diyaudio.com/community/threads/b-c-dcx464.335600/ — my 327 Hz equal-size exponential figure is consistent with that.
- **Is there a "long adapter for the coaxial's two paths"?** No. The two diaphragms are combined inside the driver by B&C's patented integrator and leave through one 36 mm exit [DS]. The horn sees a single source. The ME464's long neck is there for low-frequency loading.

**What the datasheet shows about its behaviour:**
- **Coverage:** horizontal −12 dB contour at ±56–69° from 1 to 8 kHz and vertical at ±46–52° (report 26 digitisation). That is about 80–95° × 65–75° at −6 dB by report 26's convention — nearer the "80 × 60" label than "70 × 55".
- **Control limits:** by the mouth-size rule, horizontal holds to about 590 Hz and vertical to about 900 Hz [C]. Below that the pattern widens smoothly; by 400 Hz there is none.
- **Top octave narrows:** 59° vertical at 10 kHz, 46° at 16 kHz (report 26). The 36 mm exit is two wavelengths wide at 19 kHz; no horn on a 1.4-inch exit fully escapes this.
- **Mouth reflections:** the impedance ripple (±1–2 Ω, peaks at 447 / 666 / 954 Hz) [DS] shows sound bouncing back from the mouth. Mild; visible as about ±1 dB wiggles in the 400–1,000 Hz response.
- **Equalisation:** the mid section rises from 108 dB at 400 Hz to 115 dB at 1.6 kHz and falls to 106 dB at 4 kHz [DS]. A CD horn spreads the driver's falling power response evenly, so it always needs EQ. The project already has DSP on every channel.
- **Depth:** 0.46 m, 0.54 m with the driver [DS]. It fits the 0.72 m deep box with about 0.14 m to spare [C].

### The alternatives, in plain words

| Type | What it is | Strength | Weakness for this room |
|---|---|---|---|
| Exponential, tractrix, JMLC (round or square) | Smoothly curved walls, no slot | Best loading for its length; smooth response; little mouth reflection | **Beams:** the pattern narrows steadily with frequency (a 0.5 m round horn is under 30° in the top octaves [E]). People off axis lose treble. A tractrix deep enough for 400 Hz has only a 0.43–0.51 m mouth in this box [C] |
| Radial / sectoral | Curved in one plane, straight in the other | Constant angle horizontally | Vertical still beams; largely replaced by CD horns |
| Biradial / CD with slot (ME464, XT1464, ME90) | Throat section + slot + straight bell | Constant coverage in both planes over many octaves; loads low if the throat section is long | Needs EQ; some mouth and slot reflections; slot diffraction is blamed by some listeners for a harder sound at high level [M] |
| Oblate-spheroid waveguide (Geddes type) | One smooth curve from throat to a straight cone, no slot | Smoothest response and pattern; least "horn sound" | **Poor loading at the bottom:** 5 dB less output at 400 Hz than an exponential of the same size [C]. Normally crossed at 800 Hz or higher, which this design cannot afford (section 4) |
| Multicell | A bundle of small exponential horns | Historic way to spread an exponential horn's beam | Lobing between cells at high frequency; large; nothing current to buy for a 1.4-inch coax |
| Multiple-entry / "synergy" horn | Cones feed the same horn through holes in its walls | Removes the hand-over problem completely | Covered in report 21: research option only (hardest build, entry notches at 1.66–1.96 kHz, could not be simulated with a compression driver) |

**So is the ME464's shape "right"?** For a driver that must work from about 450 Hz to 18 kHz into a mixed lying/seated/standing audience from 1.5 m, the requirement list is: load to below 500 Hz, hold a wide constant pattern, fit 0.70 × 0.58 × 0.72 m. A long-throat CD horn is the type that meets all three. Curved horns fail on coverage; waveguides and short CD horns fail on loading.

## 6. A custom horn

**What it could be:** plywood (flat walls) or CNC/printed (curved), mouth up to about 0.66 × 0.52 m inside the 0.70 × 0.58 m box face, depth up to about 0.55–0.60 m (0.60 m plus the 78 mm driver uses the whole internal depth of the 0.72 m box, with no clearance [C]).

**What it could gain over the ME464:**

| Gain | ME464 | Custom, 0.70 × 0.56 m mouth, 90° × 50° | Worth |
|---|---|---|---|
| Horizontal control down to | about 590 Hz | about 400 Hz [C, mouth-size rule] | Makes the horizontal beam match the cone pair at about 460 Hz [C]. Real but small: the coverage model is barely sensitive below 1 kHz |
| Nominal horizontal angle | 70° (PDF) / 80° (web) / about 85–95° read from the map | 90° | Addendum 4 priced 70° instead of 90° at +0.2 dB unevenness and +0.9 dB demand. If the map reading is right, the ME464 is already close to 90° |
| Excursion margin at a 400 Hz crossover | +1.6 dB | +7.3 dB **if 0.60 m deep**; +2.0 dB at the same 0.46 m depth [C] | Only depth helps. It would allow 400 Hz instead of 450–500 Hz, worth 0.5–0.9 dB on the cones and 0.6–1.3 dB for the closest lying listeners |
| Vertical pattern aimed down (asymmetric horn) | symmetric, fixed 10° tilt (reports 26/30) | more level to close lying listeners, less to the ceiling | Only works above about 900 Hz (mouth height limit). The 10° tilt already captured 1.5–2.3 dB (report 30). An asymmetric bell might add 1–2 dB close in [E], the same size as that model's ±2 dB uncertainty |
| Vertical spacing to the cones | 0.41 m | 0.44 m (taller mouth) | Slightly worse (−2.2 vs −1.9 dB at 400 Hz) |
| Cones in the horn walls (synergy) | — | — | See report 21; not redone here |

**What it costs [E, no quotes obtained]:**
- Flat-wall plywood bell plus a printed or CNC-machined throat section: roughly USD 150–400 in materials and outside services, plus 2–4 days of work per prototype, and realistically two or three prototypes.
- A one-piece curved horn of this size, CNC-milled or large-format printed and finished: roughly USD 800–2,000 each from a shop.
- The ME464 is about USD 780 [DS, Parts Express, via report 20]. So a custom horn saves little or nothing.

**What it risks without measurement gear:**
1. **The top octaves.** Above about 5 kHz the pattern and the response depend on the first few centimetres at the throat and on the slot. That is where the DCX464's HF section works, where B&C's FB464 crossover and curves assume the ME464 [DS], and where this report's model says nothing. A flat-walled horn straight off a 36 mm exit beams at high frequency [M]; getting the slot right is trial and error with a microphone.
2. **No published data to fall back on.** With the ME464 there is a datasheet response, impedance and directivity map, and report 26's aiming study is built on them. A custom horn starts from zero.
3. **Resonant walls.** Plywood panels 0.5 m across ring in the midrange unless braced and damped; the ME464 is moulded polyurethane with ribs, described by B&C as "non-resonant" [DS].
4. **The verdict cannot be checked.** The gains above are 0.5–2 dB, in a study whose own uncertainty is ±2–3 dB. Without polar measurements there is no way to know whether a custom horn delivered them.

**Verdict: buy the ME464.** The numbers that drive it:
- It reaches a safe 450–500 Hz crossover; the two cheaper catalogue sizes reach 630 and 710 Hz at best [C] and then fail on lobing (−5 to −19 dB for close lying listeners), cone beaming (38–48°) and cone headroom (−0.8 to −1.6 dB).
- A custom horn's best case is +5–6 dB of diaphragm margin at 400 Hz and horizontal control an extra half octave down; moving the ME464's crossover to 500 Hz gets +7 dB of margin for a 0.9 dB cost and no risk.
- A custom horn costs about the same and removes the only measured data in the mid/high band.

**If a custom horn is ever wanted**, the sensible order is: build the tops with the ME464, buy measurement gear, measure, and only then consider a deeper (0.55–0.60 m) 90° × 50° horn or the multiple-entry horn of report 21 as a second-generation project with the ME464 as the reference to beat.

## 7. Changes this implies for the current design

1. **Crossover low-mid to mid: 450–500 Hz LR24 instead of 400 Hz.** Prototype at 500 Hz, try 450 Hz, pick by measured distortion.
2. **Keep the cones mounted high** (0.41 m centre spacing). At 500 Hz every extra 0.08 m costs the closest lying listeners about 1 dB (report 24's 0.49 m case).
3. **Mid-section limiter:** club peaks need about 15–17 V peak at the driver for a 450–500 Hz crossover [C], before any pad. That is consistent with report 23's 22 V.
4. **EQ:** expect about 5–6 dB of boost at the bottom of the mid band relative to 1–1.6 kHz [DS]. Do not add boost below the crossover.
5. **Nothing changes** in the horn choice, the 10° tilt, the box sizes or the amplifiers.

## 8. Limits of this report

- Nothing is measured. The driver's internal parameters are fitted to two published curves and are not unique.
- The 1-D model is 4.5 dB low at 400 Hz against the datasheet, so the ME464's real margin at 400 Hz is probably a little better than stated; the ranking of horns does not depend on it.
- The excursion limit is "whatever B&C's rated-power test produces in my model", with AES test conditions taken from memory [M]. B&C publish no excursion limit.
- "XT1464-size" and "ME90-size" are horns of those outer dimensions with the ME464's profile family, not models of the real products, and they are driven by the DCX464, not by the drivers they are sold for.
- Cone beamwidths assume pistons in a large wall. Small-horn beamwidths come from the mouth-size rule.
- The club requirement is report 23's, with its assumed spectrum and 15 dB crest factor. At 12 dB crest every excursion margin improves by 3 dB.
- Prices for custom work are estimates; availability in Taiwan was not checked.

## 9. Files

All in `scripts/followup5/loading/`:

| File | What it is |
|---|---|
| `horn1d.py` | The 1-D horn and driver model |
| `control.py`, `control_out.txt` | Controls (existing coverage model reproduced; textbook cases) |
| `digitise_dcx464.py`, `digitise_out.txt`, `dcx464_me464_digitised.json`, `source/` | Datasheet curves, digitised, with the source images |
| `fit_validate.py`, `fit_validate_out.txt`, `fit_results.json` | Driver fit and validation against the datasheet |
| `loading.py`, `loading_out.txt`, `loading_results.json` | Loading, excursion, lowest crossover, sweeps |
| `handover.py`, `handover_out.txt`, `handover_results.json` | Beamwidths, directivity index, crossover lobe, cone-pair demand |
| `make_chart_data.py`, `chart_data.json` | Plot-ready series with units and notes |

Run order: `control.py`, `digitise_dcx464.py` (needs pillow), `fit_validate.py`, `loading.py`, `handover.py`, `make_chart_data.py`.
