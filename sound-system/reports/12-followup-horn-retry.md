# Horn retry for a 35 Hz corner: report

**Workspace:** "Sound room subs - horn retry 35 Hz". URL: https://simulator.00aud.io/app/workspaces/cmxeffjev000djp06ogkfmjpr. It is at **revision 12** and is still a draft. The best design has a pinned fold saved on it.

**Run ids:**
- REF baseline: cmxeffztn000tjp0611wcv8ch
- Iteration runs at rev 6: cmxefi8q5…, cmxefjo6d…, cmxefkbl3…, cmxefksf1…, cmxeflhar…, cmxefm2h8…
- Final runs at rev 11: no high-pass cmxefn4hq0011js06ayex57vq; 26 Hz BW4 cmxefnnxx0013js06gp2i3cp3; folded as-built cmxefp5wz0023jp06netzexww; high-pass variants cmxefpudl0025jp06q3ykie1q

**Drive level:** the simulator was set to inputPower 2454.5 W, which equals 90 Vrms at Re (V = √(P·Re)). I checked this against `vent2.py`: REF at 39 Hz simulates 126.42 dB / 13.79 mm, and the lumped model gives 126.38 dB / 13.95 mm peak at 90 V. Excursions below are peak values.

**Baseline reproduced (simulated):** REF (350 L, Fb 29 Hz, 22 Hz high-pass) gives 127.8 / 126.3 / 126.0 dB at 30 / 40 / 60 Hz. Group delay is 46 / 14 / 5.5 ms. Both match the brief to within 0.8 dB.

## 1. Designs (all 21SW152-4, simulated, half-space at 1 m)

I ran 6 rounds and 20+ variants. Moving the rear tap toward the mouth was the biggest lever:

| Rear tap | Flat level 35–80 Hz |
|---|---|
| 0.45 | 125.9 dB |
| 0.55 | 128.8 dB |
| 0.65 | 130.8 dB |
| 0.80 | 131.9 dB |
| 0.88 | 132.6 dB |
| 0.93 | 132.8 dB |

The front tap at 0.05–0.15 changed less than 0.5 dB. A 3.0 m path beat 2.6–2.8 m by 2–4 dB at 30 Hz. Beyond that the results level off at about ±1 dB.

- **TH-35 (best):** tapped horn, 3.0 m path. Areas 0.09 → 0.09 → 0.12 → 0.32 m² over spans of 0.4 / 1.2 / 1.4 m, conical. Taps at 0.10 and 0.88. **458 L net.**
- **TH-28:** the 2.8 m version, 433 L. F3 35.6 Hz. It is 1.5–4 dB weaker than TH-35 at 30–34 Hz and equal from 40 Hz up.
- **PF-35:** paraflex PH3. Main path 3.05 m, auxiliary 0.75 m, **536 L**. PH1 with the same spans was similar. My first PH1 attempt was 18 dB down.
- **OD-35:** offset-driver horn, 2.5 m exponential path plus a 60 L sealed chamber, **580 L** (over budget).
- **21DS115 in the TH-35 path:** at its Xvar of 11.5 mm the flat level is 1.5 dB *lower* (130.9 vs 132.4 dB). It already reaches Xvar at 56 V at 40 Hz, and Zmin is 2.3 Ω. Rejected.

**SPL (dB) / excursion (mm) at 90 V, no high-pass. The line under each design is the voltage at which the cone reaches 15 mm.**

