## Adversarial review of the layout-tuning, corner-cabinet and horn-retry reports

My scripts are in /private/tmp/claude-501/s/233873943112/scratchpad/followup/review/:
- rv_check.py
- g4_hpf27.py
- canceller_robust.py
- canceller_scan.py
- canceller_p10.py

They import roomphys/room.py and roomphys/box.py without changing them.

### Findings

1. **[CONFIRMED] The 2.9 m control was reproduced before the 2.84 m results were used (layout-tuning).** I re-ran control.py: all 18 frequencies match the first pass exactly, and 2.84 m changes them by 1 dB or less. room.py also gives exactly the corner-cabinet G values at that report's geometry (+11.1/+13.4/+9.7/+2.2/−1.0/−1.7/−0.1). So the two room codes agree. The corner-cabinet report never states its own 2.9 m control; this check covers it.

2. **[CONTRADICTION] Corner G at 40 and 50 Hz differs between reports: +1.0/+3.2 (layout-tuning) vs −1.0/−0.1 (corner-cabinet).** It is not a bug. The inputs differ: seats at 1.6 m only vs lying/seated (0.3, 0.9, 1.2 m), and sources at 0.5 m vs the box front face (0.78 m out, 0.25 m high). Computed spread is about ±1.5 dB. Design with the lower values, because lying listeners are in the brief.

3. **[ERROR] The horn-retry runs were at 99.1 Vrms, not 90 V.**
   - The simulator sets voltage as √(inputPower × Znom), not √(inputPower × Re).
   - Evidence: in the run7 REF at 80 Hz, current × |Z| = 14.63 A × 6.77 Ω = 99.1 V. The corner-cabinet runs (2025 W) give 89.95 V by the same check.
   - The "baseline reproduced within 0.8 dB" was two errors cancelling: +0.83 dB from over-drive against a lumped model that reads about 0.9 dB hot.
   - Corrections: every absolute horn and REF SPL drops 0.83 dB (TH-35 at 40 Hz becomes 132.9 dB). Every "V for 15 mm" figure rises 10 % (TH-35 at 40 Hz: 118 V, not 107). The 28 Hz high-pass result (14.5 mm) is about 13.2 mm at a true 90 V.
   - Horn-vs-REF differences are unchanged, because both ran at the same voltage.

4. **[ERROR, small] The lumped box.py reads about 0.9 dB hot against the simulator at equal voltage.** For 350 L / Fb 29 at 40 Hz, 90 V: lumped 126.3 dB, simulated 125.4 dB. Lumped excursion is about 10 % high, which errs on the safe side.
   - Corrected flat maxima: G4 Fb 34 about 125.7 dB, A4 Fb 34 about 132 dB.

5. **[CONFIRMED, with a fix] Fb 34 beats Fb 29.** The comparison was fair: equal 90 V cap, Xmax checked per frequency, cut-only EQ. The simulator agrees independently: +3.2 dB at 40 Hz, −2.6 dB at 30 Hz.
   - The 24 Hz high-pass does not protect an Fb 34 box. Lumped excursion reaches 17.3 mm peak at 25.5 Hz; the simulator gives 15.8 mm at 25 Hz.
   - A 27 Hz BW4 high-pass brings it to 14.2 mm. It costs 1.3 dB at 28 Hz, which room gain covers.
   - I re-ran the flat-max calculation with 27 Hz (computed): A2 127.1, A4 132.9, G4 126.6 dB, all unchanged.
   - Net result: Fb 34 is +1.8 dB in corner layouts and ties with Fb 29 in the canceller layout.

6. **[CONFIRMED, numbers corrected] The rear-corner canceller holds up.**
   - With box-face positions and lying seats, the scan still finds 18 ms and gain 0.75 as the optimum. Changing wall Re(β) by ±30 % makes no difference.
   - The stated 40 Hz sd of 1.4 dB is for standing listeners only. Pooled over seat heights it is 2.1–3.5 dB.
   - Worst-decile deficit (seat average minus the 10th-percentile seat):

     | Layout | 40 Hz | 45–50 Hz |
     |---|---|---|
     | Corners only | 9.5–13 dB | 11–15 dB |
     | Canceller | 3.3–5.3 dB | 5–10 dB |

   - A 15.5 ms delay ruins it (sd at 30 Hz rises to 8.6 dB). The delay must be measured on site.

7. **[ERROR] Corner-cabinet: the 2× box's plugged ("sealed") volume cannot be "about 790 L".** Gross internal volume is only 776 L. The correct figure is about 715 L (605 net + 110 port air).

