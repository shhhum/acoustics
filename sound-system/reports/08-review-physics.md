# Adversarial physics and arithmetic review

**My method.** I recomputed every check below myself, using closed-form formulas plus two scratch scripts. The scripts are not committed:
- `/private/tmp/claude-501/s/233873943112/scratchpad/review/modal.py` is an independent modal sum (all modes below 450 Hz, the room-physics damping law, a 64-point listener grid at 1.6 m).
- The other is a lumped vented/sealed model plus a Butterworth group-delay calculator, run inline from a heredoc and not saved. Its vented excursion output had an Sd/Vb indexing bug; the figures below are rescaled by ×0.168/0.35 to correct it.

## Findings

1. **[CONFIRMED] Room modes.** 27.7, 29.6, 40.5 and 59.1 Hz (coincident). T60 = 2.2Q/f gives 0.51 s, and 1/δ gives 73 ms. Schroeder is 113–141 Hz. The pressure-vessel term crosses 0 dB at 23.2 Hz and the aperture Helmholtz resonance is 10.6 Hz. A- and C-weightings are correct.

2. **[CONFIRMED] Room-physics G(f).** My modal sum for layout A gives +10.7 / +13.2 / +9.0 / +2.6 / 0.0 / +1.6 / +4.7 dB at 25 / 28 / 30 / 35 / 40 / 50 / 55 Hz. Layout H gives +1.2 / −0.2 / −1.0 / −2.2 / −2.4 / +1.5. All within about 1 dB of their table. **40 Hz is the binding frequency.**

3. **[CONTRADICTION] Converting 1 m figures to in-room level.**
   - sim-direct uses "−2 to −6 dB".
   - amps-dsp uses −9.5 + 4.8, plus "+7 dB diffuse".
   - A diffuse-field estimate (A ≈ 33 m², r = 3 m) does give about +8 dB at 40 Hz. That theory does not apply in the 30–55 Hz modal gap: the modal answer there is 0 dB.
   - Use −9.5 + G(f). The other two are 4–12 dB optimistic at 40 Hz.

4. **[CONFIRMED] Displacement ceilings and room-physics driver arithmetic.** One 2.52 L driver reaches 115.6 dB at 30 Hz and 120.6 dB at 40 Hz (half space, 1 m). The required-volume table is correct (12.5 L / 7.0 L at 3 m). Four drivers give 123.2 dB at 40 Hz in layout A and 120.5 dB in layout H.

5. **[CONTRADICTION] Excursion limit for the 21DS115-4 and 21IPAL.**
   - The drivers report gives Xvar = 11.5 mm for the 21DS115-4. Every DS115-4 figure limited by Xmax (sim-horns-A, sim-horns-B, the amps-dsp sealed rows) used 15 mm, so those figures are **2.3 dB optimistic**.
   - The 21IPAL "+3.6 dB" (amps-dsp) and the A2 run at 22 mm both conflict with its Xvar of 15 mm. On that basis the advantage over the 21SW152 is about 0 dB.

6. **[ERROR] amps-dsp: "at Xmax the coil dissipates I²Re ≈ 2.2 kW" (sealed 200 L).**
   - That figure is V²/Re, which ignores the motional impedance. Re-running the lumped model gives the right figure.
   - At 63 V / 30 Hz the cone is at 15.6 mm, |Z| ≈ 8 Ω, I ≈ 7.9 A, so coil heat is about 130 W. At 80 V / 40 Hz it is about 27 W.
   - A sealed box is purely excursion-limited, with more than 10 dB of thermal margin. The voltages themselves are confirmed (63 V gives 15.6 mm, 80 V gives 15.3 mm).
   - Minor: those voltages are 0.76–0.97× the AES voltage, not "0.6–0.9×".

