# Horn designer report: FLH, BLH, offset-driver (ODH) and stubbed (SH) horns

**Workspace:** "Sound room subs - FLH BLH offset stubbed", https://simulator.00aud.io/app/workspaces/cmxee9ph20009jv067ggj0ebx. All numbers below come from saved **revision 14** (run cmxeeg0al000hk006mnaddg8w) unless marked as an override run. It is a draft that expires in 7 days.

**Simulator conditions.** Half-space, 1 m, engine 1.9.0/horn-6. Max SPL uses the "real input power" rule at 100% of the 1700 W rating (B&C 21DS115) or 2000 W (21SW152). It is limited by Xmax or by heat, marked **X** or **T** below. Input power is nominal (I checked V = √(P·Znom) from the current and |Z| the simulator returns). I quote "1Wn" as SPL at 2.0 V into 4 Ω; add 3 dB for 2.83 V.

**Do not use the simulator's summary "sensitivity".** It reads 97.04 dB for every 21DS115 design whatever the horn, so it is a driver catalogue figure, not the design's. Use my 1Wn numbers.

## Candidates (single box, free-standing, half-space)

Shared main path for the compact FLH, ODH and SH:
- Two exponential segments: 0.08 → 0.20 m² over 1.0 m, then 0.20 → 0.50 m² over 1.6 m. Path length 2.6 m.
- Throat chamber 4 L; sealed rear chamber 100 L.
- Horn volume 655 L by ∫S dx (the fold tool agrees: 654.8 L), so about **760 L net**. I estimate 0.9–1.1 m³ external; I could not confirm this with a fold (see below).
- ODH: the driver enters at 0.20 of the path, leaving a 0.52 m closed section.
- SH: a 0.6 m closed stub (0.08 m²) joins at 0.40 of the path, adding about 48 L.

BLH: 21SW152-4, throat chamber 30 L, 0.08 → 0.2 → 0.45 m² over 2.4 m. About **590 L net**.

| | FLH (21DS115-4) | BLH (21SW152-4) | ODH (21DS115-4) | SH (21DS115-4) |
|---|---|---|---|---|
| F3 / F10 (Hz) | 36.9 / 32.2 | 38.0 / 32.3 | 34.8 / 29.9 | **33.7 / 29.6** |
| 1Wn at 30 / 40 / 60 / 100 Hz (dB) | 93.7 / 105.9 / 99.3 / 107.2 | 89.4 / 101.4 / 101.4 / 101.5 | 93.1 / 106.5 / 97.5 / 106.4 | 95.5 / 103.9 / 97.8 / 107.8 |
| Ripple 35–100 Hz (dB) | 8.4 | 6.7 (15.1 over 30–100) | 10.9 | 10.2 |
| Max SPL at 30 / 40 / 60 / 100 Hz (dB) | 124.0X / 136.7T / 135.0X / 142.0T | 120.7X / 134.4T / 138.4X / 139.1T | 123.6X / 137.5T / 133.5X / 142.9T | 125.6X / 136.1T / 133.2X / 142.1T |
| Lowest max SPL, 25–100 Hz (dB) | 118.9 at 26 Hz (X) | 113.5 (X) | 118.6 (X) | 119.9 (X) |
| Group delay at 30 / 40 / 60 Hz, no HPF (ms) | 10 / 43 / 5.5 | 11 / 26 / 6 | 8 / 50 / 4 | 13 / 28 / 5 |
| Group delay with HPF (ms) | 29 / 52 / 9 | 30 / 36 / 10 | 28 / 60 / 8 | 32 / 36 / 9 |
| Highest group delay, 20–120 Hz | 44.5 ms at 38 Hz | 26.5 ms at 40 Hz | 50.4 ms at 40 Hz | 55.7 ms at 37 Hz |
| Zmin | 2.65 Ω at 187 Hz | 3.65 Ω at 237 Hz | 2.27 Ω at 169 Hz | 2.35 Ω at 154 Hz |
| Above the band | peak 108 dB at 162 Hz | comb notch at 121 Hz | notch near 200 Hz | notch at 150 Hz |

