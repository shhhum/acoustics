# Adversarial physics review of the tops study

**What I did.** I re-derived the key numbers with my own scripts rather than trusting the reports. The scripts and their outputs are in `/private/tmp/claude-501/s/233873943112/scratchpad/tops/review-physics/`:
- `check.py` → `check.json`
- `sym_excl.py` → `sym_excl.json`
- `hybrid_hp.py` → `hybrid_hp.json`

**Reproduction check.** `hybrid_hp.py` reproduces the architect's K3 margins exactly: **+1.4 dB (2-point), +6.9 dB (4-point), +3.9 dB (hybrid)**. So the arithmetic in `integrate.py` is right. What I dispute below are its inputs and what it leaves out.

**Labels.** [C] = computed by me; [M] = from memory.

## Findings

1. **[CONTRADICTION] "4-point improves evenness by only 0.2–0.5 dB" is wrong.** It comes from counting listening-area cells 0.25–1 m from the rear stacks. The coverage report's own rule says to keep people 1.5 m from stack faces. I applied the same keep-out radius to every stack, using maps.json (broadband, 1.6 m ears) [C]:

   | Keep-out radius | 2-point std / P95−P5 / hottest point | 4-point std / P95−P5 / hottest point | Listening area left |
   |---|---|---|---|
   | 1.0 m | 2.01 / 6.2 / +6.3 dB | 1.26 / 4.9 / +4.0 dB | 18.0 m² |
   | 1.5 m | 1.62 / 5.0 / +4.1 dB | 0.96 / 3.5 / +1.7 dB | 14.9 m² |

   For comparison, 2-point keeps 18.1 m² at the 1.5 m radius. So 4-point is clearly more even. The real price is floor area: 1.3–3.2 m² lost, out of an area of about 19 m² that has to hold up to 60 people. The precedence and timing advantages of 2-point still stand.

2. **[ERROR] Stack geometry.**
   - A 0.70 × 0.72 m top toed in 45° needs a 1.00 m square in the corner. On the 705 mm sub it overhangs by up to 0.30 m.
   - Its acoustic centre sits 0.76 m from each wall, not the 0.55 m that was modelled.
   - The rear stack faces therefore land at y ≈ 5.04 m, on the edge of the listening area (which runs to y = 5.0 m).
   - Fix: rotate the subs too, or bolt the tops down, and pull the listening area back.

3. **[CONTRADICTION] The hybrid margin of +3.9 dB assumes the rear fills help at 125 Hz, but they are high-passed at 150 Hz or above.** The 125 Hz octave accounts for 121 V of the 153 V the K3 low-mid needs [C].
   - With the fills contributing nothing in that octave, the hybrid margin is **+2.2 dB** [C].
   - The true figure lies between +2.2 and +3.9 dB.

4. **[UNSUPPORTED] The 2-point K3 margin of +1.4 dB depends on the least valid input in the chain.**
   - The binding 125 Hz octave spans 88–177 Hz. Below about 110 Hz the image model is not valid.
   - The half-space-to-free-field rule (−6 dB below 150 Hz) is an assumption. A 0.7 m-wide baffle gives more like −4 dB at 125 Hz [M], which would help by about 2 dB.
   - Power compression is ignored. At about a quarter of rated power I estimate 1–1.5 dB [M], which hurts.
   - The 15 dB crest factor is worst case. At 12 dB the margin gains 3 dB.
   - **Net: the realistic 2-point margin is 0 ± 3 dB.**

5. **[ERROR] Amplifier size.** A "≥1.6 kW @ 8 Ω" channel swings 160 V peak, which leaves **+0.4 dB** over the 153 V needed, not +1.4 dB. Reaching the 179 V limiter needs **2.0 kW sine @ 8 Ω** per 12" [C].

