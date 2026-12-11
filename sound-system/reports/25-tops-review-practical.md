# Adversarial review of the architect's tops recommendation

**Files**
- Scripts: `/private/tmp/claude-501/s/233873943112/scratchpad/tops/reviewer/sensitivity.py` and `/private/tmp/claude-501/s/233873943112/scratchpad/tops/reviewer/checks.py`.
- Outputs: `/private/tmp/claude-501/s/233873943112/scratchpad/tops/reviewer/sensitivity.json` and `/private/tmp/claude-501/s/233873943112/scratchpad/tops/reviewer/checks.json`.
- `sensitivity.py` runs the architect's `integrate.py` unchanged, only swapping in different assumptions. It also adds two 2-way tops the architect left out: K6 (2×10NDL88 with a DE980TN) and K7 (2×12NW100 with a DE980TN).

**Labels:** [C] computed, [S] simulated, [DS] datasheet, [M] from memory.

## Findings

1. **[UNSUPPORTED] The requirement stacks four worst-case choices on top of each other.** They are: the top of the 100–103 dBA range, the top of the 12–15 dB crest range, the [M] club tilt of +6 dB at 250 Hz, and the worst seat as the design point. Margins under alternative assumptions [C, 2-point]:

   | Assumption | K3 | K5 | K6 | K7 |
   |---|---|---|---|---|
   | Architect's (103 dBA, 15 dB crest) | +1.4 | −3.4 | −1.5 | +0.2 |
   | Tilt +4/+3 instead of +6/+6 | +3.2 | −2.2 | 0.0 | +1.5 |
   | 103 dBA + 12 dB crest | +4.4 | −0.4 | +1.5 | +3.2 |
   | 100 dBA + 12 dB crest | **+7.4** | **+2.6** | **+4.5** | **+6.2** |

   "Every 2-way fails 2-point" therefore holds only at the worst corner of the brief's range. Also, 103 dBA at the far seat implies about 109 dBA at the nearest listeners (+5.9 hot spot plus about 3.5 dB from minimum to mean). That is above common venue limits; WHO's 100 dBA is [M]. **Correction:** operate at about 100 dBA mean and treat the extra capability as headroom.

2. **[CONTRADICTION] The 3-way vs 2-way comparison mixes two variables: number of bands and number of cones.** K7 is a 2-way with two 12" cones, and its 2-point margin is +0.2 against K3's +1.4. So the 3-way buys only 1.2 dB of headroom. Going from one cone to two buys about 5 dB. The 3-way is still justified, but by coherence, not SPL:
   - The 2-way crossover at 1 kHz gives −16.9 dB at a lying ear 1.5 m away; K3 gives −2.1 dB [C].
   - Two side-by-side 12" cones at ±41° are −14.8 dB at 700 Hz and −7.9 dB at 1 kHz, but only −3.1 dB at 400 Hz [C].
   - Doppler distortion is −27 dB for the 2-way vs −37 dB for the 3-way.

   The right conclusion stands; the stated reason is wrong.

3. **[CONTRADICTION] "At 80 Hz the low-mid excursion margin goes negative."** The low-mid report's data gives LM8 (2×12NW100, vented) +4.1 dB at 80 Hz. Only the single-12" and 2×10" options go negative. A 120 Hz crossover adds +1.2 dB to K3 (+1.4 → +2.6) [C].

4. **[CONTRADICTION] Hiss.** The architect says he designs for the worst-case chain (DSP −90 dBu, amp gain 32 dB), then quotes the amp-only figure of about 10 dB SPL. With a 9 dB pad, that same chain still gives **≈29 dB SPL at 1.5 m** [C].
   - Hiss at 1 m is roughly the SPL at DSP full scale minus the chain's dynamic range, and that difference is what has to be specified.
   - DCX464 HF section, chain dynamic range 110 dB [C]:
     - Full scale at the thermal limit (51 V): 21.5 dB SPL at 1.5 m.
     - Full scale at 1.5× the club need (15 V): 10.9 dB SPL.
   - **Spec:** chain dynamic range ≥115 dB, and gain set so that DSP clip sits about 3.5 dB above the club need, not at the driver's thermal limit.

