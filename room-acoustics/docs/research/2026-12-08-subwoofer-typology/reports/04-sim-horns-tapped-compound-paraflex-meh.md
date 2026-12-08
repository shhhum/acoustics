# Horn designer report: tapped, compound, Paraflex and MEH subwoofers (00 Simulator)

**Workspace:** "Sound room subs - tapped compound paraflex MEH", https://simulator.00aud.io/app/workspaces/cmxee9wuv000ljv065whsu9lh, final **revision 13**. It is a draft that expires 2026-12-15 unless the owner keeps it. It holds 5 enclosures.
- Final curves come from runs `cmxeel5mq0013k006crnthzx1` (the two tapped horns), `cmxeelcxq0001l206a7actrjh` (compound and Paraflex) and `cmxeelewz0003l2069cblyhr0` (MEH), at 150 points per decade.
- The high-pass check is run `cmxeem4ev0001js06ek4syzxs`.

**Simulator conditions:** half space, 1 m, 100 W nominal. 100 W nominal means 20 V into the 4 Ω rating; I checked this from current × voltage in the output. The default 0.1 Ω series resistance is included.
- **Sensitivity** is the mean SPL from 35 to 90 Hz at 100 W, minus 20 dB. That gives 1 W nominal (2.0 V). For a 2.83 V figure, add 3.0 dB.
- **The simulator's own "sensitivity" value is not usable.** It stays the same for a driver whatever the box (97.04 dB for every 21DS115 design), so I did not use it.
- **Its F3 is unreliable for the compound horn.** It reports 57.7 Hz, which is wrong. For that design I quote the response relative to the 35–90 Hz mean instead.
- **Max SPL** is the simulator's limit curve under its default thermal rule: real input power at 100% of the rating, which is 1700 W for the 21DS115. Treat it as optimistic on heat; the coil-heating rule would give lower numbers.

## Results (all numbers from the simulation runs)

| | TH-1 tapped | TH-2 tapped | CH compound | PF Paraflex PH2 | MEH |
|---|---|---|---|---|---|
| Driver | 21DS115-4 | 21SW152-4 | 21DS115-4 | 21DS115-4 | 2× 21DS115-4 |
| Net volume (my geometry calculation) | 507 L | 507 L | 1009 L | 458 L | about 1046 L |
| Path length | 3.3 m | 3.3 m | front 1.0 m, rear 3.6 m | main 2.4 m, auxiliary 1.2 m | 3.0 m |
| F3 / F10 | 28.7 / 26.2 Hz | 28.9 / 26.0 Hz | −1 dB at 28 Hz; F10 25.3 Hz | 28.2 / 25.6 Hz | 32.9 / 25.7 Hz |
| Sensitivity, 1 W, 35–90 Hz | 100.5 dB | 98.7 dB | 103.0 dB | 99.2 dB | 102.8 dB per watt of total input (2 drivers) |
| Ripple, 35–90 Hz | −3.3 / +3.9 dB | −2.8 / +3.8 dB | −3.3 / +5.4 dB | −2.8 / +3.4 dB | −2.7 / +4.2 dB |
| Top of the band | −6 dB at 120 Hz | −6 dB at 120 Hz | +7.5 dB peak at 105 Hz | notch at about 115 Hz | −6 dB at 212 Hz |
| Lowest Max SPL, 30–100 Hz | 129.2 dB at 40 Hz (Xmax) | 129.5 dB at 40 Hz (Xmax) | 131.5 dB at 37 Hz (Xmax) | 128.3 dB at 40 Hz (Xmax) | 134.7 dB at 30 Hz (Xmax) |
| Max SPL at 25 Hz | 116.8 dB | 117.1 dB | 125.0 dB | 118.0 dB | 125.7 dB |
| Power to reach Xmax at 20 Hz | 379 W | 513 W | 378 W | 376 W | 590 W per driver |
| Group delay at 30 / 40 / 60 Hz | 72 / 7.5 / 9.2 ms | 58 / 9.2 / 7.3 ms | 46 / 8.0 / 9.4 ms | 71 / 7.4 / 7.3 ms | 29 / 13 / 9.5 ms |
| Lowest impedance, 20–200 Hz | 2.28 Ω at 171 Hz | 3.47 Ω at 200 Hz | 2.37 Ω at 28 Hz | 2.28 Ω at 163 Hz | 2.31 Ω at 35 Hz |

What sets the limits:
- **Xmax limits all the designs from about 35 to 50 Hz and below 28 Hz.** The thermal limit takes over only at the tuning (about 30 Hz) and above about 60 Hz. Port velocity does not apply to these designs.
- **Below the band:**
  - Without a filter, the tapped horn's cone reaches 41.6 mm at 1 kW nominal.
  - With a **25 Hz 4th-order Butterworth high-pass**, peak travel at 1 kW drops to 14.0 mm (tapped), 12.7 mm (compound) and 13.5 mm (Paraflex). Xmax is 15 mm.
  - That filter moves the tapped horn's F3/F10 to 29.2/26.9 Hz.
  - My recommendation is a 24–26 Hz high-pass of 4th order or steeper.
- The simulator raised no warnings and no port issues.

**Group delay:**
- The 30 Hz group delay of the tapped horn and Paraflex (about 70 ms, roughly 2 cycles) is a resonance peak, not a flat delay.
- The high-pass adds more. My analytic estimate is about 17 ms or more for a 25 Hz 4th-order Butterworth.

## Folding

