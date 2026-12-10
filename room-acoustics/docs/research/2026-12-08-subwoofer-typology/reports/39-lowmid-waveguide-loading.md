# Report 39 — A short front horn ("waveguide") on each 12-inch low-mid driver: acoustic loading and its limits

Date: 2026-12-10. Author: Claude (Fable 5.2) agent, loading analyst of follow-up 6. Owner: shhhum.
Question from the owner: "How about adding a small waveguide to each of the low-mid drivers, like the Altec
Lansing Voice of the Theatre? Do some analysis on the limits of the design."

**Nothing here is measured.** Tags: [C] computed with my own model, [S] 00 Simulator, [DS] maker's datasheet,
[E] estimate, [M] from memory.

## 1. Verdict

1. **A short flare does add output, but mostly in the wrong place.** A straight-sided horn 0.15 m deep that uses
   the whole box front adds +3 to +4 dB from 200 to 400 Hz, but only +0.7 dB at 100 Hz and +1.3 dB at 125 Hz [C].
   The pair runs out of headroom at 100–180 Hz, where the horn is too short to help much.
2. **Where the limit is.** The 12-inch pair is limited by the amplifier-voltage / voice-coil-heat rule, and
   most of that voltage is spent between 100 and 177 Hz (117 V of the 149 V needed; the parts add as squares). Cone travel is not the limit: 4.7 mm of the
   9 mm allowed, at 114 Hz (+5.7 dB spare). Near 400 Hz the cones move 0.2 mm; that end is not a limit at all [C].
3. **Does the horn move the limit by 1 dB? Yes, from about 0.10 m depth, in the model.**

   | Horn depth | Voltage/heat headroom | Cone-travel headroom | Box volume taken |
   |---|---|---|---|
   | 0.05 m | +0.7 dB | +0.3 dB | 10 L |
   | 0.10 m | +1.4 dB | +0.7 dB | 21 L |
   | 0.15 m | +2.1 dB | +1.0 dB | 31 L |
   | 0.20 m | +2.9 dB | +1.5 dB | 42 L |
   | 0.30 m | +4.2 dB | +2.5 dB | 63 L |

   Model uncertainty on these gains is about ±1 dB. The headroom figure they add to is itself 0 ± 3 dB (report 24).
4. **It is not what the Altec did.** The Altec horn is roughly 0.4–0.6 m deep with about 0.4 m² of mouth for one
   driver [M]. That size gives +5 to +8 dB from 125 Hz upward and narrows the beam [C]. It needs a 0.70 × 0.60 m
   face and about 100 L of horn per driver. Our box front is 0.70 × 0.42 m for two drivers. A big mouth without the
   depth does nothing for loading (section 3B).
5. **Costs of the 0.10–0.15 m version.** No room left on the front for the two ports; 21–31 L of box; response
   ripple in 100–500 Hz rises from 4.1 dB to 6.7–7.8 dB and must be equalised; one more thing that only a
   measurement can confirm. For scale: moving the sub crossover from 100 to 120 Hz gives +1.2 dB with no woodwork
   (report 25).
6. **Flare shape and throat squeeze do not matter at this size.** Conical, exponential, parabolic: within 0.2 dB.
   Squeezing the throat to 2:1 loses 0.3 dB of headroom. Depth is the only lever.
