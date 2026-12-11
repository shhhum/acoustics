# Adversarial review: venue technical director's view

My checks were done with a Python one-liner and nothing was saved. Every number below is either recomputed from the reports' own formulas and simulation outputs, or labelled as my estimate or as from memory.

## Findings

1. **[CONTRADICTION] Tuning target vs. room gain.** Room-physics says the room gives +14 / +10 / 0 dB at 28 / 30 / 40 Hz, and asks for enclosure relief at 38–48 Hz. The horn and vented teams nevertheless tuned to 28–30 Hz: TH-1 F3 28.7 Hz, Paraflex 28.2, vented Fb 29.
   - The 40 Hz modal gap is the binding band. Per vented driver (sim B, 127.1 dB at 1 m) the in-room level is 127.1 − 9.5 + 0 = **117.6 dB at 40 Hz**, against **130.5 dB at 30 Hz**.
   - A box tuned to 29 Hz spends its efficiency where the room already over-delivers, and stacks onto the 27.7 / 29.6 Hz modes with their 73 ms decay.
   - Correction: tune vented boxes to about 33–36 Hz. Build the port with a removable extension so the tuning can be set after in-room measurement.

2. **[CONTRADICTION] Room-level conversion.** Three different conversions are in use:
   - sim-direct: listener SPL = 1 m half-space SPL − 2…6 dB.
   - amps-dsp: diffuse field "+7 dB".
   - room-physics (modal model): −9.5 + G, which is **−9.5 dB at 40 Hz**.
   - Only room-physics comes from an actual model. sim-direct's claim that "one or two drivers reach 120 dB" therefore holds for 2 drivers (123.6 dB at 40 Hz) but **not for 1 (117.6 dB)**.

3. **[ERROR] The 21DS115 Xmax was used instead of Xvar.** horns-A, horns-B and amps-dsp limit the 21DS115 at 15 mm. B&C's own Xvar is 11.5 mm. Every X-limited horn and DS number is about **2.3 dB optimistic** (20·log(11.5/15)). This weakens the tapped-horn case further.

4. **[CONTRADICTION] Placement.** Three reports disagree:
   - build-practical puts the subs on the tops' wall (a bench).
   - amps-dsp puts them at opposite wall midpoints, but those are apertures.
   - sim-direct ranks two dual push-push boxes first.
   - Room-physics shows layout A or B leaves a 12–17 dB seat spread, while layout H (4 positions) cuts the 28 Hz spread to 4 dB. Four positions cannot be had from two push-push boxes. **Mode control beats force cancellation, so layout H wins.**

5. **[MISSING] Sub-to-top phase with rear subs.** The rear pair sits about 5–6 m from the tops. At an 80–100 Hz crossover (λ = 3.4–4.3 m), sub/top summation will vary from seat to seat, and a rear sub at 80–100 Hz is localisable.
   - Fix: low-pass the rear pair at about 50–60 Hz, keep the front pair at the system crossover, and delay-align the rear pair.

6. **[CONFIRMED, and it is the real risk] Leakage.** Room-physics estimates the venue at 6–13 dB below the room. At club level that is about 100–104 dBZ at 30–60 Hz in the venue. At 40 Hz, 100 dBZ is roughly 65 dBA from the sub band alone.
   - amps-dsp's TL-only estimate (103–108 dB at 120 inside) disagrees by several dB. Trust room-physics, because it includes the venue's reverberant buildup.
   - **No sub typology fixes this.** Walls and apertures leak about equally. The only levers are level, a 25–28 Hz high-pass, and layout H.
   - Nobody has checked neighbours or structure-borne paths. From memory, unverified: Taiwan's Noise Control Act has had 20–200 Hz low-frequency limits for entertainment venues since about 2013, with night limits in the low 30s dB(A) for residential zones. **This needs checking before anything is built.**

7. **[UNSUPPORTED] The push-push benefit for neighbours.** The reaction-force numbers are correct (245 / 436 N at 30 / 40 Hz at Xmax). But at the operating level (finding 8) each cone runs about 11 dB below its limit, so the force is about 30–60 N. Airborne levels of 100 dB in a hard venue will very likely dominate building excitation. Resilient feet are cheaper. One correction: internal box pressure produces no net force on the cabinet, only panel flexing.

8. **[ERROR / overstated] Mains and amp power.** Required power, using the simulated sensitivity of 95.2 dB/W and in-room G = 0 at 40 Hz:
   - 4 drivers, 118 dB peak: **≈106 W peak per driver**.
   - 4 drivers, 120 dB: ≈170 W.
   - 2 drivers, 120 dB: ≈670 W.
   - The real average draw at club level is a few hundred watts in total. The 1/8-of-rated-power table (13.7 A at 110 V) is a breaker-sizing rule, not the operating load.
   - **One dedicated 220 V / 20 A circuit (Taiwan commercial supply) is ample.** Do not run the subs on 110 V 15 A outlets.

