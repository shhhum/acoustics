# Report 42 — Physics review of reports 38–41 (short front horn on the 12-inch low-mid pair)

Date: 2026-12-10. Author: Claude (Fable 5.2) agent, adversarial physics reviewer of follow-up 6. Owner: shhhum.
Scripts and outputs: `scripts/followup6/review/` — `review_model.py` → `review_model_out.txt`, `review_model_results.json`;
`review_geometry.py` → `review_geometry_out.txt`. numpy only; none of the analysts' code is imported.

**Nothing is measured.** Tags: [C] computed here, [DS] datasheet, [M] textbook relation.
**This review overrides reports 38–41 where they differ.** I did not edit them.

Words used: *on-axis gain* = extra level straight in front, horn minus flat baffle, same volts. *Power gain* = extra
sound summed over all directions. *Headroom* = spare dB before the study's voltage/heat rule or the 9 mm cone-travel
limit is reached at club level.

## 1. Corrections (numbered; the right number is given)

1. **Report 38, verdict item 5 and table 2.3: "the horn adds no sound power at 400 Hz (−1.0 to +0.6 dB); the
   on-axis gain there is beam narrowing only." Wrong.** The script turned the two cones and the two mouths into
   equal-area circles to get the beam narrowing. That gives +1.9 dB of narrowing at 400 Hz. With the real shapes
   (two 12-inch cones 0.335 m apart; two 0.33 × 0.40 m mouths) it is **+1.2 dB** [C] — report 40 found +1.0 dB.
   Power gain at 400 Hz is **+0.8 / +2.0 / +2.7 / +2.6 / +1.7 dB** for 0.05 / 0.10 / 0.15 / 0.20 / 0.30 m depth [C].
   About two thirds of the on-axis gain at 400 Hz is real power in the model. Report 39 (+2.5 dB at 0.15 m) was right.