7. **Pipeline finding that matters more than the horn (needs the lead's check).** The recorded low-mid curves
   labelled "per 2.83 V" correspond to 2.26 V. With a true 2.83 V the pair is 2.0 dB more sensitive, and the
   recorded +1.4 dB club margin becomes about +3.4 dB. Details in section 5. I have not changed any earlier report.

**My reading:** as a loading device the short horn is a modest, real, uncertain +1 to +2 dB. It is not a cheap
route to "Altec" efficiency. If the owner wants the look, 0.10 m deep is the sensible size, with the ports moved
off the front, and it should be decided on the prototype by measuring with and without the flare insert.

## 2. Numbers

All at a real 2.83 V, two drivers in parallel, half space (a large flat wall), 1 m, on axis [C].
"Gain" is horn minus flat baffle. Base case: straight-sided, 0.15 m deep, throat the size of the cone (531 cm²),
mouth 0.33 × 0.40 m per driver, 1.2 L of air between cone and throat, 55 L of box per driver tuned to 52 Hz.

### Flat baffle (the current design)

| | 100 Hz | 125 | 160 | 200 | 250 | 315 | 400 | 500 |
|---|---|---|---|---|---|---|---|---|
| Level, dB | 98.4 | 99.3 | 100.5 | 101.6 | 102.4 | 102.5 | 101.8 | 100.6 |
| Cone travel at club level, mm (limit 9) | 4.5 | 4.6 | — | 2.6 | — | 0.7 | 0.2 | — |

Ripple 100–500 Hz: 4.1 dB. Voltage needed at club level: 149 V of the 179 V limit, of which 117 V is the
100–177 Hz part, 90 V the 177–354 Hz part and 22 V the rest (they add as squares).

### A. Depth (one variable changed)

| Depth | Gain 100 Hz | 125 | 160 | 200 | 250 | 315 | 400 | 500 | Gain under 1 dB below | Ripple 100–500 | First resonance | Travel at 125 Hz, club |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 m | +0.2 | +0.4 | +0.6 | +0.9 | +1.3 | +1.7 | +1.8 | +1.5 | 213 Hz | 5.5 dB | 332 Hz, +1.7 dB | 4.3 mm |
| 0.10 m | +0.5 | +0.8 | +1.3 | +1.9 | +2.6 | +3.1 | +2.8 | +2.2 | 142 Hz | 6.7 dB | 313 Hz, +3.1 dB | 4.1 mm |
| 0.15 m | +0.7 | +1.3 | +2.1 | +3.1 | +4.1 | +4.3 | +3.2 | +2.6 | 113 Hz | 7.8 dB | 283 Hz, +4.4 dB | 3.9 mm |
| 0.20 m | +1.1 | +1.9 | +3.2 | +4.6 | +5.6 | +4.7 | +2.9 | +2.8 | 97 Hz | 8.5 dB | 250 Hz, +5.6 dB | 3.6 mm |
| 0.30 m | +2.0 | +3.5 | +6.0 | +7.6 | +5.8 | +3.0 | +2.2 | +3.7 | 80 Hz | 8.9 dB | 201 Hz, +7.6 dB | 2.9 mm |

- The gain is a broad resonance of the air in the horn. After it comes a shallow dip (511 Hz for 0.15 m, 391 Hz for
  0.30 m) where the gain falls to about +1.5 dB. It never goes negative below 500 Hz, so there is no hole at the
  400 Hz hand-over. The 0.30 m horn puts its dip right at the hand-over and its +7.6 dB peak at 200 Hz.
- Cone travel for the same loudness falls by the gain: −0.8 dB at 100 Hz, −3.7 dB at 200 Hz, −4.6 dB at 315 Hz
  for the 0.15 m horn. The largest travel stays near 107–114 Hz, where the gain is smallest.
- Extra delay from the 0.15 m horn: 0.3–0.9 ms across the band, of which 0.44 ms is simply the 0.15 m the sound
  travels. The peak is broad, so equalising it is ordinary work [C, in a model with no cross-modes].

### B. Mouth size at fixed 0.15 m depth; and the Altec-sized horn

Two gains are needed here. "On axis" assumes the mouth moves like one flat sheet, so a bigger mouth beams more
and reads louder in front. "Power" is the total sound put into the room; it shows what the loading alone does.

| Mouth per driver | Depth | Fits? | On-axis gain 125 / 200 / 315 / 400 Hz | Power gain 125 / 200 / 315 / 400 Hz | Voltage headroom (on-axis / power) |
|---|---|---|---|---|---|
| 0.33 × 0.40 m | 0.15 m | yes | +1.3 / +3.1 / +4.3 / +3.2 | +1.2 / +3.0 / +3.9 / +2.5 | +2.1 / +2.1 dB |
| 0.45 × 0.45 m | 0.15 m | no | +1.2 / +2.7 / +3.1 / +2.8 | +1.0 / +2.1 / +1.6 / +0.5 | +1.9 / +1.4 |
| 0.70 × 0.40 m | 0.15 m | no | +1.2 / +2.4 / +2.4 / +2.7 | +0.8 / +1.3 / −0.2 / −1.2 | +1.7 / +0.7 |
| 0.70 × 0.60 m | 0.15 m | no | +1.1 / +1.9 / +1.9 / +3.0 | +0.4 / −0.1 / −2.6 / −3.2 | +1.5 / −0.5 |
| 0.70 × 0.60 m | 0.30 m | no | +2.8 / +3.9 / +4.5 / +7.5 | +2.0 / +1.9 / 0.0 / +1.3 | +3.3 / +1.5 |
| 0.70 × 0.60 m | 0.45 m | no | +5.2 / +4.9 / +6.9 / +8.4 | +4.4 / +3.0 / +2.4 / +2.2 | +5.1 / +3.3 |
| 0.70 × 0.60 m | 0.60 m | no | +7.6 / +4.8 / +7.9 / +8.7 | +6.8 / +2.8 / +3.4 / +2.5 | +6.3 / +4.3 |
| 0.70 × 0.60 m, one driver only | 0.45 m | no | +5.4 / +8.1 / +5.9 / +8.3 | +5.0 / +7.0 / +3.1 / +3.9 | — |

- **A wide mouth on a short horn is just a dented baffle.** At 0.15 m depth, opening the mouth from 0.13 to
  0.42 m² lowers the loading gain to zero or below. What it adds on axis above 400 Hz is beaming, outside our band.
- **What the Altec had that we do not: depth and mouth together.** At 0.45–0.60 m deep with 0.42 m² per driver the
  gain reaches down to 100–125 Hz (+3 to +7.6 dB). Two of those horns occupy 206–275 L and a 1.4 × 0.6 m front.
  The whole low-mid box is 174 L gross.

### C–E. Flare, throat squeeze, front air (0.15 m deep, mouth 0.33 × 0.40 m)

| Change | Gain 125 / 200 / 315 / 400 Hz | Voltage headroom | Travel headroom |
|---|---|---|---|
| Conical (straight sides) | +1.3 / +3.1 / +4.3 / +3.2 | +2.1 dB | +1.0 dB |
| Exponential | +1.2 / +3.1 / +4.4 / +3.4 | +2.1 | +1.0 |
| Parabolic (two parallel walls) | +1.3 / +3.2 / +4.2 / +3.0 | +2.2 | +1.1 |
| Opening fast near the mouth | +1.1 / +2.8 / +4.6 / +4.5 | +1.9 | +0.9 |
| Throat squeezed 1.25 : 1 | +1.2 / +2.9 / +4.3 / +3.6 | +2.0 | +1.0 |
| Throat squeezed 1.5 : 1 | +1.1 / +2.8 / +4.3 / +3.8 | +1.9 | +1.0 |
| Throat squeezed 2 : 1 | +1.0 / +2.6 / +4.2 / +4.0 | +1.8 | +0.9 |
| 2 : 1 with 0.6 L front air | +0.9 / +2.3 / +3.8 / +3.6 | +1.7 | +0.8 |
| 2 : 1 with 2.5 L front air | +1.3 / +3.2 / +5.0 / +4.8 | +2.2 | +1.1 |
| 2 : 1 with 5 L front air | +1.7 / +4.4 / +6.2 / +5.2 (falls to −0.3 at 800 Hz) | +2.9 | +1.4 |
| Plain recess 0.15 m, no flare | +1.4 / +3.9 / +6.9 / +3.4 (−0.3 at 500 Hz) | +2.6 | +1.2 |

- Squeezing the throat moves gain from below 300 Hz to above 400 Hz, which is the wrong direction for us. It also
  puts a plate close to a cone that travels ±9 mm, and raises air speed in the gap (not modelled).
- More air in front of the cone raises the gain because it lowers the resonance. That is a band-pass box by another
  name: more gain, more ripple, and an upper roll-off that approaches the hand-over.
- The plain recess reproduces report 27's finding: more peak, and a fall to zero gain by 500 Hz.

### G. Box volume and tuning

- The box interior is 0.664 × 0.384 × 0.681 m = 174 L gross [C from the stated size, 18 mm walls]. Less two drivers
  (2.7 L each [DS]), ports (~7.5 L [E]) and bracing (5 % [E]) leaves about 152 L. The design uses 110 L. So there is
  about 42 L spare [E]; report 24 says "about 50 L" on a slightly taller box.
- Two horns with 12 mm walls take 10 / 21 / 31 / 42 / 63 L at 0.05 / 0.10 / 0.15 / 0.20 / 0.30 m [C].
- **Up to 0.15–0.20 m the horn fits in the spare volume and the tuning does not change**, if the spare is real.
- If there is no spare, and the port is left alone, the tuning rises from 52 Hz to 55 / 58 / 62 / 66 / 79 Hz. To
  stay at 52 Hz the port's effective length must grow 1.1 / 1.2 / 1.4 / 1.6 / 2.3 times.
- Retuned to 52 Hz, a smaller box changes level and cone travel at 100 Hz by less than 0.05 dB even at 47 L. This
  driver has a very strong motor (total Q 0.2), so the 100–400 Hz band barely notices the box size. What a smaller
  box loses lies below 100 Hz, which belongs to the subs.
- **Ports.** Two mouths of 0.33 × 0.40 m are 0.264 m² of a 0.294 m² front. The two 140 mm ports (0.031 m² plus
  flanges) no longer fit on the front. A mouth of 0.33 × 0.28 m leaves a 0.10 m strip for them and loses no gain
  (+2.3 dB voltage headroom at 0.15 m, +1.5 dB at 0.10 m) [C].

## 3. Method

- **Driver** [DS, B&C 12NW100 8 Ω, as embedded in the recorded simulator run]: Re 5.1 Ω, Le 1.9 mH, Bl 28 T·m,
  moving mass 119 g, compliance 0.1124 mm/N, mechanical loss 9.04 N·s/m, cone area 531 cm², Xmax 9 mm, 1000 W,
  resonance 42 Hz, total Q 0.20. Series resistance 0.1 Ω, as the simulator adds.
- **Box**: 55 L per driver, vented, tuned to 52 Hz, port as a lumped air mass, leak loss Q 7 (chosen because it
  matches the recorded curve below 80 Hz).
- **Flat-baffle case**: cone loaded by the radiation impedance of a piston in a large wall.
- **Horn case**: cone → front air volume (a spring) → horn cut into 240 thin slices, each a short tube, chained
  as transfer matrices (the standard one-dimensional "Webster" horn model) → mouth loaded by the radiation
  impedance of a wall-mounted piston of the same area. Two side-by-side horns are solved by symmetry: each mouth
  sees twice the impedance of the combined mouth, which includes the help each gives the other.
- **Level** on axis at 1 m in half space from the volume of air moved at the mouth plus the port. A second
  "power" level subtracts the aperture's directivity index (how much louder it is in front than on average).
- **Headroom** uses the study's own rules from report 23 so that numbers compare: club demand per octave
  (124.8 / 126.6 / 124.3 dB peak at 1 m at 125 / 250 / 500 Hz), the assumed baffle-step rule, band 100–400 Hz,
  voltage limit 2·√(1000 W × 8 Ω) = 179 V, travel limit 9 mm with fourth-order filters at 100 and 400 Hz. I also
  run the voltage rule on twelfth-octave bands, because three sample points can miss horn ripple. Headroom changes
  in this report are from the twelfth-octave version (the three-point version agrees within 0.15 dB).
- **Jargon**: *compression ratio* = cone area ÷ throat area. *Half space* = radiating from a large flat wall.
  *Fb* = the frequency the port is tuned to. *Ripple* = highest minus lowest level in the stated band.

Scripts and outputs: `scripts/followup6/loading/` — `model.py`, `headroom.py`, `control.py`,
`control_headroom.py`, `crosscheck_00sim.py`, `sweep.py`, `sensitivity.py`, each with its `_out.txt` and
`_results.json`; the simulator run is saved as `sim00_run_cmxhdskcs000ljp06yimhj3mu.json`.
Re-run with `python3 <script>.py` in that folder (numpy only; scipy and matplotlib are not installed).

## 4. Control checks (done before any horn result)

| Control | Recorded | Mine | Note |
|---|---|---|---|
| Pair, mean level 100–500 Hz, "2.83 V", half space (report 19, LM8) | 99.1 dB | 99.2 dB **at 2.258 V**; 101.2 dB at a real 2.83 V | See section 5 |
| Same curve point by point, 80–800 Hz | — | within 0.38 dB (mean +0.14 dB) at 2.258 V | |
| Cone travel at that drive, 99.5 Hz | 0.1732 mm | 0.1748 mm at 2.258 V | |
| Single driver in 60 L (LM2), mean 100–500 Hz | 93.3 dB | 93.3 dB at 2.258 V | |
| Free-field sensitivity of the pair (report 23) | 95.4 dB | 95.6 dB | study convention |
| Max peak at 1 m (report 23) | 127.3 dB | 127.3 dB | |
| Voltage needed at club level (report 23) | 153 V, +1.4 dB | 150 V, +1.5 dB | |
| Share of the 125 Hz octave (report 24) | 121 V | 121 V | |
| Travel headroom (reports 19 and 24) | +5.7 dB | +5.71 dB, 4.66 mm at 114 Hz | |

**Independent cross-check with the 00audio connector** (available; new draft workspace
`cmxhdrwfh003jlj069s18s4yl`, revision 4, run `cmxhdskcs000ljp06yimhj3mu`, engine 1.9.0/horn-6):

- Flat-baffle control: the simulator reproduces the recorded curve exactly (99.71 dB at 204 Hz); mine is within
  0.38 dB of it.
- Horn 0.15 m, mouth 0.264 m² for the pair: mine within **0.16 dB** in level and travel, 80–800 Hz.
- Horn 0.30 m, mouth 0.84 m²: mine within **0.19 dB**.
- Both horn matches hold only after allowing for two simulator conventions described next.

## 5. Pipeline finding: the simulator's two drive voltages

Found while the control would not reproduce. Evidence, all in `control_out.txt` and `crosscheck_out.txt`:

1. At a real 2.83 V my flat-baffle model is a constant 2.0–2.1 dB above the recorded curve, in level and in cone
   travel, while the impedance matches. At 2.258 V = √(1 W × 5.1 Ω) it matches within 0.38 dB.
2. The simulator's manual says the power setting is turned into volts with the coil's DC resistance:
   "V = √(P × R)" (https://simulator.00aud.io/docs/reference/controls#input-power). For this pair at "2 W" that is
   2.258 V per driver, not 2.83 V.
3. The textbook mid-band figure for these parameters at 2.83 V is 96.4 dB for one driver; B&C lists 96 dB [DS];
   the recorded single-driver curve peaks at 94.6 dB.
4. Report 19 checked the drive as current × impedance = 2.83 V. The simulator's reported *current* does correspond
   to 2.83 V. Its level, cone travel and heat figures correspond to 2.26 V (its own heat field implies 1.33 W real
   power, not the 2.14 W that 2.83 V would put in).
5. For **horn** enclosures at the same "2 W" the simulator's cone travel is 1.95 dB higher than for the flat baffle,
   even at 1 kHz where no horn can matter. Its horn results correspond to 2.83 V.
6. The simulator's horn level is a sound-power average over the front hemisphere, not an on-axis level. Its
   flat-baffle level is on axis. Above about 250 Hz the two differ by the directivity index (2.5 dB at 400 Hz for
   the pair).

Consequences, **if the lead confirms this**:

- Every flat-baffle sensitivity in reports 19 and 23 labelled "per 2.83 V" is about 2.0 dB low for these 8 Ω,
  Re 5.1 Ω drivers. The pair is about 101.1 dB half space (97.6 dB by the study's free-field rule), not 99.1 / 95.4.
- Voltage-limited margins of the 12-inch pair rise by 2.0 dB: club margin about **+3.5 dB instead of +1.4 to +1.5 dB**
  [C]. Travel-limited margins do not change (travel for a given loudness is the same).
- Horn-against-cone comparisons made inside the simulator (kick horns and mid horns in report 19, the
  multiple-entry horn in report 21) carried about 2 dB in the horns' favour from the voltage, partly offset above
  250 Hz by the power-average convention.
- None of this changes the horn *gains* in this report, which are differences at equal voltage in one model.

I have not edited any earlier report or the README. This is one analyst's finding from one session; it should be
re-derived independently before any recorded number is amended.

## 6. Limits and uncertainty

- **One-dimensional model.** It knows nothing of the horn's cross-modes, of the wavefront shape at the mouth, or
  of edge diffraction. For a 0.33 m wide horn it is trustworthy to about 500 Hz; a shared 0.66 m mouth has a
  side-to-side mode near 260 Hz that identical drivers should not excite [E].
- **Mouth load.** The model puts the mouth in a large wall. The real mouth fills a 0.70 × 0.42 m box front on a
  stack in a corner. Halving the mouth's radiation resistance and cutting its air mass by 28 % changes the gain by
  less than 0.3 dB below 250 Hz and raises it above; the headroom gain moves from +2.1 to +2.0 dB [C].
- **Other sensitivities** (0.15 m base case): no mutual help between mouths +2.2 dB; mouth 0.33 × 0.36 m +2.2;
  front air 0.6 / 2.4 L +2.0 / +2.4; moving mass +10 %, Bl −10 %, inductance ×2, stiffer suspension: +2.1 to +2.3 dB.
  The headroom gain of the 0.15 m horn stays within +2.0 to +2.4 dB across all of these.
- **Overall**: ±1 dB on the gains, mainly from what a 1-D model leaves out. A 0.05 m flare (+0.7 dB) is inside
  that band, so it cannot be claimed as a benefit.
- **On-axis versus power.** For mouths that fit, the two differ by under 0.7 dB up to 400 Hz. For the big mouths
  the on-axis figure is an upper bound (flat-sheet assumption) and the power figure a lower bound.
- **The demand side** (club spectrum, peak factor, baffle-step rule) is the larger unknown: the margin is 0 ± 3 dB
  (report 24). The baffle-step rule (−6 dB below 150 Hz) is what makes the 100–177 Hz band bind; in a corner on a
  sub stack the real loss is probably smaller, which would help the flat baffle and the horn alike.
- **Not modelled**: heating and compression of the voice coil, distortion, air noise in a squeezed throat, port
  pipe resonances, a grille in front of the mouth, the effect on the pattern and on the 400 Hz hand-over to the
  ME464 (other analysts), build tolerances. Small-signal driver parameters are used at 150 V.
- **Altec dimensions** are from memory and a general description (cabinet about 0.76 m wide, 0.61 m deep [RT,
  seller's listing]); I found no drawing. The "Altec-sized" rows are a size class, not a model of the 828 cabinet.
- **Report 27** gave +0.6 / +2.2 / +3.4 / +2.3 dB at 100 / 200 / 315 / 400 Hz for a 100 mm flare; mine gives
  +0.5 / +1.9 / +3.1 / +2.8 dB. The two agree. Report 27 judged the flare on response and box volume; this report
  adds the headroom arithmetic, which is mildly in the flare's favour.

## 7. Negative results

- A 0.05 m flare does not pay: +0.7 dB, inside the model's error.
- A bigger mouth without more depth does not pay: loading gain falls to zero.
- Flare law does not matter at 0.15 m (±0.2 dB) or at 0.30 m (±0.3 dB below 200 Hz).
- Throat compression up to 2:1 does not pay in the 100–250 Hz band where the headroom is short (−0.3 dB).
- No horn that fits moves the 100–125 Hz region by more than about 1.3 dB (2 dB at 0.20 m). Altec-class loading
  at 100 Hz needs about 0.45–0.60 m of depth and 0.4 m² of mouth per driver.
- Box volume is not the constraint people expect: retuned, the 100–400 Hz band is unchanged down to 47 L.

## 8. What would change the answer

- A measurement of the prototype with a removable 0.10 m flare insert (level at 1 m, 80–600 Hz, with and without).
- Confirmation of section 5: with +3.5 dB already in hand the horn's +1 to +2 dB is less needed.
- A decision to build a separate, taller low-mid box (a 0.70 × 0.60 m face and 0.45 m of depth for *one* driver per
  top gives +5 to +8 dB from 125 Hz, but that is a different loudspeaker and the stack height limit of 2.00 m
  forbids it as drawn).

## 9. Sources

- B&C 12NW100 datasheet page (parameters, 96 dB, 2.7 L displaced, 137 mm deep):
  https://www.bcspeakers.com/en/products/lf-driver/12/8/12NW100
- 00 Simulator manual, "Input power" (load voltage from DC resistance):
  https://simulator.00aud.io/docs/reference/controls#input-power
- 00 Bits catalogue entry for the driver: https://bits.00aud.io/drivers/df9ce094-12de-4daf-87f8-59f39a1a7916
- Altec A7 overall size (seller's listing, weak): https://reverb.com/item/98391682-altec-a7-voice-of-the-theater
- Altec A7 clone article (crossover 600 Hz; no horn dimensions): https://tnt-audio.com/casse/altec_a7_clones_e.html
- Recorded runs and rules inside this study: reports 19, 23, 24, 25, 27; `scripts/tops/lowmid/run1_lowmid_curves.json`;
  `scripts/tops/architect/integrate.py`.
- Radiation impedance of a baffled piston and the transfer-matrix horn model are textbook acoustics (Beranek,
  *Acoustics*; Kinsler et al., *Fundamentals of Acoustics*) [M].