| Hz | 25 | 30 | 35 | 40 | 45 | 50 | 60 | 80 | 100 |
|---|---|---|---|---|---|---|---|---|---|
| TH-35 | 118.5/25.4 | 126.8/16.2 | 133.2/3.3 | 133.7/12.6 | 132.8/13.8 | 132.6/12.7 | 133.4/9.4 | 137.0/1.4 | 134.0/6.1 |
| V for 15 mm | 53 | 83 | 404 | 107 | 98 | 107 | 144 | 981 | 220 |
| PF-35 | 119.5/24.2 | 128.2/13.2 | 134.6/6.7 | 134.0/15.1 | 132.8/13.8 | 132.5/11.4 | 133.4/6.9 | 137.6/3.2 | 129.9/5.9 |
| V for 15 mm | 56 | 102 | 201 | 90 | 98 | 119 | 195 | 419 | 230 |
| OD-35 | 117.8/15.3 | 124.3/15.9 | 132.4/16.3 | 136.7/5.1 | 133.1/6.0 | 130.9/8.4 | 129.9/9.2 | 133.9/7.8 | 139.5/3.7 |
| REF | 121.6/16.1 | 127.8/8.3 | 127.2/13.3 | 126.3/13.7 | 125.9/12.8 | 125.8/11.8 | 126.0/9.9 | 126.8/7.2 | 127.4/5.5 |

**Response details:**

| | F3 / F10 (Hz) | Ripple 35–90 Hz | Zmin | Out-of-band behaviour | Low-pass needed |
|---|---|---|---|---|---|
| TH-35 | 33.6 / 28.9 | 4.7 dB, rising to 137 dB at 84 Hz | 3.55 Ω at 34 Hz | 140 dB peak at 191 Hz; notches at 118, 150 and 294 Hz | LR4 at 90 Hz or lower |
| PF-35 | 32.1 / 28.0 | 5.2 dB | not noted | 138 dB peak at 118 Hz | LR4 at 80 Hz or lower, or LR8 |
| OD-35 | 35.3 / 31.1 | 7.9 dB | not noted | 140 dB peak at 97 Hz | not checked |

**Group delay at 30 / 35 / 40 / 50 / 60 Hz (ms, simulated):**

| | No high-pass | With 26 Hz BW4 |
|---|---|---|
| TH-35 | 21 / 34 / 20 / 7.6 / 6.4 | 39 / 46 / 29 / 13 / 10 |
| PF-35 | 24 / 39 / 19 / 7.6 / 6.6 | 42 / 51 / 28 / 13 / 10 |
| REF | 46 / 23 / 14 / 7.8 / 5.5 (with its 22 Hz high-pass) | 50 / 26 / 16 / 8.8 / 6.0 |

About 8.7 ms of the horn figures is pure path transit (3 m ÷ 343 m/s). The horn-minus-REF difference at 80 Hz is about 9 ms. That part can be removed by delaying the tops.

**Excursion below the band (TH-35 at 90 V):**
- No high-pass: 41 mm at 15 Hz.
- 26 Hz BW4: still 16.9 mm at 27 Hz.
- 26 Hz BW8: 17.9 mm, because the peak sits at 28 Hz, above the filter.
- **28 Hz BW4: 14.5 mm maximum.** This is the filter to use. It costs 1.9 dB at 30 Hz (124.9 dB).

## 2. Fold (fold_horn, simulated)

**TH-35 folds validly into 800 W × 1200 H × 800 D mm (768 L external, 18 mm walls).** I saved the fold, pinned.
- Topology `3x3:0.2 0.1 0.0 1.0 2.0 2.1 1.1 1.2`: 5 runs, 4 boards, the driver on a shared internal board.
- Taps land at 297 mm and 2644 mm against targets of 300 and 2640 mm.
- Path is 2.1 % short, the mouth 14 % smaller, and the folded air volume is 445 L. There are warnings only, no errors.
- The as-built passage simulates within 0.1 dB of the design.
- Adding the fold's 11.2 L throat chamber gives +1.3 dB at 30 Hz and −0.9 dB at 40 Hz.

**At 1.0 m height it does not fit the 0.8 × 0.8 footprint.** The tool needs about 800 × 1019 × 965 mm and flags the path as 3.8 % short, which is an error. That size is inside the absolute 1.0 × 0.9 footprint but over 1.0 m tall. The as-built simulation is still within 0.9 dB.

**Paraflex cannot be folded by the tool.** My estimate of its external size is about 820 L or more, which does not fit the corner envelope.