- **Cone protection:** at 1 kW with no filter, excursion passes Xmax (15 mm) below about 27 Hz for all four, because the cone unloads below the horn cutoff. With a 28 Hz 4th-order Butterworth high-pass at 1 kW (override run), peak excursion is 12.3 / 10.3 / 12.1 / 12.3 mm (FLH / BLH / ODH / SH), so all stay under Xmax. **Recommended: high-pass at 27–28 Hz, 24 dB/oct.**
- **Simulator warnings:** none in the results (portVolumeIssues empty).

**Large reference (ODH, 3.2 m, 0.10 → 1.2 m², 150 L rear, about 1.67 m³ net):**
- F3 31.5 Hz, F10 27.2 Hz, 30 Hz max SPL 127.3 dB (X).
- Ripple is still 9.4 dB. Peak group delay is 65.8 ms at 37 Hz.
- It meets the F3 target only at about 2.4× the volume budget.

**One box in a corner (image-method stand-in):** four drivers with all areas and chambers ×4, in half-space, equal one compact box on the floor in a rigid corner.

| | F3 (Hz) | Ripple 35–100 Hz (dB) | Max SPL at 30 Hz (dB) | Zmin per driver |
|---|---|---|---|---|
| FLH | 32.0 | 5.0 | 138.2 | 3.2 Ω |
| ODH | 30.5 | 6.3 | 137.8 | 2.6 Ω |
| SH | **29.9** | 6.2 | **140.5** | 2.7 Ω |
| BLH | 32.8 | **3.0** | 137.4 | 4.0 Ω |

**Caveat on the corner figures (my estimate, not simulated):** these walls reflect only 0.57–0.62 of the energy at 20–30 Hz, so the pressure reflection is |R| ≈ 0.77. The low-frequency corner gain is then about 20·log(1 + 2·0.77 + 0.77²) = 9.9 dB, not 12 dB. Treat these rows as about 2 dB optimistic, with partial loading benefit. Only the hard floor fully counts.

## Negative results
1. **Fibre fill in the throat:** 4000 Pa·s/m² filling the full cross-section over 60% of the first segment costs 10–12 dB in-band and leaves the ripple at 9–10 dB. Rejected.
2. **Ported rear chamber on the FLH** (150 L, tuned to 30 Hz, Ø200 mm port): F3 got worse at 39.6 Hz, and port velocity reached 35 m/s at 28 Hz at 1 kW. Rejected.
3. **Folding:** fold_horn could not fit the compact FLH with the 21" mock driver.
   - At 740×1143×980 mm the rear chamber came out at −23 L.
   - At 800×1250×1100 mm the driver passage was 249 mm against the 515 mm the cutout needs.
   - External sizes are therefore estimates.
   - The folded passage itself (mouth 0.40 m²) still simulates F3 35.1 Hz and 8.3 dB ripple.
   - A realistic 15 L throat chamber changes F3 by under 1 Hz.
   - The stubbed horn cannot be folded in the tool yet.

## Physics checks
- **Mouth size:** a full-size mouth for 30 Hz needs a circumference of λ = 11.4 m, which is about 10.4 m² in full space, 5.2 m² in half-space and 1.3 m² in a rigid corner. The compact 0.5 m² mouth is about 10% of the half-space size; four in a corner (2.0 m² equivalent) is about 38%.
  - **Cost of undersizing:** 8–11 dB of ripple free-standing, versus 5–6 dB at the corner equivalent.
  - Making the mouth 1.2 m² (and the path 3.2 m) lowered F3 but did not cut the ripple.
- **The horns behave as resonant pipes:** for 2.6 m, c/4L = 33 Hz and 3c/4L = 99 Hz. This matches the SPL and group-delay peaks at 35–40 Hz and about 100 Hz, and the dip at 50–60 Hz between them.
- **Group delay:** about 40–55 ms at 35–40 Hz is 1.5–2 cycles. The audibility threshold usually cited from memory is around 1.5–2 cycles below 50 Hz, so these are marginal for deep listening. The BLH is lowest at about 26 ms.
- **BLH comb filtering** (radiating outputs in the full diagnostics):
  - Below 40 Hz the cone front and the mouth are 177–179° apart. At 30 Hz the mouth alone is 123.3 dB, the direct radiator 114.3 dB, and the total 119.5 dB: a 3.8 dB loss exactly at the 28–35 Hz fundamentals.
  - They are in phase from 45 to 80 Hz.
  - At 121 Hz they are 174° apart: total 123.4 dB against 130.3 dB from the mouth alone. The next cancellation is near 240 Hz.
  - Rule: path delay L/c = 7 ms plus the inversion puts cancellations near 1/τ.