I tested folding on the tapped horn only.
- **No fold placed the driver correctly.** The tool folded the 3.3 m path into 600×888×1200 mm (639 L outside), or 640×1250×900 mm (720 L), but reported a "tap-error" each time. Front and rear taps land at about 40% and 92% of the path instead of 15% and 75%.
- So the external size is about 640–720 L, but the driver position has to be laid out by hand, probably as a spiral.

The compound, Paraflex and MEH designs cannot be folded in the tool at all. Their external sizes are my rule of thumb: net volume × 1.3.

## Verdicts by type

**Tapped horn: rank 1.**
- **Advantages:**
  - Most extension per litre: 28.7 Hz F3 from 507 L net.
  - One mouth, one driver, and a fold that is known in the community. The simulator's own reference, the Lonely.TH21-30 for the 21DS115-8, is a 21" tapped horn tuned to 30 Hz.
- **Disadvantages:**
  - The tap positions are critical. My first attempt (taps at 15%/52%) had ±6 dB ripple; moving the rear tap to 75% brought it to about ±3.5 dB.
  - Above 120 Hz there are peaks and dips (+4 dB at 280 Hz), so it needs a low-pass at 80–90 Hz, LR4 or steeper.
  - Excursion rises steeply below tuning: Xmax is reached with only 379 W at 20 Hz.
  - Near tuning the cone barely moves (1.85 mm at 30 Hz, 100 W). That means little air pumped past the coil while both faces are enclosed. This is my reasoning, not simulated: expect more heat build-up than in a reflex box.
- **Verdict:** the best fit for this room.

**Paraflex PH2: rank 2.**
- **Advantages:**
  - Matches or beats the tapped horn in 10% less volume: 28.2 Hz from 458 L, with the flattest band.
  - Of the subtypes I tried with these spans, PH2 was the best. In the first sweep PH1 had about +15 dB ripple. PH3 and PH4 reached lower, but with uneven response or a notch at 100 Hz.
- **Disadvantages:**
  - A half-wave notch from the auxiliary path. It sits at 100 Hz with a 1.4 m auxiliary path and moved to about 115 Hz at 1.2 m. A shorter path raises F3.
  - There are two resonators to build and the tool cannot fold it.
  - I could not verify any community 21" Paraflex designs in this run, so I am not naming any.
- **Verdict:** a strong runner-up, but it carries more build risk.

**Compound horn: rank 3.**
- **Advantages:**
  - Highest output per driver: +2.5 dB sensitivity over the tapped horn and 131.5 dB Max SPL.
  - Gives a good 28 Hz with each face of the cone on its own path.
- **Disadvantages:**
  - About twice the volume (1009 L net).
  - Two mouths with opposite polarity cancel each other. Mouths 0.6 m apart in length gave a −9 dB dip and a notch around 90 Hz.
  - It has a +7.5 dB peak at 105 Hz.
- **Compared with the tapped horn:** at the same volume, two tapped horns give about +6 dB, against +2.5 dB for one compound horn.
- **Verdict:** too large for this room.

**MEH: rank 4, the wrong tool for a sub-only box.**
- The multiple-entry horn is a full-range / Synergy concept.
- In the sub band, two drivers in one 3 m horn behaved like two drivers at one throat:
  - Same efficiency as a single-driver front-loaded horn in the same horn, which I simulated as a reference: 102.8 dB per watt in both.
  - The only gain was the doubled cone area: F10 25.7 Hz instead of 29.2 Hz, and smoother response.
- **Verdict:** do not use it.

**Push-push / push-pull:** I did not simulate these; the model is linear and cannot show distortion cancellation. A tapped horn can take two drivers on one board in a clamshell (push-pull) layout to cancel even-order distortion. That needs a horn rescaled for double the cone area.

## Best candidate: TH-1, enclosure `enclosure:mxeea3shrzrh4b`

- **Driver:** B&C 21DS115-4 (Fs 32 Hz, Qts 0.21, Re 2.1 Ω, Bl 28.6, Xmax 15 mm, rated 1700 W).
- **Topology:** tapped horn, 3 conical spans.
  - Span 1: 0.50 m, 0.10 → 0.10 m².
  - Span 2: 1.20 m, 0.10 → 0.12 m².
  - Span 3: 1.60 m, 0.12 → 0.30 m².
  - Total path 3.3 m; mouth 0.30 m².
- **Taps:** front entry at 15% (0.495 m), rear tap at 75% (2.475 m). No throat chamber.
- **Size:** 507 L net; folded by the tool to about 640–720 L outside (for example 640×1250×900 mm), but the driver position still has to be laid out by hand.
- **Response:** F3 28.7 Hz, F10 26.2 Hz; 100.5 dB at 1 W (103.5 dB at 2.83 V), half space, 1 m. Ripple about ±3.5 dB from 35 to 90 Hz.
- **Limits:** lowest Max SPL from 30 to 100 Hz is 129.2 dB, set by Xmax at 40 Hz. In-band Xmax is reached at about 1440 W.
- **Group delay:** 72 / 7.5 / 9.2 ms at 30 / 40 / 60 Hz.
- **Filters:** 25 Hz 4th-order Butterworth high-pass and an LR4 low-pass at 80–90 Hz.
- **Amplifier:** the impedance falls to 2.28–2.4 Ω, so use one driver per channel on an amplifier stable into 2 Ω.
- **Alternative driver:** the 21SW152-4 version (TH-2) gives up 1.8 dB of sensitivity but has a 3.47 Ω minimum, which is easier on the amplifier.

**Not verified:**
- A folded tapped horn with the taps placed correctly.
- Any Hornresp cross-check.
- Large-signal compression.
- How the horns behave inside this specific room.