7. **[CONFIRMED] Vented box B (21SW152-4, 350 L, Fb 29 Hz).**
   - My lumped model gives 1 W sensitivity of 94.7 / 94.1 / 93.2 / 92.8 / 93.0 dB at 30–60 Hz, i.e. ±1 dB. Xmax is reached at about 97 V at 40 Hz (126.9 dB, sim 127.1X) and about 141 V at 60 Hz (sim 129.8X).
   - Port speed is 16.3 m/s peak at 28 Hz and 1 kW (sim 15.9).

8. **[CONTRADICTION] sim-direct amplifier sizing against its own Max-SPL table.**
   - The table's Max SPL needs 108–152 Vrms (122 V for the 130.0 dB at 30 Hz). The recommended 2 kW into 4 Ω channel gives about 90 Vrms.
   - At 90 V the realistic figures are about 127.7 / 126.4 / 126.0 dB at 30 / 40 / 60 Hz.
   - sim-horns-A has the same gap: its T-limited results (136–142 dB) use 1700 W real power at impedance peaks, but no voltage is given and the recommended amp is 1–1.5 kW. **[MISSING]**

9. **[ERROR] drivers: "4 kW into 8 Ω, ≈180 Vpeak".** 4 kW into 8 Ω is 179 Vrms, or 253 Vpk. 180 Vpk corresponds to about 2 kW into 8 Ω. The other value (126 Vrms nominal) is correct.

10. **[CONFIRMED] Push-push forces.**
    - Driver reaction force (Mms·ω²·x): 245 / 436 N for the 21SW152 and 381 / 677 N for the IPAL.
    - Box pressure: 1.79 kPa, about 640 N on a 0.36 m² panel.
    - The cabinet starts to walk at 32–39 Hz at Xmax for friction coefficient μ = 0.4–0.6.
    - Axial loss is −0.45 dB at 50 Hz and −1.9 dB at 100 Hz.
    - The opposed plus reversed-polarity geometry does cancel both the force and the even-order distortion.
    - The 158 Hz slot low-pass is correct.

11. **[CONFIRMED] The simulator's "97.04 dB" is not arbitrary.**
    - It equals 112.1 + 10·log η0, with η0 = 3.2% for the 21DS115-4 (computed 97.1 dB).
    - The same formula gives 95.3 dB for the 21SW152-4, which matches sim-direct's 95.2. So it is the driver's direct-radiator sensitivity, and the horn "1Wn" gains should be read against it.

12. **[CONFIRMED] Horn geometry checks.**
    - Exponential volume ∫S dx = 655 L, and the TH-1 conical spans give 507 L.
    - Stub resonance c/4L = 143 Hz. Pipe modes are 33 / 99 Hz for the 2.6 m path and 26 Hz for the 3.3 m path.
    - BLH cancellation: 123.3 dB and 114.3 dB 178° apart sum to 119.5 dB.

13. **[UNSUPPORTED] Some horn limit figures look implausible.**
    - MEH reaches 134.7 dB at 30 Hz, Xmax-limited, with 2 drivers. That is 13.4 dB above the 2-driver displacement ceiling and 4.7 dB above horns-A's FLH ×2 in a similar volume.
    - CH reaches 131.5 dB at 37 Hz, 12.6 dB above the ceiling.
    - Throat and mouth particle velocity, and any nonlinearity there, are not modelled. These need a Hornresp cross-check.
    - TH-1 at 40 Hz is only about 2 dB above vented B (about 0 dB once the Xvar correction is applied), for 1.5–2× the volume and 72 ms group delay against 44 ms.

14. **[ERROR] room-physics: "a box with F3 ≈ 40 Hz plus the room rise is roughly flat to 25 Hz".** A Q 0.5 box with F3 40 Hz in room A gives +4.7 / +8.7 / +5.2 / −0.8 / −3.0 / 0 dB at 25 / 28 / 30 / 35 / 40 / 50 Hz. That is still a 12 dB spread, so a PEQ cut at 28 Hz is mandatory. The underlying conclusion holds: do not tune to 28 Hz.

15. **[CONTRADICTION] Venue spill.** amps-dsp puts the venue 12–17 dB below the room, using transmission loss alone. The diffuse balance 10·log(St/Av) gives 6–13 dB below, so about 107–114 dB at 120 dB inside. amps-dsp is 3–8 dB optimistic.