8. **[ERROR] Corner-cabinet: the 2× box in the 1.0 m version cannot hold two staggered drivers.** Above the 228 mm slot only 675 mm of height is left. Two 553 mm frames staggered by 250 mm need 803 mm. The 1.2 m version leaves 852 mm, a 49 mm margin, which is tight. My volume audit agrees with theirs: 1× is 408 L gross and 304 L net; 2× is 776 L gross and 605 L net.

9. **[CONFIRMED] Ports are realistic.**
   - The implied end correction is 1.45 × the equivalent radius in all cases.
   - Peak speed is 16.6–17.3 m/s (about 12 m/s rms).
   - The first pipe resonances, 263 Hz and 327 Hz, are above a 90 Hz LR4 low-pass.
   - [UNSUPPORTED] A slot exiting along the floor has a longer outside end correction, so Fb may come out 1–2 Hz low (estimate). Check it with an impedance sweep.

10. **[CONFIRMED] No double counting of boundary gain.** The simulator ran half-space at 1 m, and G is referenced to half-space for the same total volume velocity. So "+6 dB for two coherent boxes" is consistent. Remaining caveat: the room's back-pressure on the cones is ignored.

11. **[CONFIRMED] Push-push and adjacent-face arithmetic.**
    - A simple radial-gap mass gives 27/13/9 g at 50/100/150 mm (−0.5/−0.25/−0.17 dB). Theirs is 64/18/3 g. The rule of 100–150 mm clearance holds under either.
    - The 0.45 m path difference costs −0.48 dB at 80 Hz.

12. **[CONFIRMED] The horn retry was a genuine attempt.** It ran 20+ variants, produced a valid fold with taps within 4 mm of target, and the as-built passage simulates within 0.1 dB of the design.
    - **[MISSING]** Its in-room comparison used front-centre G, not corner G, and it never compared at equal box volume.
    - At equal volume the 2× vented 600 L box (904 L external) gives 134.2 dB at 40 Hz at 90 V. TH-35 (768 L external) gives 132.9 dB and is 6–7 dB weaker at 25–30 Hz. Per litre they tie.
    - The horn's only gain is one fewer driver and amp channel, against a buried driver and an airtight service hatch. Reject it.

13. **[MISSING] Ceiling absorption is assumed at α 0.03.** The Q of 11.6 for the 60.4 Hz vertical mode depends on that. The FRP grating and LED fixtures are not modelled; only the rattle test addresses them.

14. **[UNSUPPORTED] The 8–10 Hz pad under the top.** A 0.78 m top on an 8–10 Hz pad, sitting on a 1.2 m sub, will rock at a frequency below its bounce (estimate). It needs a positive restraint, such as a strap to the wall, not only a slack rim.

15. **[CONTRADICTION] The two recommendations conflict.** Corner-cabinet recommends 2 drivers per corner, corners only. Layout-tuning recommends 4 × 1 driver with the canceller.
    - With the same 4 drivers, at a 119 dB seat average the worst-decile seats at 40 Hz reach about 105–109 dB with corners only, and about 114–116 dB with the canceller (computed, using the corrected deficits in item 6).
    - The canceller wins; corners-only cannot be fixed with more power.

### Final recommendation

- **Layout:** front-corner stacks under the tops, plus a rear-corner pair run as an inverted, delayed canceller. Start at about −2.5 dB and 18 ms; tune on site in 0.5 ms steps.
- **Drivers and boxes:** four 21SW152-4, one per box, all four boxes identical.
- **Box:** vented, about 300 L net (350 L buys only 0.3–0.8 dB), Fb 34 Hz.
  - Port: L-slot 604 × 177 mm, centre-line 651 mm.
  - Outer size: 640 × 656 × 1175 mm plus 25 mm feet for a 1.2 m sub, with the driver mounted high (about 0.9 m) for lying listeners. Use 705 × 717 × 975 mm if the sub must be 1.0 m.
  - Fit a gasketed port plug (about 370 L sealed) for ambient sessions.
- **Processing:** 27 Hz BW4 protection high-pass, LR4 low-pass at 90 Hz or below.
- **Amplifier:** four 2 kW / 4 Ω channels (90 Vrms).
- **Expected level (computed, simulator-corrected):** about 125–126 dB flat seat average, worst-decile seats at 40 Hz about 120–122 dB at that level. That is roughly 6 dB above 119 dB.
- **Prototype first:** build one box. Measure its impedance to confirm Fb, and check port noise. Then put that single box in each of the four corner positions in turn, and measure transfer functions at about 25 seats at lying and seated heights. Combine the layouts and canceller delay/gain offline before building the other three.