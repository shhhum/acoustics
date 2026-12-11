# Adversarial review of the sub-design reports

**Checks I ran myself:**
- **Simulator runs read back (not modified):**
  - `cmxeedn0t002djv06za2y14ks` (direct-radiator baselines): summary and curves for B and D.
  - `cmxeel5mq0013k006crnthzx1` (tapped horns): summary only.
- **Lumped model:** /private/tmp/claude-501/s/233873943112/scratchpad/review/rv.py.
- **Hand recalculation** of the formulas the reports quote.

## Findings

1. **[ERROR] Max-SPL values marked "T" (thermal) are inflated.** The simulator's "real input power" rule allows voltage above the driver's rating wherever |Z| is high.
   - Run B gives 124.0 dB at 30.4 Hz with 1 kW nominal (63 V). The quoted 130.0 dB needs +6 dB, i.e. 126 V or about 4 kW nominal. That is 2× the AES rating (89 V).
   - Capped at AES voltage, B reaches **127.0 / 125.4 / ≈125 dB at 30 / 40 / 60 Hz**. At 40 Hz the cone is at 12.4 mm, not Xmax. C is about 133 / 131.4 dB.
   - sim-direct concedes that 40–60 Hz needs 108–152 V. Horns-A's "T" values (for example 136.7 dB at 40 Hz) likely have the same problem; I did not recheck them.

2. **[CONTRADICTION] Port velocity.** B reaches 15.9 m/s at 28 Hz at 1 kW (confirmed in the curve).
   - At AES voltage that becomes 22.5 m/s.
   - sim-direct's own 15 m/s limiter caps output at 28–30 Hz to about 124 dB, 6 dB below the quoted figure.
   - Fix (my estimate): a slot of at least 0.11 m² gives about 16 m/s, with a length of about 0.8 m, folded.

3. **[CONTRADICTION] Xvar is ignored.** Every 21DS115 simulation uses 15 mm, but the drivers report gives B&C's Xvar as 11.5 mm. That costs −2.3 dB:
   - TH-1: 129.2 → 126.9 dB
   - Paraflex: 128.3 → 126.0 dB
   - Compound horn: 131.5 → 129.2 dB
   - Knock-on effects:
     - The IPAL's advantage (+3.3 dB in sim-direct, +3.6 dB in amps-dsp) disappears at its 15 mm Xvar.
     - Horns-B's driver choice is inverted. TH-2 (21SW152, Xvar 16 mm) reaches 129.5 dB at 40 Hz with a 3.47 Ω minimum, beating TH-1.

4. **[ERROR] Amps-dsp claims "I²Re ≈ 2.2 kW at Xmax" in a sealed box.** That is impossible: |Z| ≥ Re, so 63 V into 2.1 Ω caps out at 1.9 kW even with the cone stalled.
   - My model (21DS115-4 in 200 L): 63 V at 30 Hz → 15.5 mm, |Z| 7.4 Ω, 153 W. 80 V at 40 Hz → 30 W.
   - Their voltages are confirmed. A sealed box is excursion-limited only; heat is not a factor.

5. **[CONTRADICTION] The reports convert simulator SPL to in-room SPL differently, by up to 14 dB at 40 Hz.**
   - Room-physics: −9.5 dB + G, where G (its seat-averaged room gain) = 0 at 40 Hz.
   - sim-direct: −2 to −6 dB.
   - amps-dsp: +4.8 dB, and its table skips 40 Hz.
   - Only room-physics is a modal model. On it, vented B at AES gives **115.9 dB per driver at the seats at 40 Hz**. So sim-direct's "one or two drivers already reach 120 dB" is wrong: one driver falls short, and two reach 121.9 dB only at the limit.

6. **[CONTRADICTION] Inside room-physics, the tuning advice and the layout advice conflict.**
   - "Use the +14 dB room gain at 28 Hz, tune to about 40 Hz" holds only for front-wall layouts. Its recommended Layout H has G = 0 at 28 Hz and −3 dB at 40 Hz.
   - Even with the front-wall layout, a sealed box with fc 40 Hz / Q 0.707 plus G gives **+7 / −3 / +0.5 dB at 28 / 40 / 50 Hz** (my calculation). That is not "roughly flat", although it can be corrected with cuts.
   - Box tuning has to follow the layout actually chosen.

7. **[UNSUPPORTED] "Minimum 3, recommend 4 drivers" assumes sealed-box displacement.**
   - Target: 118 dB at the seats plus 6 dB headroom = 124 dB at 40 Hz.
   - Vented at AES: N = 2.6, so 3–4 drivers (front-wall layout) or about 4 (Layout H).
   - TH-2: 120.0 dB per driver, so 2 (front-wall) or 3 (Layout H).

8. **[CONFIRMED] The 4th-order bandpass is narrow.**
   - Run D curve: −3 dB relative to peak spans 36.9–56.2 Hz. The simulator's "F3 32.6 Hz" uses a different reference.
   - My own sweep of five chamber/tuning combinations with the 21SW152 never exceeded about one octave.
   - The 6th-order bandpass got a weak attempt: tunings at 27 and 58 Hz are too far apart. Rejecting bandpass still stands, but for a different reason: with the same driver it has no excursion-limited advantage.