16. **[CONTRADICTION] Placement.**
    - amps-dsp recommends opposite-wall midpoints.
    - room-physics rejects layout D: three of the four midpoints are apertures, and it costs about 6 dB at 40–50 Hz.
    - build-practical uses a front bench only, which matches layout A/F. Under those layouts the 28 Hz mode stays at +13 dB, and only layout H suppresses it.

17. **[CONTRADICTION] Level target.** amps-dsp wants 126–130 dB capability (120 dB plus 6 dB headroom). room-physics' 118–121 dB already includes the 8–10 dB crest factor, so amps-dsp double-counts the headroom.

18. **[UNSUPPORTED] build-practical: SBIR notch at about 100 Hz from the venue shell.**
    - The reflection comes from the room face, with |R| ≈ 0.46 at 100–150 Hz. That gives a notch of at most 5.4 dB.
    - Anything coming back from the shell has crossed the wall twice, about −40 dB.

19. **[DOUBLE-COUNT RISK]** Do not combine sim-horns-A's corner rows (whose 9.9 dB corner gain is confirmed) with room-physics G.

20. **Minor errors.**
    - 21" vs 18" advantage is +2.2 to +4.7 dB, not +3 to +4.7.
    - UK workplace peak limits are 135 / 137 / 140 dBC; the 87 dBA limit pairs with 140 dBC.
    - **Confirmed:** high-pass group delays 18.7 / 13.1 / 5.3, 34.9, 6.6 and 17.1 ms; LR4 at 90 Hz adds 5.8 ms; cable losses; amp voltages.

## (a) Solid conclusions

1. Above about 32 Hz the room gives almost nothing (G ≈ 0 dB at 40–45 Hz). Size for 40 Hz; at 28 Hz the room already adds about +13 dB.
2. In-room SPL ≈ SPL at 1 m, half space − 9.5 dB + G(f). The diffuse "+7 dB" and "−2 to −6 dB" rules overstate it.
3. A direct-radiator 21" (15 mm) is capped at 115.6 / 120.6 dB at 30 / 40 Hz. Sealed needs 3–4 drivers for about 120 dB at 40 Hz.
4. A 350 L vented 21SW152 delivers about 126–128 dB from 28 to 80 Hz at 90 Vrms (voltage-limited). Horns add 2 dB or less at 40 Hz for 1.5–2.5× the volume and more group delay.
5. Push-push cancels a reaction force of about 250–450 N but not the box pressure. Push-pull distortion benefit cannot be simulated linearly.

## (b) Recommendation

- **Drivers and boxes:** four B&C 21SW152 (4 Ω, or 8 Ω on 8 Ω-capable channels) in four identical vented boxes. Each is about 350 L net, Fb 28–30 Hz, with a slot port of at least 0.08 m² (about 0.5 m³ external, 0.5 m² footprint).
- **Placement:** room-physics layout H. Front pair at y = 1.45 / 4.35 m; rear pair flanking the aperture, with at least 0.4 m clearance.
- **Predicted in-room capability, all four:** about 129 / 126.5 / 126 dB at 30 / 40 / 50 Hz.
- **Club preset (front pair only):** about 123 dB at 40 Hz. Either way the cones sit 6–8 dB below the 118–120 dB target, so distortion stays low.
- **Amplification:** 4 channels at 2.5–3 kW into 4 Ω or more (at least 100 Vrms), with DSP: BW4 high-pass at 24–25 Hz, LR4 crossover at 80–90 Hz, and a PEQ cut around 28 Hz. RMS limiter about 75 V; peak limiter set to Xmax.
- **Mains:** a 220 V / 20 A circuit.
- **Cabinets:** spike or decouple them (single drivers walk above about 35 Hz). Use 2×21 opposed boxes only if you later double the count to eight.
- **Horns:** not recommended here unless a Hornresp-verified tapped horn beats about 127 dB at 40 Hz per 350 L.