2. **Report 38, verdict ("not a way to buy headroom") and rule 5 ("the gain is in sound per volt, not in excursion
   headroom"). Contradicts report 39; report 39 is right inside the model.** For the same loudness the amplifier
   voltage *and* the cone travel both fall by the gain. My numbers [C]:

   | Depth | Voltage/heat headroom | Cone-travel headroom | Report 39 |
   |---|---|---|---|
   | 0.05 m | +0.7 dB | +0.3 dB | +0.7 / +0.3 |
   | 0.10 m | +1.4 dB | +0.6 dB | +1.4 / +0.7 |
   | 0.15 m | +2.1 dB | +1.0 dB | +2.1 / +1.0 |
   | 0.20 m | +2.9 dB | +1.5 dB | +2.9 / +1.5 |
   | 0.30 m | +4.3 dB | +2.5 dB | +4.2 / +2.5 |

   These are upper bounds (see section 5). If the real gain is half the modelled dB, 0.10 m gives **+0.7 dB** and
   0.15 m **+1.1 dB** [C]. So the honest statement is: *0.10 m moves the limit by 0.7 to 1.4 dB; "at least 1 dB"
   is not secured below about 0.15 m.*
3. **Report 41, verdict item 1 and table 2.2: "the most this area ratio can add is +3.7 dB, and only above the
   quarter-wave frequency (860 / 430 / 290 Hz), that is at or above the hand-over." Not a bound.** The gain is a
   spring-and-mass resonance (air in the horn against the air load at the mouth) and sits far *below* the
   quarter-wave frequency: 0.30 m gives **+7.7 dB at 207 Hz**, 0.20 m +5.7 dB at 265 Hz, 0.15 m +4.5 dB at about
   300 Hz [C; reports 38 and 39 agree]. 10·log(mouth ÷ cone area) is where the on-axis gain settles at high
   frequency, not a ceiling. The gain is inside the 100–400 Hz band, not above it. The same error is in the
   "+8.6 dB bound" of section 7 (sideways horn).
4. **Report 38, table 2.2: "0.94 m² mouth for 100 Hz (speaker against one wall)". Mislabelled.** 0.94 m² is the
   free-space figure. Against one large surface it is **0.47 m²** (README Addendum 4, report 41); 0.12 m² for
   200 Hz; 0.03 m² for 400 Hz [M, C]. Likewise 38's "one wavelength round: 186 Hz as a pair" is free space; against
   one surface it is **133–137 Hz**. This is why 38 says the mouth is too small and 41 says "the mouth is adequate
   to about 135 Hz". 41 is right for a stack against walls. The missing thing is depth, not mouth.
5. **Report 39, verdict item 4 and section 2B: "the Altec is roughly 0.4–0.6 m deep … gives +5 to +8 dB from
   125 Hz upward" (from memory). Too generous.** The Altec drawing found by report 38 says **0.36 m deep, mouth
   0.375 m²** [DS]. A horn of that size on each 12-inch gives +2.2 dB at 100 Hz, +3.6 dB at 125 Hz and +5 to +6 dB
   only from 160 Hz up [C]. "+5 to +8 dB from 125 Hz" needs 0.45–0.60 m of depth — deeper than the Altec. This
   agrees with report 38 (the Altec is a horn above about 150–200 Hz). Reports 40 and 41 also quote Altec sizes from
   memory; use report 38's drawing figures (ratio 4.4, not 4.2).
6. **Report 40, verdict item 5 ("the one real cost"): "the low-mid centre drops from 0.41 m to 0.525 m below the
   horn centre; the dip for a lying listener at 1.5 m grows from −1.9 to −3.3 dB at 400 Hz". Overstated about
   three times.** The 12NW100 frame is 319 mm [DS] in a chamber 384 mm tall inside. The cone centre can sit only
   **32 mm** above the box centre. With report 40's own horn height the as-built spacing is **0.49 m**, not 0.41 m.
   The waveguide therefore costs **−2.9 → −3.3 dB at 400 Hz (0.4 dB)** and −4.8 → −5.6 dB at 500 Hz [C]. Report 40's
   own table lists "cones centred (0.49 m)" and "mouth centred (0.525 m)" as two rows; they are the same height.
   - **Side finding for the lead (outside this follow-up):** the recorded 0.41 m and the dip of −1.9 / −2.5 / −3.2 dB
     at 400 / 450 / 500 Hz (reports 24 and 36, Addendum 6) cannot be built with this driver in a 0.42 m box. Best
     case 0.44–0.47 m (horn mouth resting on the floor of its own box): **−2.2 to −2.6 dB at 400 Hz** [C]. Report 40
     noticed this ("0.47–0.49 m") but still used 0.41 m as the baseline.
7. **Beamwidth at 400 Hz: reports 38 and 40 disagree on the baseline (109° vs 103°).** Report 40 used cone centres
   0.35 m apart; two 319 mm frames in a 664 mm face force **0.332–0.341 m**, which gives **106–110°** [C]. Mouths
   that actually fit (two 0.323 × 0.384 m cells, or one 0.664 m mouth) give **100–102°**. The change at 400 Hz is
   **about −8° (range −4° to −10°)**. Report 40's beamwidth control was run at 0.335 m and its analysis at 0.35 m,
   so the control was not at the analysis geometry.
8. **Reports 38, 39 and 40 use a mouth of 0.33 × 0.40 m per driver. It does not fit.** The face is 0.664 × 0.384 m
   inside (report 41). The cell is 0.323 × 0.384 m; mouth ÷ cone area is **2.34, not 2.5**. Effect on the results:
   under 0.3 dB on gains; headroom unchanged (+1.39 / +2.14 / +4.38 dB at 0.10 / 0.15 / 0.30 m) [C].
9. **Spare volume in the box: 64 L (reports 38, 40), 42 L (39), 48 ± 10 L (41).** 64 L is gross minus net with no
   allowance for drivers, ports and braces. Use **42–48 L**. A horn 0.15 m deep (27–31 L) fits; 0.20 m (37–42 L)
   uses all of it; 0.30 m (55–63 L) does not fit.
10. **Port size: report 39 says two 140 mm ports (0.031 m²); report 41 says 2 × 100 mm (0.0157 m²).** Report 19
    says 100 mm. Report 39's "ports no longer fit on the front" still holds; its port-volume allowance (7.5 L) is
    larger than report 41's 4 L for the same reason.
11. **Wall angles differ in definition.** Report 38 gives the full angle between opposite walls measured from the
    260 mm cone (39° / 70° at 0.10 m). Report 41 gives the angle of one wall measured from the 281 mm cut-out
    (12° / 27°). Same geometry; do not compare the two tables directly.
12. **All four reports quote the +1.4 dB club margin as the starting point.** Report 39's own pipeline finding
    (confirmed below) makes that about **+3.5 dB**. Report 39 says so; reports 38, 40 and 41 do not carry it.

## 2. What I re-derived (the five questions in the brief)

| Question | My result [C] | Reports |
|---|---|---|
| (a) Below what frequency is the on-axis gain under 1 dB? | 0.05 m: **203 Hz**. 0.10 m: **139 Hz**. 0.15 m: **112 Hz**. 0.20 m: **97 Hz**. 0.30 m: **79 Hz** | 39: 213 / 142 / 113 / 97 / 80 Hz. **Confirmed.** |
| (b) Gain at 315 / 400 Hz | 0.10 m: **+3.1 / +3.0 dB** on axis, +2.5 / +2.0 dB power. 0.15 m: **+4.4 / +3.7**, power +3.8 / +2.7. 0.30 m: +3.7 / +2.6, power +3.1 / +1.7 | 39: +3.1 / +2.8, +4.3 / +3.2, +3.0 / +2.2. **Confirmed** (within 0.5 dB). 38's on-axis figures are 0.5–0.9 dB lower at 400 Hz (no air volume in front of the cone; with none I get +2.5). 38's power figures are wrong (correction 1). |
| (c) Does the headroom limit move? | Yes in the model: voltage/heat +1.4 dB at 0.10 m, +2.1 dB at 0.15 m. Travel +0.6 / +1.0 dB. The limit stays the voltage rule; largest travel stays at 101–111 Hz | 39 **confirmed** within 0.15 dB. 38's "no" **corrected** (correction 2). |
| (d) Beamwidth change at 400 Hz | **106–110° → 100–102°**, about −8°. Vertical: no −6 dB point either way. Beam narrowing (directivity index) +1.0 to +1.2 dB | 38: 109 → 99°. 40: 103 → 97–99°. **Corrected** baseline (correction 7); the conclusion "no useful pattern control" is **confirmed**. |
| (e) Triangular sub base and its standing waves | Legs 1.422 m, face 2.011 m, depth 1.006 m; saves 0.50 m² and 0.42 m per corner. Undivided 128.5 / 181.7 / 186.2 Hz; each half 185.2 / 186.2 Hz; present box 186.2 Hz. A finite-element check gives 128.5 / 181.7 / 256.9 Hz. The 128 Hz wave has zero pressure on the centre line. Overhang of the low-mid box 62 mm | 41 **confirmed in full.** |

Extra numbers behind the table:

- Flat baffle at a real 2.83 V, 100–500 Hz in third-octaves: 98.4 / 99.2 / 100.4 / 101.5 / 102.3 / 102.5 / 101.9 /
  100.7 dB (report 39: 98.4 / 99.3 / 100.5 / 101.6 / 102.4 / 102.5 / 101.8 / 100.6).
- Full on-axis gain rows, 100 / 125 / 160 / 200 / 250 / 315 / 400 / 500 Hz:
  - 0.10 m: +0.5 / +0.8 / +1.3 / +1.9 / +2.6 / +3.1 / +3.0 / +2.7 dB
  - 0.15 m: +0.8 / +1.3 / +2.1 / +3.1 / +4.1 / +4.4 / +3.7 / +3.2 dB
  - 0.30 m: +2.0 / +3.4 / +5.8 / +7.7 / +6.4 / +3.7 / +2.6 / +3.6 dB
- Hand estimate (three lumped elements): resonance near 272 / 226 / 170 Hz for 0.15 / 0.20 / 0.30 m against
  302 / 265 / 207 Hz from the full solution; gain at 100 Hz +1.3 / +1.9 / +3.7 dB against +0.8 / +1.1 / +2.0.
  The hand estimate is crude (about 15–20 % low in frequency, so it reads high in gain) but shows the mechanism:
  a resonance of the air in the horn, not horn loading.
- Mouth at the edge of a small box instead of a large wall (radiation resistance halved, air mass −28 %):
  headroom +1.3 dB (0.10 m) and +2.0 dB (0.15 m). Same finding as report 39.

## 3. Controls: did each report reproduce its control, and was it the right control?

| Report | Reproduced? | Right control? |
|---|---|---|
| 38 | Yes, all seven. The first failure of the textbook check was found, explained and fixed | Mostly. The report 27 "flare 300 mm" row is a same-method control (one 1-D chain against another): it proves the code, not the physics. It is the confirmed flare table, not the wrong-reference grille table that report 31 struck out. No control covered the power-gain step, which is where the error is (correction 1) |
| 39 | Yes, but only at 2.258 V, not at the labelled 2.83 V. The analyst stopped, found the cause and reported it. Good practice | Yes. Plus a cross-check against the simulator for two horn cases |
| 40 | Yes, all five | Partly. The beamwidth control was at 0.335 m spacing; the analysis used 0.35 m. The crossover-dip control reproduces a recorded figure (0.41 m) that the geometry does not allow (correction 6) |
| 41 | Yes, twelve of twelve; I re-computed all of section 6 | Yes for geometry. The one acoustic statement (the "bound") had no control and is wrong (correction 3) |

**My own control (run first, `review_model_out.txt` sections 0–1):**

- Patch radiation sum against the exact piston formula: resistance within 0.4 % at 400 Hz, reactance 4–5 % low.
- Exact conical-horn solution against 2000 slices: equal to four decimals.
- Flush pair at 2.258 V: 99.08 dB mean (recorded 99.1). At a real 2.83 V: 101.04 dB.
- Study headroom rule: +1.52 dB voltage (recorded +1.4), +5.71 dB travel at 114 Hz (recorded +5.7).
- Recorded crossover dip at 0.41 m: −1.9 / −2.5 / −3.2 dB reproduced.

**Report 39's pipeline finding — confirmed.** Three independent lines:

1. My model matches the recorded "per 2.83 V" curve at 2.258 V and is 2.0 dB above it at 2.83 V.
2. One 12NW100 at 2.83 V is 96.4 dB by the textbook formula; B&C lists 96 dB [DS]; the recorded curve peaks at 94.6 dB.
3. The simulator manual, read by me: "The voltage corresponding to the power setting and the effective DC
   resistance of the wired driver load: V = √(P × R)" (https://simulator.00aud.io/docs/reference/controls#input-power).

With a real 2.83 V the club margin of the flush pair is **+3.5 dB, not +1.4 dB** [C]. The lead should confirm it in
the app (read the "Load voltage" field) and then amend the recorded sensitivities of every direct radiator. That is
worth more than any horn that fits.

**Withdrawn report 36 numbers.** I searched reports 38–41 for the withdrawn figures (+1.6 dB excursion margin;
"raise the crossover to 450–500 Hz"; lowest crossover 500 / 630 / 710 / 400 Hz; the 5–19 dB hole; +0.9 dB demand;
111.1 dB mid sensitivity; report 34's evenness). **None is used.** Report 40 uses the pair beamwidth, the lying-listener
dip and the −0.2 dB margin at 630 Hz, which all survived review 37. (38's "−1.6 dB cone travel" is an unrelated number.)

## 4. Every headline claim

| # | Claim | Verdict |
|---|---|---|
| 38-1 | Altec 828: mouth 0.724 × 0.518 m, 0.36 m deep, one 15-inch, crossed at 500–900 Hz | Not re-checked (source documents not re-opened). Taken as the best figure available; it has a drawing behind it |
| 38-2 | We have less mouth for two cones than Altec for one | CONFIRMED (0.248 m² that fits, against 0.375 m²) |
| 38-3 | No pattern control below 400 Hz; 109° → 99° at 400 Hz | CONFIRMED in kind; CORRECTED to 106–110° → 100–102° |
| 38-4 | One resonance peak; +2.7 dB (0.10 m) to +8.1 dB (0.30 m); +0.6 to +2.6 dB at 100 Hz | CONFIRMED within 0.6 dB (+3.1 to +7.7; +0.5 to +2.0 at 100 Hz). The 0.10 m case is a plateau, not a peak |
| 38-5 | No sound power added at 400 Hz | CORRECTED: +0.8 to +2.7 dB (correction 1) |
| 38-6 | Cone travel per volt hardly changes | CONFIRMED as stated; the conclusion drawn from it is CORRECTED (correction 2) |
| 38-7 | Two horns or one shared mouth: the same | CONFIRMED (true by construction in a 1-D model; real-shape radiation differs by 0.1 dB) |
| 38-8 | One 12-inch in a full-width horn is 4 dB quieter at 100 Hz than the pair | Not re-run. Plausible: −6 dB for the missing driver plus about +2 dB of gain |
| 38-9 | Mouth rules table (0.94 m² "against one wall") | CORRECTED: 0.47 m² (correction 4) |
| 38-10 | Keele's measured horn; Altec 200 Hz peak; forum gain figures | UNSUPPORTED by anything I could check; the report labels them correctly as weak |
| 39-1 | Limit is the voltage rule; 117 of 149 V in the 100–177 Hz part; travel 4.7 mm at 114 Hz | CONFIRMED (117 / 91 / 22 V; 4.66 mm at 114 Hz) |
| 39-2 | Gain and headroom table by depth | CONFIRMED within 0.15 dB — as model upper bounds |
| 39-3 | "Moves the limit by 1 dB from about 0.10 m" | CORRECTED: 0.7–1.4 dB at 0.10 m; 1 dB is secured only from about 0.15 m (correction 2) |
| 39-4 | Ripple 4.1 dB → 6.7–7.8 dB | CONFIRMED (4.1 → 6.7 dB at 0.10 m by my rows) |
| 39-5 | Flare law and throat squeeze do not matter | Not re-run. Consistent with the lumped picture (only air volume and mouth mass count) |
| 39-6 | A bigger mouth at the same depth removes the loading gain | Not re-run. Plausible by the same picture |
| 39-7 | Altec-size horn gives +5 to +8 dB from 125 Hz | CORRECTED: true only for 0.45–0.60 m depth; at the drawn 0.36 m it is +3.6 dB at 125 Hz (correction 5) |
| 39-8 | 42 L spare; horn fits to 0.15–0.20 m | CONFIRMED against 41 (48 ± 10 L); 38 / 40's 64 L CORRECTED |
| 39-9 | Simulator curves are at 2.26 V; margin is +3.5 dB | CONFIRMED (section 3) |
| 40-1 | 103° as built, 97–99° with waveguide at 400 Hz; 167 / 143 / 150° at 315 Hz | Reproduced exactly at its own geometry (103 / 97 / 99°; 166 / 143 / 150°). Geometry CORRECTED (correction 7) |
| 40-2 | No vertical −6 dB point to 500 Hz | CONFIRMED |
| 40-3 | Directivity index +0.1–0.3 dB at 100–200 Hz, +1.0 dB at 400 Hz | CONFIRMED (+0.1 / +0.3 / +1.0 dB) |
| 40-4 | Depth changes the pattern by under 2° | Not re-run (my mouth field is flat). Plausible below the first cross-mode |
| 40-5 | Delay figures and the loss if the old delay is left in (−0.6 / −2.6 / −6.9 dB) | CONFIRMED by hand |
| 40-6 | Mouth centre drops 0.41 → 0.525 m; dip −1.9 → −3.3 dB | CORRECTED: 0.49 → 0.525 m; −2.9 → −3.3 dB (correction 6) |
| 40-7 | Listener and room-level changes (≤ 0.7 dB; ≤ 0.04 dB evenness) | Not re-run. Immaterial either way |
| 41-1 | Frame 319 mm; cell 323 × 384 mm; ratio 2.34 | CONFIRMED (arithmetic; datasheet figure not re-opened) |
| 41-2 | "+3.7 dB ceiling, only above the quarter-wave frequency" | CORRECTED: not a ceiling and not the right frequency (correction 3) |
| 41-3 | 48 L slack; fixed horn to 200 mm fits; 300 mm needs +67 to +129 mm | CONFIRMED in size (slack agrees with 39) |
| 41-4 | Ratio 4 needs a 0.68 m box, stack 2.23 m | CONFIRMED (0.640 m mouth, 0.676 m box, 2.231 m) |
| 41-5 | Triangular base arithmetic; must stay split; 128 Hz / 185 Hz; 62 mm overhang; 1.6 L chamfer | CONFIRMED in full, including the crossover attenuation (7.3–11.4 dB at 128 Hz; 16.5 dB or more at 185 Hz) |
| 41-6 | Service, guard, cost, weight | Judgement and guesses; not checkable by physics. Reasonable |
| 41-7 | Sideways horn on the 2.0 m platform, "bound +8.6 dB" | UNSUPPORTED (unsimulated, and the bound is the same error as 41-2). The rear-chamber figures (74 Hz, Q 0.35) are right |

## 5. Contradictions between the four reports, and how they resolve

| Topic | Who says what | Resolution |
|---|---|---|
| Does it buy headroom? | 38: no. 39: +1.4 dB at 0.10 m. 41: defers | 39's numbers are right in the model; 38's "no" rested on the wrong power figure. Real value 0.7–1.4 dB at 0.10 m |
| Power gain at 400 Hz | 38: −1.0 to +0.6 dB. 39: +2.5 dB (0.15 m) | 39 is right (+2.7 dB here) |
| Where the gain sits | 41: only above 290–860 Hz. 38, 39: peak at 200–313 Hz | 38 and 39 are right |
| Is the mouth big enough? | 38: no (needs 0.94 m² at 100 Hz). 41: yes, to about 135 Hz | 41 is right; 38 used the free-space figure |
| Altec size | 38: 0.36 m deep, ratio 4.4 [drawing]. 39: 0.4–0.6 m deep [memory]. 41: ratio 4.2 [memory] | Use 38 |
| Pair beamwidth at 400 Hz | 38: 109°. 40: 103° | 106–110° (spacing 0.332–0.341 m) |
| Mouth per driver | 38, 39, 40: 0.33 × 0.40 m. 41: 0.323 × 0.384 m | 41 is right |
| Spare volume | 38, 40: 64 L. 39: 42 L. 41: 48 L | 42–48 L |
| Ports | 39: 2 × 140 mm. 41: 2 × 100 mm | 100 mm (report 19) |
| Cone height | 40: 0.41 m as built. 41: only 65 mm of height spare in total | 0.41 m is not buildable; the waveguide costs 32 mm |
| Starting margin | 38, 40, 41: +1.4 dB. 39: +3.5 dB | +3.5 dB, pending the lead's check in the app |

## 6. Method

- **Radiation and directivity.** The radiating face (two cones, two mouths or one mouth) is cut into patches of
  about 2 cm in a large flat wall. The pressure each patch puts on every other patch is summed (Rayleigh integral).
  One matrix gives the air load on the face including the neighbour's help, the far-field pattern, and the
  directivity index, for the real shapes. The analysts used equal-area circles or closed-form patterns.
- **Horn.** Exact spherical-wave solution of a straight-sided (conical) horn, solved per frequency for the outgoing
  and the reflected wave. The analysts used 150–240 thin slices. Plus a three-element hand estimate.
- **Driver and box.** Ordinary lumped model; 12NW100 values re-typed from the datasheet figures (Re 5.1 Ω,
  Le 1.9 mH, Bl 28 T·m, moving mass 119 g, compliance 0.1124 mm/N, loss 9.04 N·s/m, cone 531 cm²); 55 L per driver,
  52 Hz, leak Q 7; 1.2 L of air in front of the cone, as report 39.
- **Headroom.** The study's rules (report 23) written again from their description: club demand 124.8 / 126.6 /
  124.3 dB peak per octave, band 100–400 Hz, baffle-step rule, 179 V limit, 9 mm travel.
- **Geometry.** Plain arithmetic; triangle standing waves in closed form and by linear finite elements on 24 and
  48 divisions per leg (report 41 used finite differences).
- One variable at a time: depth ladder at fixed mouth; then mouth size at fixed depth; then front air; then mouth load.

## 7. Limits of this review

- **My horn model shares the analysts' main assumption**: the sound in the horn is one-dimensional and the mouth
  moves as a flat sheet. Three codes agreeing shows the arithmetic is right. It does not show the physics is right.
  For shapes wider than deep, report 31 ruled such figures upper bounds. Expect 50–100 % of the dB gain, ±15 % in
  frequency. Only a measurement settles it.
- The patch sum reads the air mass 4–5 % low (10 % at 800 Hz). Effect on gains: under 0.2 dB.
- The mouth is modelled in a large wall. The real face is 0.70 × 0.42 m on a corner stack. One sensitivity run
  (section 2) moves the headroom gain by 0.1 dB.
- Not re-run: flare-law and throat-squeeze sweeps (39), wavefront curvature and room-level tables (40), costs (41),
  and the historical evidence (38). They are marked "not re-run" above, not "confirmed".
- The headroom rule itself (club spectrum, baffle-step rule) is 0 ± 3 dB (report 24). All headroom changes here are
  smaller than that.
- The 2.83 V / 2.26 V finding is confirmed by model, datasheet and manual text, but not by opening the simulator.

## 8. Recommendation

1. **Do not design the horn into the low-mid box.** In the model it is worth 0.7–1.4 dB of headroom at 0.10 m and
   1.1–2.1 dB at 0.15 m. Against that: the ports leave the front, 2.6 dB more ripple to equalise, a 0.4 dB deeper
   crossover dip for close lying listeners, a ledge at bar height, front-only service through a 4 mm gap, and
   EUR 220–690 per top (guess). Moving the sub crossover from 100 to 120 Hz gives +1.2 dB for nothing (report 25).
2. **First settle the 2 dB.** If the simulator curves are at 2.26 V, the flush pair already has about +3.5 dB.
   Then the horn is answering a need that is not there.
3. **If the owner wants to try it, try it on the prototype as a bolt-on insert 0.10 m deep (0.15 m at most).**
   Measure level at 1 m, 80–600 Hz, with and without, same day. Keep it if the gain at 100–180 Hz is 1 dB or more.
4. **Never 0.30 m.** It puts a +7.7 dB peak at 207 Hz and its dip at the 400 Hz hand-over, and it does not fit the
   spare volume or the triangular base.
5. **No Altec-proportioned version fits the 2.00 m stack** (confirmed). The sideways horn of report 41 section 7 is
   an unsimulated idea, not an option.
6. **Triangular sub base:** the arithmetic and the "keep it split" rule are confirmed. Open points are those of
   report 41 section 6.5 (wall lining clearance; bass response not re-run for the 45° face).
7. **For the lead:** correct the as-built cone-to-horn spacing (0.41 m is not buildable; 0.44–0.49 m) and the
   crossover-dip figures that depend on it.

## 9. What would change this

- A measured gain on the prototype insert of 2 dB or more at 100–180 Hz.
- The simulator turning out to drive at a real 2.83 V after all (then the margin is +1.4 dB and 1 dB matters more).
- A taller low-mid box (0.68 m) or a stack limit above 2.23 m.