- **What the stub fixes:** it notches a quarter-wave band at c/4L_stub = 143 Hz, simulated at 150 Hz (1Wn 94.0 dB against 107.7 dB for the FLH). That removes the first peak above the band so a shallower low-pass works.
  - It also lowered F3 by 3.2 Hz against the identical FLH (33.7 vs 36.9).
  - It does not fix the in-band 40/60 Hz ripple.
- **Offset driver:** the 0.52 m closed section puts its notch near 200 Hz (90.5 dB 1Wn), which also tames the upper peak. But it deepened the 60 Hz dip (97.5 dB vs 99.3 dB for the FLH).
- **Amplifier power:** Xmax caps the output at 30 Hz from about 1 kW, so allow about 1–1.5 kW per driver into a 2.3–2.7 Ω minimum (or 3.7 Ω for the BLH). Heat limits 40–100 Hz at the 1700 W rating.

## Verdicts for this room
1. **Stubbed horn — best of the four.**
   - Lowest F3 and most 30 Hz output; the stub removes the 150 Hz peak.
   - Against: about 0.8 m³ per driver, 10 dB ripple free-standing, a 56 ms group-delay peak, and a stub that is awkward to fold.
   - Only worthwhile pushed into corners.
2. **Offset-driver horn.** Foldable in the tool and has a self-notch, but the worst in-band ripple (10.9 dB) and 50 ms group delay.
3. **Front-loaded horn.** Simplest to build, but F3 36.9 Hz fails the target, and it has the 108 dB peak at 162 Hz.
4. **Back-loaded horn.** Lowest group delay and flattest in a corner, but it cancels its own output below 40 Hz and has a comb notch at 121 Hz inside the required passband. Not suitable.

**Overall:** none of the four meets F3 ≤ 33 Hz within about 700 L free-standing. In a 104 m³ room their efficiency gain is not needed, and the 30 Hz output is Xmax-bound anyway. I would rank all four below tapped-horn and vented baselines; the lead engineer should confirm with those teams' numbers.

## Best candidate: SH 21DS115 compact 2.6m
- **Enclosure ID:** enclosure:mxeec0c4emug28, revision 14.
- **Driver:** one B&C 21DS115 4 Ω.
- **Throat chamber:** 4 L. **Rear chamber:** 100 L, sealed.
- **Main path:**
  - H1: exponential, 1.0 m, 0.08 → 0.20 m².
  - H2: exponential, 1.6 m, 0.20 → 0.50 m².
- **Stub:** at 0.40 of the path (1.04 m from the throat), conical, 0.6 m long, constant 0.08 m², closed end.
- **Size:** about 0.81 m³ net (my estimate).
- **Drive:** HPF 28 Hz, 4th-order Butterworth; low-pass 80–100 Hz; 1–1.5 kW per driver.
- **Performance:** F3 33.7 Hz free-standing, 29.9 Hz at the rigid-corner equivalent. Max SPL 125.6 dB at 30 Hz free-standing, 140.5 dB at the corner equivalent.

**Other enclosure IDs:**
- FLH: enclosure:mxee9xee8thfes
- BLH: enclosure:mxeebrge72l3uh
- ODH: enclosure:mxeebveskpjj3f
- ODH large 3.2 m: enclosure:mxeefoct3z5af5
- Corner (×4) versions: FLH mxeefp0ri03kuh, ODH mxeefps3oke6ds, SH mxeefqgbvsfneu, BLH mxeefr4nxcgdv5

**Note:** another agent wrote its own `an.py` into the shared scratchpad. Mine is at /private/tmp/claude-501/s/233873943112/scratchpad/horn4/an4.py.