6. **[CONTRADICTION] The architect says the 80 Hz crossover fails on excursion; it does not.** At 80 Hz the K3 excursion margin is **+3.0 dB** in 2-point (the low-mid report's +4.1 dB, minus 1.1 dB for the requirement offset). Thermal/voltage is the limit. Changing the crossover only moves the thermal margin [C]:
   - 80 Hz: +0.8 dB
   - 100 Hz: +1.4 dB
   - 120 Hz: +2.6 dB

   So the claim that 120 Hz "adds 2–5 dB" is really +1.2 dB thermally.

7. **[ERROR] The hiss remedy does not fit the noise chain it is meant to fix.**
   - The historian's chain is a −90 dBu DSP into a 32 dB-gain amp. That puts −57.9 dBu at the amp output. Even after a 9 dB pad, the DCX464 MF gives **29.4 dB SPL at 1.5 m** [C].
   - The ≤ −76 dBu spec must apply to the whole chain, not just the amp. With that DSP, the amp gain must be ≤ 14 dB. The MF then needs **+20.9 dBu** from the DSP for 61 V peak, which is marginal.
   - With the whole chain at −76 dBu and a 9 dB pad: 11.3 dB SPL per channel. At a centred listener, 2 CD channels × 2 stacks add another +6 dB.

8. **[MISSING] The floor and ceiling notches were never re-run at the K3 low-mid height (about 1.24 m on the 1.0 m sub).** Notches at 3.5 m [C]:

   | Ear height | Floor notch | Ceiling notch |
   |---|---|---|
   | 1.6 m (standing) | 173 Hz | 173 Hz (coincides with the floor notch) |
   | 0.9 m (seated) | 293 Hz | 117 Hz |
   | 0.3 m (lying) | 858 Hz | 95 Hz |

   - For standing listeners both notches fall at 173 Hz, in the middle of the kick band.
   - The effective reflecting height of the grating (2.1–2.38 m) shifts these.

9. **[CONFIRMED, with a caveat] K3 has no first null at the 400 Hz crossover (λ/2d = 1.05).** It is not lobe-free, though. Coherent LR4 sum, aligned at the room centre [C]:
   - Lying listener at 1.5 m: −2.0 dB at 400 Hz and −2.7 dB at 500 Hz with 0.41 m driver spacing.
   - −3.0 / −4.0 dB at 0.49 m spacing (woofers centred in their chamber).
   - Seated listeners: under 0.6 dB.
   - Getting 0.41 m requires mounting the woofers high in their chamber.

10. **[CONFIRMED] Fit.**
    - The low-mid chamber is 0.441 m tall inside: about 200 L gross, about 168 L net. So 110 L fits, with spare.
    - Two 100 mm ports for Fb 52 Hz are about 84 mm long.
    - The two 12" frames take 630 mm of the 664 mm internal width, so it is tight.
    - The ME464 (575 × 505 × 460 mm) fits. The DCX464 depth is [M].

11. **[UNSUPPORTED] The DCX464 response near 400 Hz is not known.** `flat()` in `integrate.py` holds 111.1 dB down to 400 Hz, but the ME464 cutoff is 300 Hz and its Keele limits are H 629 Hz / V 911 Hz. The +8.8 dB MF margin absorbs any roll-off up to 8 dB.
    - Throat distortion (Thuras) at club peaks [C]:
      - With the horn's 300 Hz cutoff: 3.2 / 5.1 / 7.3 % at 1 / 2 / 4 kHz.
      - With an 800 Hz throat flare: 1.2–2.8 %.
    - At Leq it stays under 1.3 %. Treat these as bounds only; nothing here was simulated.

12. **[ERROR, minor] Mains power.** At the needed level the tops draw 0.74 kW from the amp outputs, so **1.14 kW from the wall** at 65 % efficiency. At the limiter it is 1.69 kW [C].

13. **[UNSUPPORTED] The architect's double-count correction is overstated.** Under the architect's own half-space-to-free-field rule, the low-mid report over-states the requirement by 3.5 dB at 300 Hz, not 4.9 dB. It is 6 dB at 500 Hz and above.

14. **[UNSUPPORTED] Simulator results quoted outside their valid range.**
    - K1's 12NDL76 runs to 1 kHz in a lumped model; ka = 1 is at about 420 Hz.
    - The MEH3b dips at 600 Hz and 1.45 kHz lie above the plane-wave limit of about 570 Hz.
    - The coverage image model is used in the 125 Hz octave, which reaches below its ~110 Hz validity limit.

15. **[CONFIRMED] These checks reproduce:**
    - Floor notch 138 / 234 Hz at −10.5 dB depth.
    - Largest arrival gap: 12.0 ms (my geometry 12.5 ms) for 2-point; 15.8 ms (16.7 ms) for 4-point.
    - LR4 rejection at 45 Hz: −21 / −34 dB for crossovers at 80 / 120 Hz.
    - Sub low-pass leak −10.7 dB at 150 Hz (120 Hz crossover).
    - Doppler sideband −26.8 dB; mouth near field D²/λ = 5.1 m; 100 Hz horn mouth 0.94 m².
    - Hiss of 25 dB SPL at −70 dBu.
    - Peak voltage 179 V (12NW100, Pe 1000 W per the 00audio catalogue); HF max 133.4 dB (the 3 dB below 136.4 comes from the assumed 8 kHz roll-off, not a power convention).
    - About 4 dB less needed per top in 4-point, from three independent models.
    - The canceller conflict does not exist: the rear subs have their own ~55 Hz low-pass (sub study).

## Five solid conclusions

1. Direct-radiator mids and dome/AMT tweeters fall 3–16 dB short of the club target. Mid and HF must be horn-loaded.
2. Every 2-way top fails 2-point club use by 3–6 dB. A dedicated low-mid of at least 2×12" (Sd ≈ 1,060 cm²) is needed.
3. 4-point cuts the per-top requirement by about 4 dB (5.5 dB at 125–250 Hz). With an equal keep-out zone it is also more even (std 0.96–1.26 vs 1.6–2.0 dB).
4. Vertical pattern control below about 1 kHz is impossible in this envelope (Keele). A coincident MF/HF source (coaxial or MEH) avoids the crossover nulls that land on lying and seated listeners.
5. Compression-driver hiss needs gain-structure discipline: whole-chain noise ≤ −76 dBu before a 9–10 dB autoformer pad.

## My recommendation

- **Top:** keep the K3 topology.
  - **Low-mid:** 2× B&C 12NW100 side by side, mounted high, in a vented chamber of at least 110 L net, Fb about 52 Hz. The spare ~50 L is unsimulated.
  - **Mid/high:** B&C DCX464 on the ME464.
  - **Crossovers:** LR4 at 100–120 Hz, 400–500 Hz and 4 kHz.
  - **Stack:** a 1.00 m top on the 1.0 m sub, bolted, with the sub rotated to match.
- **Amps:** 2.0 kW @ 8 Ω per 12" channel. The CD channels need whole-chain noise ≤ −76 dBu plus a 9 dB autoformer pad.
- **Layout:** 2-point K3 has effectively 0 ± 3 dB of headroom. So I would build all four corners with tops that carry 100 Hz upward (four K3s, or rear tops with the same low-mid, not high-passed at 150 Hz). Run them by preset:
  - **Club:** rears at −6 dB and ≤ 5 ms.
  - **Ambient:** rears off, or at −10 dB / 10 ms.
  - Mark a 1 m keep-out at each stack face.
- **If budget forces 2-point:** cross at 120 Hz and cap club nights at about 100–101 dBA.

```json CHART_DATA
{"CHART_DATA":{
"evenness_keepout_common_mask":[{"label":"R0 2pt","std":2.12,"p95_p5":6.7,"hot":6.46,"area_m2":19.44},{"label":"R0 4pt","std":1.9,"p95_p5":5.7,"hot":10.49,"area_m2":19.44},{"label":"R1.0 2pt","std":2.01,"p95_p5":6.2,"hot":6.27,"area_m2":18.0},{"label":"R1.0 4pt","std":1.26,"p95_p5":4.9,"hot":4.02,"area_m2":18.0},{"label":"R1.5 2pt","std":1.62,"p95_p5":5.0,"hot":4.05,"area_m2":14.88},{"label":"R1.5 4pt","std":0.96,"p95_p5":3.5,"hot":1.7,"area_m2":14.88}],
"K3_lowmid_margin_dB":[{"label":"2pt (architect)","value":1.4},{"label":"2pt, 1.6 kW amp","value":0.4},{"label":"2pt fc80","value":0.8},{"label":"2pt fc120","value":2.6},{"label":"hybrid (architect)","value":3.9},{"label":"hybrid, fills HP150","value":2.2},{"label":"4pt","value":6.9}],
"K3_lowmid_V_need_per_octave_2pt":[{"label":"125 Hz","value":121.4},{"label":"250 Hz","value":89.1},{"label":"500 Hz","value":24.3}],
"K3_notch_Hz_d3p5":[{"label":"ear 1.6 floor","value":173},{"label":"ear 1.6 ceiling","value":173},{"label":"ear 0.9 floor","value":293},{"label":"ear 0.9 ceiling","value":117},{"label":"ear 0.3 floor","value":858},{"label":"ear 0.3 ceiling","value":95}],
"K3_xover_sum_lying_1p5m_dB":{"freq_Hz":[315,400,500,630],"spacing_0.41":[-0.9,-2.0,-2.7,-2.1],"spacing_0.49":[-1.2,-3.0,-4.0,-2.8]},
"hiss_DCX_MF_1p5m_dBSPL":[{"label":"DSP-90+32dB amp, pad9","value":29.4},{"label":"chain -76 dBu, pad9","value":11.3},{"label":"same, 2 stacks x 2 CD ch","value":17.3}],
"throat_D2_pct_club_peak":{"freq_Hz":[1000,2000,4000],"fc300":[3.2,5.1,7.3],"fc800":[1.2,1.9,2.8]},
"mains_kW_tops_2stacks":[{"label":"amp out at need","value":0.74},{"label":"wall at need","value":1.14},{"label":"wall at limiter","value":1.69}]
}}
```