## 3. Honest comparison: TH-35 vs REF (simulated, computed where marked)

**At 40 Hz:**
- **Equal voltage (90 V):** +7.4 dB (133.7 vs 126.3) with less excursion (12.6 vs 13.7 mm).
- **Equal 15 mm excursion limit:** +8.1 dB (135.2 dB at 107 V vs 127.1 dB at 99 V). With the 90 V cap it is +7.4 dB.
- **35–60 Hz:** +6 to +7.4 dB.

**At the low end it loses:**
- 30 Hz: −1 dB, or −2.9 dB with the 28 Hz high-pass.
- 25 Hz: −7 dB at the 15 mm limit.

**In the room (computed: limit-bounded SPL plus the first-pass G, 30–55 Hz):** 40 Hz stays the binding frequency. TH-35 reaches 133.5 dB there against REF's 126.3 dB, about +7 dB. The room's +10 dB at 30 Hz covers the horn's low-end deficit.

**Size:** 768 L vs about 500 L external, 1.54 times larger. Per driver the gain is +7.4 dB. Against the same volume of vented boxes summed coherently it is about +3.7 dB (estimate). The sub must be 1.2 m tall, which leaves at most 0.8 m for the top.

**Coil heat (computed from simulated |Z|):** at equal SPL the two are about the same, so the horn's gain is mainly voltage and excursion headroom, not lower coil heat.

| Hz | TH-35 at REF's SPL | REF at 90 V |
|---|---|---|
| 35 | 502 W | 311 W |
| 40 | 87 W | 71 W |
| 50 | 24 W | 25 W |
| 60 | 135 W | 154 W |
| 80 | 167 W | 572 W |

At full 90 V sine the horn's coil takes about 2 kW at 33–36 Hz (|Z| 3.6 Ω). There, heat, not excursion, is what limits it.

**Driver cooling:** the driver is buried inside. The cone faces an 11 L throat chamber and the magnet sits in a passage, with no outside baffle.

**Serviceability:** the driver needs an airtight removable hatch, because any leak between the taps short-circuits the horn. The vented box has a front-mounted driver.

**Group delay penalty:** +6 to +13 ms at 35–60 Hz with the high-pass, about 9 ms of which can be aligned out. It peaks about +20 ms at 35 Hz. That is well below the room's modal decay at 28–30 Hz: τ = Q/(πf) ≈ 80 ms (computed).

**Negative results:**
- Paraflex: about +2 dB at 30 Hz over TH-35, for +78 L and no foldable layout.
- Offset-driver: 2.8 dB less flat output than TH-35 and 580 L. Its one good point is that the sealed rear chamber keeps excursion below the band at 15.8 mm or less without a high-pass.
- 21DS115: worse than the 21SW152, as above.

## Verdict

**For the stated target, no.** The vented REF already gives about 123.8 dB seat-average at 40 Hz from a corner pair at 90 V. That is computed with the brief's formula; the +6 dB for two coherent subs is my assumption. It meets 118–120 dB at about 9 mm excursion.

TH-35 is the only horn here worth considering. It is a real, foldable +7 dB at 35–60 Hz per driver, and would run at about 25–30 V / 3.5 mm for the same level. But it is 1.5 times the size, forces a 1.2 m sub, buries the driver and is weaker at 25–30 Hz.

Build it only if the owners need more than about 124 dB seat-average at 40 Hz, or if the worst corner seats in the 40 Hz modal gap must reach the target.

## Scripts

All in `/private/tmp/claude-501/s/233873943112/scratchpad/followup/horn-retry-35/`:
- `parse.py`: per-frequency table of SPL, excursion, voltage at the limit, group delay, |Z|, ripple, peaks.
- `curves.py`: SPL and excursion curves with the 15 mm limit and room proxy.
- `vol.py`: net horn volumes.
- `thermal.py`: coil heat comparison.
- `vcheck.py`: the 90 V drive-level check.
- `run*.json`: the raw simulator outputs.
