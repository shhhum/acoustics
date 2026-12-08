# Direct-radiator baselines, plus push-push and push-pull (B&C 21")

**Workspace:** "Sound room subs - direct radiator baselines", https://simulator.00aud.io/app/workspaces/cmxee9uxo000fjv067g0ucym8. Final revision 14, run `cmxeedn0t002djv06za2y14ks`. It is a draft and expires in 7 days unless someone keeps it.

**Simulator conventions** (worked out from the run data): SPL is half-space at 1 m. "Input power" means V²/Znom, so 1000 W on a 4 Ω driver is 63.2 V. The Max SPL rule is real input power at the driver's rated Pe, and it ignores EQ. The reported sensitivity is at 1 W nominal (2.0 V for 4 Ω).

## Candidates (simulated numbers)

Run at 1 kW nominal per driver, each with a 4th-order Butterworth high-pass (20–24 Hz). Max SPL is Xmax-limited (X) or thermal-limited (T).

| ID | Design | F3 / F10 | Max SPL 25 / 30 / 40 / 60 Hz | Group delay 30 / 40 / 60 Hz (ms) | Lowest impedance ≤120 Hz | Port |
|---|---|---|---|---|---|---|
| A | 1×21SW152-4, sealed 200 L, LT 45.3 Hz/Q0.42 → 30 Hz/Q0.707 | 33.1 / 21.3 | 112.6X / 116.0X / 120.6X / 127.6X | 19 / 11 / 4.9 | 4.3 Ω | – |
| A2 | 1×21IPAL (Xmax 22 mm), sealed 200 L, LT 49.3/0.28 → 30/0.707 | 31.0 / 20.9 | 116.0X / 119.3X / 124.0X / 130.9X | 20 / 12 / 5.0 | 1.1 Ω | – |
| F | 2×21SW152-4, sealed 400 L, same LT (acoustic stand-in for push-push) | 32.6 / 21.2 | 118.6X / 122.0X / 126.6X / 133.6X | 19 / 11 / 4.9 | 2.2 Ω | – |
| B | 1×21SW152-4, vented 350 L, Fb 29 Hz | 27.2 / 23.7 | 121.3X / 130.0T / 127.1X / 129.8X | 44 / 14 / 5.3 | 4.4 Ω | 600×130 mm slot, 0.56 m long; peak 15.9 m/s at 28 Hz |
| C | 2×21SW152-4, vented 700 L, Fb 29 Hz | 27.1 / 23.6 | 127.3X / 136.0T / 133.1X / 135.8X | 44 / 14 / 5.4 | 2.2 Ω (parallel) | 1000×160 mm, 0.48 m long; peak 15.2 m/s at 2 kW |
| G | 1×21SW152-4, vented 250 L, Fb 31 Hz | 30.0 / 25.5 | 117.7X / 127.6T / 128.6X / 130.2X | 45 / 18 / 5.9 | 4.4 Ω | 600×130 mm, **0.74 m long**; port resonance 232 Hz |
| D | Bandpass-4: 250 L sealed rear / 150 L front at 45 Hz | **−3 dB band only 37–56 Hz** | 115.9 / 121.1 / 130.1 / 129.6 | 22 / 24 / 8.7 | – | – |
| E | Bandpass-6: rear 300 L at 27 Hz / front 150 L at 58 Hz | **−3 dB band only 46–68 Hz** | 125.4 / 129.2 / 129.0 / 134.6 | 37 / 18 / 18 | – | rear 16.9 m/s, front 16.2 m/s |

**Sensitivity (1 W nominal / 1 m / half-space):**
- 21SW152-4: 95.2 dB single, 98.2 dB dual
- 21IPAL: 97.4 dB at 1 W into 1 Ω

**Excursion and high-pass:**
- **Vented B and C:** with the 22 Hz high-pass at 1 kW, peak excursion is 11.5 mm at 22 Hz. At 2 kW it scales to about 16 mm, over the 15 mm Xmax. Use a high-pass at about 24–25 Hz for club nights.
- **Sealed with LT:** at 1 kW the boost drives the cone to 32 mm at 25 Hz, more than twice Xmax. A sealed single 21" is capped at about 116 dB at 30 Hz, and the limiter has to enforce that.
- **Drive voltage:** to reach the limit at 40–60 Hz takes 108–152 V RMS. Thermal limit at the vented tuning is reached at 122 V.

**Bandpass is a negative result.** Over a few retunes, neither box held a flat 30–100 Hz band. To hold that bandwidth a bandpass gives up its efficiency gain, and E needs 13 dB of EQ to reach 100 Hz.

**Rough outer dimensions** (my estimate, 25 mm ply, includes port, driver and bracing):
- A: about 0.65×0.65×0.62 m
- G: about 0.65×0.85×0.72 m
- B: about 0.70×0.95×0.75 m (≈500 L)
- C: about 1.25×1.0×0.80 m (≈1000 L, so ≈500 L per driver)

**Things the simulator could not show:**
- No model for opposed mounting, an inverted driver, cabinet reaction forces, or Bl(x)/Kms(x)/Le(x) non-linearity.
- Main-box drivers have no polarity field; only the MEH horn entries do.
- So in a linear model push-pull is identical to normal mounting, and F is only the acoustic equivalent of push-push.

## Push-push (opposed drivers, both cones moving outward together)

**Reaction force,** F = Mms·(2πf)²·x:
- 21SW152 (Mms 0.46 kg) at Xmax 15 mm: **245 N peak at 30 Hz, 436 N at 40 Hz**.
- 21IPAL (0.487 kg, 22 mm): 381 N at 30 Hz, 677 N at 40 Hz.