5. **[UNSUPPORTED] The +9.8 dB 4-point hot spot is partly an artifact of how the listening area was drawn.** It runs to y = 5.0 m, about 0.25 m from the rear sources. The front sources, by contrast, sit about 1 m or more from its front edge. With a symmetric exclusion (y ≤ 4.5 m), the HF report's own numbers favour 4-point:

   | Layout | Std | Range |
   |---|---|---|
   | 4-point | 1.44 dB | 9.1 dB |
   | 2-point | 2.09 dB | 10.5 dB |

   The real cost of 4-point is about 3 m² kept clear (0.5 × 6.2 m, 17% of the listening area).

6. **[MISSING] Crowd shadowing.** The HF centre is at 1.6–1.75 m, which is standing ear height. In 2-point club mode, 30–60 standing people put 3–5 rows of heads between the stacks and a listener at y = 4–5 m. Every model here assumes an empty room, which biases the result toward 2-point. The excess attenuation is several dB at 1–4 kHz [M]. This is the decisive unknown for club mode, and it must be measured with a crowd.

7. **[UNSUPPORTED] The localisation argument.** 2-point has a clean stereo zone of 1.8 m², about 10% of the listening area. What 2-point actually buys is sound arriving from the front, not stereo for most listeners.

8. **[ERROR] Weight.** The top weighs about **82 kg** [C], not 65–75 kg:
   - Panels: 47 kg [C, assuming 680 kg/m³ birch].
   - 2× 12NW100: 16.4 kg (8.2 kg each [DS](https://bcspeakers.com/en/products/lf_driver/12/8/12NW100)).
   - DCX464: 3.64 kg [DS](https://bcspeakers.com/en/products/coaxial_hf/1.4/8/DCX464).
   - ME464 horn: 4.8 kg.
   - Bracing: about 10 kg.

   Lifting 82 kg onto a 1.0 m sub in a corner under a 2.10 m clearance is a safety problem. **Fix:** split the top into a 0.42 m low-mid box (about 174 L gross, so 110 L net fits) and a 0.58 m horn box, and strap the stack to the wall.

9. **[MISSING] Amplifier and DSP cost, and their noise spec.** Per K3 stack you need 2 × ≈1.46 kW sine at 8 Ω, ≈233 W, and ≈50 W, plus the sub channels. None of this is in the €3.68k. Amplifiers plus DSP probably cost at least as much as the drivers [M]. Cheap DSP amplifiers conflict with finding 4.

10. **[MISSING] Sourcing and service in Taiwan.** Nobody checked availability, lead times or import duty.
    - The DCX464 is single-source and has two diaphragms; stock spare kits.
    - The ME464 ($780, Parts Express) is about 39% of K3's driver-plus-wood cost.

11. **[CONFIRMED] DCX464 at 400 Hz is within spec.** The datasheet recommends a 300 Hz MF crossover. Its page does not say which horn the 111.1 dB sensitivity was measured on, but the +8.8 dB MF margin absorbs that uncertainty. MF distortion at club level still needs measuring.

12. **[CONFIRMED] Rejecting K2 (the stacked mid horn) was fair.** It gives −10.1 dB at a lying ear 1.5 m away [C]; the horn report says −15 dB. The 70×55 vs 90×60 penalty is about +0.2 dB std and about +0.9 dB more MF/HF demand. That is harmless.

13. **[CONFIRMED] Power compression is minor.** At 15 dB crest, the average power per 12NW100 is about 12% of its 1000 W rating [DS], which is about 0.5 dB of compression [M].

## Five solid conclusions

1. Direct-radiating mids and dome tweeters cannot meet club levels. K0 is −3.4 dB even in 4-point. A compression driver is needed from about 400 Hz up.
2. A coincident MF/HF (coaxial) driver, crossed to the cones at 400 Hz or below, is the only arrangement that avoids crossover nulls on near, lying listeners (−2 dB vs −10 to −17 dB).
3. Two low-mid cones per top, not the number of ways, is the headroom lever.
4. 4-point cuts the demand on each top by about 4–5 dB. With a fairly drawn listening area it is not less even than 2-point. Its costs are front localisation and about 3 m² of floor.
5. The vertical pattern barely matters here (≤0.3 dB). Use about 90° horizontal from a compact point source.

## Recommendation

Use K3, split into two boxes:
- **Lower box:** 2× B&C 12NW100 in 110 L net, vented at about 52 Hz.
- **Upper box:** DCX464 on an ME464 horn.
- **Crossovers:** LR4 at 110 Hz (try 120 Hz), 400 Hz and 4 kHz.
- **Subs:** the 1.0 m sub variant, giving a 2.0 m stack.
- **Level and gain:** operate at about 100 dBA mean, which leaves about +7 dB of margin. Set gain so DSP clip is about 3.5 dB above the club need, with a chain dynamic range of at least 115 dB.

Start with 2-point mains, and wire and size the amplifiers for rear positions from day one.

Build **one** top first, then measure in the room:
- polars;
- 100 Hz alignment with the subs;
- hiss at 1.5 m;
- MF distortion at 400–600 Hz;
- crucially, HF loss at y = 4–5 m **with a standing crowd**.

Decide on the rear tops only after that crowd test. If shadowing is above about 4 dB, buy two more identical K3s for 4-point or hybrid use (rear 0–6 dB down, ≤5 ms, high-passed at 150 Hz or above, rear 0.5 m kept clear). If not, the cheaper K5 fills are fine.

```json CHART_DATA
{"CHART_DATA":{
"margin_sensitivity_2pt_dB":{"scenarios":["architect 103/15 tilt6","tilt +4/+3","103/12","100/12","xo 120 Hz","tilt+4/+3 & xo120"],
"K3":[1.4,3.2,4.4,7.4,2.6,4.5],"K2":[1.9,3.7,4.9,7.9,3.3,5.3],"K4":[-0.6,1.0,2.4,5.4,-0.6,1.0],"K5":[-3.4,-2.2,-0.4,2.6,-2.8,-1.6],"K6_2x10NDL88_2way":[-1.5,0.0,1.5,4.5,-0.5,1.0],"K7_2x12NW100_2way":[0.2,1.5,3.2,6.2,1.1,2.3],"K1":[-5.7,-4.1,-2.7,0.3,-4.7,-3.1],"K0":[-6.5,-6.9,-3.5,-0.5,-6.5,-6.9]},
"margin_4pt_dB_architect_basis":[{"label":"K3","value":6.9},{"label":"K7","value":5.1},{"label":"K6","value":3.7},{"label":"K5","value":1.4}],
"crossover_sum_dB_near_listeners":[{"label":"K3 coax xo400 0.41m","lying_1.5m":-2.1,"seated_1.5m":-0.3,"lying_3m":-0.4,"standing_5m":-0.3},{"label":"2-way 12in+horn xo1k 0.35m","lying_1.5m":-16.9,"seated_1.5m":-1.3,"lying_3m":-2.0,"standing_5m":-1.5},{"label":"K2 stacked mid/CD xo1k 0.30m","lying_1.5m":-10.1,"seated_1.5m":-1.8,"lying_3m":-1.4,"standing_5m":-1.3}],
"pair_12in_side_by_side_at_41deg_dB":{"freq_Hz":[200,300,400,700,1000],"dB":[-0.7,-1.6,-3.1,-14.8,-7.9]},
"hiss_HF_DCX464_1p5m_dBSPL":[{"label":"full scale at thermal limit, DR110","value":21.5},{"label":"full scale 1.5x need, DR110","value":10.9},{"label":"full scale 1.5x need, DR115","value":5.9},{"label":"historian chain + 9 dB pad (MF)","value":29.4}],
"layout_fair_LA_y_le_4p5":[{"label":"2pt 90x60","std":2.09,"range":10.5},{"label":"4pt 90x60","std":1.44,"range":9.1}],
"top_weight_kg":[{"label":"panels","value":47.1},{"label":"bracing","value":10},{"label":"2x12NW100","value":16.4},{"label":"DCX464","value":3.64},{"label":"ME464","value":4.8},{"label":"total","value":81.9}]
}}
```