9. **[MISSING] Low-level / ambient use.** Driver linearity is a non-issue at 85–95 dB (excursion well under 1 mm). The real issues are:
   - **Amplifier fan noise**: X4, T904 and 8804 amps all have fans. Rack them outside the room.
   - **60 Hz hum** from ground loops.
   - **Rattles**: the 6 mm ply has a panel resonance near 67 Hz, and there are ceiling fixtures and ducts. Run a sine-sweep rattle audit.
   - **The 59 Hz vertical mode** sits at its peak at floor level, where people lie during sessions.

10. **[CONFIRMED] 21" over 18".** Per driver the 21" gives +3 to +4.7 dB of usable Vd, costs less per litre (about €252–264/L against €319/L), and needs fewer amp channels. This is justified on cost and channel count, not on need.

11. **[CONFIRMED with a caveat] Combining push-push and push-pull.** I checked the sign logic: an opposed pair with one driver reversed (magnet outside) and wired in reverse polarity cancels both the net force and even-order distortion. But it needs dual-driver boxes (finding 4), a guarded motor sticking out about 250 mm, and matched pairs. **It is not needed at an operating level 11 dB below the limit.** Doubling the driver count already lowers H2 by 6 dB.

12. **[CONFIRMED] Rejections.** IPAL (needs a single-channel OEM module, and Xvar is no better), bandpass, MEH, compound and BLH (comb notch at 121 Hz) are all correctly rejected.

13. **[MISSING] Practicalities.**
    - Taiwan humidity (about 75–85% RH, from memory): it affects plywood and surrounds, so plan dehumidification and sealed finishes.
    - Driver service access: tapped-horn drivers are enclosed, so they need a gasketed hatch. Vented boxes can take a front-removable driver.
    - Local B&C pricing and lead time in Taiwan are unverified; all prices quoted are EU.

14. **[MISSING] Prototype before committing.** Build one vented 21SW152 box first. In the finished room:
    - measure seat-averaged G at 28 / 40 / 59 Hz against the model;
    - measure 59 Hz decay and per-band RT;
    - measure room-to-venue level difference at the intended club level, plus a check at the nearest neighbour;
    - test port noise at the limiter ceiling;
    - run the rattle sweep;
    - measure T/S on the delivered drivers.

## (a) Five solid conclusions

1. **Displacement at 40 Hz sets the driver count.** The room gives nothing there, while it gives +10–14 dB at 28–30 Hz.
2. **Two vented 21" drivers meet the club target; four buy distortion headroom and mode control.** Two give 123.6 dB at 40 Hz; four give 129.6 dB, with each cone about 11 dB below its limit at 118 dB.
3. **Four separate positions (layout H) beat any one-wall or dual-box arrangement for seat uniformity.** The 28 Hz seat spread drops from 12 dB to 4 dB.
4. **Horns buy efficiency that is not needed here.** Tuned to 28–30 Hz, they stack on the room's modes and cost 2–3× the volume and build effort.
5. **Leakage into the venue (about 100 dBZ at club level) is set by the walls and apertures, not by the subs.** Regulatory and neighbour exposure must be checked first.

## (b) Recommendation

- **Drivers and boxes:** four B&C 21SW152 (the 8 Ω version has a confirmed price; the -4 is fine if it is available locally), each in its own vented box of about 250 L net. That is roughly 0.65 × 0.85 × 0.72 m outside and about 0.47 m² of floor per box, 1.9 m² in total.
- **Port:** a slot port with a removable extension, tunable from 30 to 36 Hz. Start at about 34 Hz and finalise it from in-room measurements.
- **Placement:** layout H (front pair at y = 1.45 / 4.35 m near the tops, rear pair flanking the aperture), on resilient feet.
- **Filtering:** a 25–27 Hz high-pass, 4th order. Front pair crossed over at about 80 Hz LR4; rear pair low-passed at about 55 Hz.
- **Amplification:** one 4-channel DSP amplifier rated at least 1.5–2 kW into 4 Ω per channel (T904 or 8804 class), one driver per channel, racked outside the room on a dedicated 220 V / 20 A circuit. Use separate ambient and club presets with locked limiters and an LCeq,15 cap.
- **Staging:** build and measure two boxes first, including the venue and neighbour spill test. Only then commit to the rear pair.