**Effect on a 70 kg cabinet** (my calculations):
- Weight is 687 N. Static friction at μ 0.4–0.6 holds only 275–412 N, so a single front-firing driver at Xmax above about 35 Hz will make the cabinet "walk" unless it is spiked.
- A free cabinet would move x·Mms/M ≈ 0.1 mm.
- Firing downward gives 0.63 g into the floor slab.

**Opposed pair:**
- Remaining force depends on how well the two drivers match. I estimate about ±5% (roughly −25 dB, or about 25 N).
- **Box pressure is not cancelled.** Δp = γP₀·Sd·x/V = 1.79 kPa in 200 L at Xmax; the simulator gave about 1.77 kPa. On a 0.36 m² panel that is about 640 N, more than the motor reaction force, so bracing is still required.
- No distortion is cancelled.

**Sound:** with the two cones 0.7 m apart, the worst-case loss along the driver axis is −0.45 dB at 50 Hz and −1.9 dB at 100 Hz (my calculation). Otherwise it behaves like two drivers on one baffle.

**Slot or manifold variant:** a front chamber plus slot is a low-pass. Example: 30 L, 0.1 m² slot, 0.4 m effective length gives fp = 54.6·√(A/(V·L)) ≈ 158 Hz. That is acceptable if fp stays above about 1.5× the crossover.

## Push-pull (one driver inverted, wired in reverse polarity)

- **What it cancels:** even-order (mainly 2nd-harmonic) distortion from asymmetry in Bl(x), Kms(x) and Le(x), including DC drift.
- **How much:** typically 10–20 dB less 2nd harmonic. This is a rule of thumb from memory; matching between units and rest-position offset set the limit.
- **What it doesn't cancel:** odd-order distortion (symmetric Bl fall-off, suspension stiffening), which often dominates near Xmax.
- **Mechanical force:** cancelled only if the pair is also opposed. In a normal side-by-side push-pull both cones accelerate the same way and the force adds.
- **Costs:**
  - The motor and pole vent are exposed (vent chuffing, rubbing noise) and need a grille.
  - Cooling is somewhat better for the motor that sits outside.
  - The cone's back, with the basket in the way, faces the room; this doesn't matter at sub frequencies.
- **Cheaper alternative:** doubling the number of drivers halves excursion, cutting H2 by 6 dB and H3 by 12 dB, with nothing exposed.
- **Clamshell or isobaric:** halves Vas and the box, but gives the same Xmax-limited SPL as one driver and is 3 dB less efficient. Only worth it if box volume is the constraint, and here it is not.
- **M-Force style moving-magnet plenum designs:** none are in the catalogue, so I could not simulate them.
- **Combining both:** possible. Mount the drivers opposed, with one magnet outside and wired in reverse polarity. That gives force cancellation and even-order cancellation together.

**Relation to horns:** push-push and push-pull are ways of mounting drivers, not alternatives to the horn types. They combine with any of them, for example opposed drivers sharing a tapped-horn or paraflex throat chamber, or a push-pull slot-loaded reflex. Horn colleagues can simulate the polarity side through MEH per-entry polarity.

## Ranking

1. **C: dual 21SW152-4 vented, 700 L, Fb 29 Hz, built push-push** (drivers on opposite side panels). Two cabinets, four drivers in total.
2. **B ×4:** single vented modules, same physics as C, easier to place around the room.
3. **F or 4×A2: sealed + LT.** Best group delay (19 ms at 30 Hz against 44 ms vented), no port, but needs about twice the drivers. Per driver: 116–119 dB at 30 Hz sealed against 130 dB vented.
4. **G: compact vented.** F3 30 Hz, but the port is 0.74 m long.
5. **D and E: bandpass — reject.**

**Best design, full parameters (C):**
- Drivers: 2×B&C 21SW152-4 (Re 3.3 Ω, Bl 32.5, Mms 0.46 kg, Qts 0.30, Vas 200 L, Xmax 15 mm, Pe 2000 W).
- Box: 700 L net, Fb 29 Hz, one 1000×160 mm slot port, 0.48 m long (port resonance 355 Hz). About 1.25×1.0×0.80 m outside.
- Response: F3 27.1 Hz, F10 23.6 Hz with a 22 Hz Butterworth 24 dB/oct high-pass (use 24–25 Hz for club nights). Flat ±1 dB from 30 to 100 Hz.
- Output: Max SPL 136 dB at 30 Hz, 133 dB at 40 Hz, 127 dB at 25 Hz.
- Group delay: 44 / 14 / 5.4 ms at 30 / 40 / 60 Hz.
- Amplifier: one channel per driver (lowest impedance 4.4 Ω each), about 2 kW into 4 Ω (≈90 V RMS) per channel. Set the limiter to Xmax (15 mm) and to port speed: 15 m/s at 63 V, about 21 m/s at 90 V.

**Room level (rough diffuse-field estimate, not a modal model):** listener SPL ≈ the coherent 1 m half-space sum minus 2–6 dB. On SPL alone, one or two drivers already reach 120 dB at the listener, so four drivers buy low-distortion headroom and multi-point placement to even out room modes.

**Verdict:** in a 36 m², heavily damped and leaky room there is little pressure-vessel gain, and the room gives a horn mouth no boundary loading worth having. A well-built direct radiator does about as well as horns here and takes far less build risk:
- Vented, push-push, with three to four drivers for club nights.
- Sealed + LT with four to six drivers if the deep-listening sessions are the priority.

A horn earns its place only if its simulated Max SPL per litre beats C (about 130 dB at 30 Hz per 350 L per driver) without worse group delay.