9. **[UNSUPPORTED] Horns-A's corner ranking.** The ×4 image method assumes rigid walls. Room-physics finds corners add only +1 to +3 dB, and G already includes boundaries, so stacking the two double-counts.
   - Free-standing, the whole front-loaded family (front-loaded, offset-driver, stubbed) is below vented B at 30 Hz: 124–125.6 dB against 127 dB.
   - The rejection is still robust, because a 0.5 m² mouth is far below the 5.2 m² a half-space 30 Hz mouth needs.
   - The back-loaded horn used a different driver, but its rejection rests on structural comb cancellation, so it holds.

10. **[MISSING] Group-delay figures are not like-for-like.**
    - Tapped horn and Paraflex figures exclude the high-pass: 72 / 71 ms at 30 Hz, plus about 17 ms with it.
    - Vented figures include the 22 Hz high-pass: 44 ms at 30 Hz, 54 ms peak at 28 Hz.
    - Like-for-like: tapped horn about 90 ms, vented 54 ms, sealed + Linkwitz transform 19 ms.
    - The room's own ringing (1/δ = 73 ms at 28 Hz) is of the same order. Every audibility threshold quoted is from memory.

11. **[CONTRADICTION] The tapped-horn trade-off is misstated in both directions.** Against B, TH-2 gives:
    - +4.1 dB at 40 Hz but −4.2 dB at 25 Hz (117.1 vs 121.3 dB)
    - 45% more net volume (507 vs 350 L)
    - about 1.7× the group delay at 30 Hz
    - no valid fold (the tool reported tap errors)

    Per litre at 40 Hz the two are at parity (128.6 vs 129.5 dB). So "tapped horn rank 1" overstates it. Build-practical's "0.8 m³, 3× a reflex box" is also wrong: against B it is about 1.3–1.45×. A 30 Hz tuning also stacks on the 27.7 Hz mode.

12. **[ERROR] Build-practical's SBIR and placement claims.**
    - It assumes a rigid venue shell 0.85 m behind the subs. The room stands free inside the 8 × 15.5 m venue, so the reflector is the partition itself (reflection 0.21 at 100–150 Hz), and the notch is shallow.
    - The "built into the gap" option assumes a cavity that does not exist.
    - "Four tapped horns won't fit" is also unsupported: four upright TH-1 boxes need 2.3 m², within the 2.5 m² budget.

13. **[CONFIRMED] Push-push / push-pull figures.** I recomputed:
    - 245 / 436 N reaction force
    - 1.79 kPa box pressure
    - −0.46 / −1.9 dB loss along the driver axis
    - −6 dB second harmonic / −12 dB third harmonic when the driver count is doubled
    - Opposed + inverted mounting cancels both force and even-order distortion, because the cone directions stay opposed.

    The 10–25 dB second-harmonic reduction is from memory or a patent claim. Linear simulations cannot show it.

14. **[MISSING] Floor-borne transmission.** No one quantified reaction force through the hard floor into the venue. That is a leak path, and push-push's real benefit here.

15. **[CONTRADICTION] Venue spill.** Amps-dsp's 103–108 dB (inside minus wall loss only) ignores the venue's reverberant build-up. Room-physics' energy balance (6–13 dB below the room) is the correct method, so amps-dsp is about 4–8 dB optimistic.

16. **[CONFIRMED] Driver checks.**
    - 21SW152 is the right driver.
    - IPAL is not justified.
    - 21" gives +3 to +4.7 dB per driver over 18".
    - Recomputed: 115.6 dB at 30 Hz at Xmax (sealed), f_H 10.5 Hz, and Qtc 0.42 / fc 45.3 Hz in 200 L.

## (a) Solid conclusions

1. Output is excursion-limited at 30–50 Hz for every candidate. Horn efficiency mainly saves amplifier power, not output.
2. The front-loaded family (front-loaded, offset-driver, stubbed, back-loaded, compound, multiple-entry) cannot be properly sized for 30 Hz here. Reject them.
3. Bandpass cannot hold 28–90 Hz with these drivers.
4. Use the 21SW152 over the 21DS115 (because of Xvar) and over the IPAL.
5. 40 Hz, in the gap between room modes, is the binding frequency. Placement decides whether the 28 Hz room gain exists at all.

## (b) Recommendation (my opinion)

**Driver, box and count:**
- Four B&C 21SW152-4, each in a vented box of about 300–350 L net.
- Fb 28–29 Hz, slot port of at least 0.11 m² (about 0.8 m, folded).
- About 0.5 m³ external per driver, so about 2.1 m² of floor for all four.
- Build four single boxes, so the room-physics Layout H is possible. Otherwise build two 2×21 boxes, opposed and inverted.

**Ambient option (untested):**
- Removable port plugs turn each box into a 350 L sealed box (Qtc 0.38, fc 40 Hz). Group delay drops to about 20 ms.
- That needs a shelf EQ, which is affordable at ambient levels.

**Amplifier:**
- Four channels of at least 2 kW into 4 Ω: ≥89 Vrms and ≥127 Vpk.
- RMS limiter about 1 kW per driver; port-velocity / peak limiter.
- 24–25 Hz Butterworth 4th-order high-pass; LR4 crossover at 80–90 Hz.
- 220 V / 20 A supply.

**Expected level:** about 124–127 dB at 40 Hz at the seats at the limit (front-wall layout), and 3 dB less in Layout H.

**Tapped-horn alternative:** TH-2 (21SW152) is defensible only if folding is solved. It gives +4 dB at 40 Hz per driver, at a cost of about 90 ms group delay at 30 Hz.
