## Room-acoustics follow-up: where the subs go and how to tune them, with the height now 2.84 m

**Labels:** "computed" means my modal or lumped model (scripts below). "Estimate" means judgement. Nothing here comes from a commercial simulator.

### 0. Controls (run first)
- **Room model.** `room.py` is a vectorised copy of first-pass `modal_sum.py`/`fine.py` with the same physics. I ran it at Lz = 2.90 m, front-centre source (0.35, 2.9, 0.35), 5×5 grid at 1.6 m. G at 25/28/30/35/40/50/55 Hz = **+11/+14/+10/+3/0/+2/+5**. That is identical to the first pass at all 18 frequencies from 15 to 70 Hz.
  - At 2.84 m the same case changes by 1 dB or less (40 Hz goes 0→+1, 63 Hz +3→+4).
  - The vertical mode (0,0,1) moves from 59.1 to **60.4 Hz, Q 11.6**. It is the highest-Q low mode, because floor and ceiling absorb only α ≈ 0.03.
- **Box model.** `box.py` gives baseline B at 90 V as 127.8/126.3/126.3 dB at 30/40/60 Hz, against the first pass's 127/126.4/126.
  - **Port velocity does not match:** I get 12.4 m/s rms at 28 Hz / 63 V / 0.078 m², the first pass got 15.9. Treat port speeds as ±30 %.

### 1. Layouts (computed; equal total volume velocity; 8×8 grid; sources 0.5 m from walls, acoustic centre 0.5 m high)
G in dB at 1.6 m ear height. "sd" is the seat-to-seat standard deviation. The objective column is mean seat sd / flatness sd of the seat average, 25–60 Hz, standing and seated pooled.

| Layout | 25 | 28 | 30 | 35 | 40 | 45 | 50 | 55 | 59 | 63 | 70 | 80 | sd at 28/40/50 | range at 28/40 | objective |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a corners | +11 | +13.4 | +9.8 | +3.2 | +1.0 | +1.0 | +3.2 | +6.4 | +6.6 | +5.5 | +1.7 | +2.8 | 4.9/6.2/6.2 | 16/22 | 5.7/3.4 |
| b 2/corner (z .30+.88) | same as a ±0.4 | | | | | | | | | | | | 4.9/6.1/6.2 | 16/21 | 5.7/3.4 |
| c front pair, quarter points | +11 | +13.4 | +9.8 | +2.9 | +0.3 | 0 | +1.9 | +4.6 | +2.0 | +0.1 | −5.0 | −1.6 | 4.9/5.9/5.0 | 16/19 | 5.4/3.3 |
| d corners + rear pair | +2.3 | +0.6 | −0.3 | −1.6 | −1.9 | −0.9 | +1.8 | +5.3 | +4.1 | +1.8 | −2.3 | −2.1 | 1.4/4.1/5.0 | 5/15 | 4.7/4.1 |
| e layout H | +2.2 | +0.5 | −0.5 | −2.0 | −2.4 | −1.5 | +1.2 | +4.5 | +2.1 | −1.0 | −6.5 | −7.3 | 1.3/4.0/4.7 | 5/14 | 4.3/3.9 |
| f corners + 1 rear (y 1.45) | +5.5 | +6.4 | +4.8 | +0.1 | +0.4 | +0.2 | +2.4 | +5.7 | +5.0 | +3.2 | −0.6 | −0.4 | 4.7/3.8/5.6 | 22/16 | 5.0/3.1 |
| **g corners + rear-corner canceller** | +3.3 | +2.0 | +1.1 | −0.3 | −1.3 | −2.0 | −2.5 | −2.7 | −1.0 | +1.2 | −0.8 | +1.5 | **0.8/1.4/2.7** | **3/6** | **2.9/0.8** |

Other single-rear-sub positions are worse:
- **Rear-wall centre (in front of the aperture):** sd 9.7 dB at 40 Hz.
- **Rear corner:** 44 dB range at 35 Hz.

**Seated and lying sd at 40 Hz:** a 5.5/5.3, e 5.1/5.1, g 2.2/2.6.

**Mode canceller (g):**
- Grid optimum is the rear pair inverted, gain a = 0.75 (−2.5 dB), delay τ = 18.0 ms.
- a ≈ 0.75 matches the pressure reflection √0.55 ≈ 0.74 of these leaky walls (physical interpretation).
- Gain anywhere from 0.5 to 1.0 works. The delay is sharp: ±1 ms is fine, but ±3 ms loses most of the benefit.
- The textbook DBA (a = 1, 15.2 ms) is clearly worse: objective 4.4/2.2.
- The 18 ms optimum depends on wall reactance, which the model treats as purely resistive. **Tune on site.**
- Rear pair at the quarter points instead of the rear corners: 2.9/1.5.
- The canceller only works below about 50 Hz. Above that, sd is 4–6 dB for every layout.

**Leak proxy** (aperture level minus seat level at 1.6 m, at 28/40/50 Hz):

| Layout | Rear aperture | Side apertures |
|---|---|---|
| a corners | +5.2/+1.6/+0.2 | −9.3/−4.7/−5.1 (side apertures sit on the (1,0,0) node) |
| e H | −7.4/−4.1/+2.4 | +0.6/+1.2/+1.5 |
| g canceller | +0.5/+1.5/+3.2 | −1.8/−4.6/−8.6 |

### 2. Box in the room (computed; 90 Vrms; 24 Hz BW4 high-pass; seat average over standing + seated)
- Seat-average max sine is limited by Xmax 15 mm peak or by 90 V.
- "Flat max" is the level the system reaches flat ±3 dB from 28 to 80 Hz, using cut-only PEQ.
- "Worst-decile @40" is the 10th-percentile seat at 40 Hz at that flat max.

| Layout / box | Max at 30/40/50/60 Hz | PEQ | Flat max | Worst-decile @40 |
|---|---|---|---|---|
| A2 corners 2 drv, Fb29 | 134/123/125/128 | 28.5 Hz −9.5 dB Q8 | 125.3 | 110 |
| A2, Fb34 | 132/126/126/129 | 26.5 Hz −3 dB Q1.4 | 127.1 | 112 |
| A2, sealed | 122X/118/121/126 | could not reach ±3 (+5) | 118.3 | 102 |
| A4 corners 4 drv, Fb29 | 140/129/131/134 | 29 Hz −12.5 dB Q11 | 131.4 | 115 |
| A4, Fb34 | 138/132/132/135 | 30.5 Hz −4 dB Q2 | 132.9 | 117 |
| A4, sealed | 128X/124/127/132 | could not reach ±3 | 125.2 | 109 |
| G4 canceller, Fb29 | 130/126/124/126 | none | 126.3 | 122 |
| **G4, Fb34** | 128/129/125/127 | none | **126.6** | **124** |
| G4, sealed | 118X/120/120/124 | 79 Hz −5.5 dB | 120.5 | 115 |
| E4 layout H, Fb34 | 127/128/130/132 | 53 Hz −9.5, 36 Hz −5 | 124.9 | 116 |

X = excursion-limited; all other entries are 90 V-limited.

**Per driver (one corner box):**
- Half-space at 1 m: Fb29 128/126/126/126 dB, Fb34 126/129/128/127 dB, sealed 116X/121/123/124 dB (at 30/40/50/60 Hz).
- In-room seat average is the A2 row minus 6 dB.

**Group delay, box + HPF, at 30/35/40 Hz:** Fb29 47/24/15 ms, Fb34 40/40/22 ms, sealed 20/14/11 ms.

**Decay** (25–50 Hz octave, seat-average Schroeder T20→T60, no EQ):

| Layout | Fb29 | Fb34 | Sealed |
|---|---|---|---|
| Corners A4 | 0.56 s | 0.46 s | 0.51 s |
| G4 canceller | 0.29 s | 0.20 s | 0.24 s |
| H | 0.30 s | 0.27 s | 0.32 s |

- Box alone rings down to −20 dB in 65/72/60 ms (Fb29/Fb34/sealed).
- The Q11 cut that A4 Fb29 needs lengthened decay to 0.87 s. Use broader cuts.

**Fb 29 vs 34: Fb 34 wins, modestly.**
- In corner layouts it gives +1.5–1.8 dB flat max and +2 dB at the worst-decile seat at the binding 40 Hz frequency.
- It needs only a broad −3/−4 dB cut instead of a −10…−12.5 dB notch.
- It decays about 0.1 s faster in the room.
- With the canceller (+0.3 dB) or layout H (−0.2 dB) the two are effectively tied.
- The cost is +7 ms group delay at 40 Hz and +16 ms at 35 Hz (but 7 ms less at 30 Hz). It is also Xmax-limited at 28 Hz and below, which room gain covers.
- Port speed with a 0.11 m² slot is about equal: 12.8 m/s rms at 35 Hz (Fb34) vs 12.6 at 28 Hz (Fb29).
- **Sealed is rejected:** it is only 0–2 dB above target with cones at their limit.

### 3. Vertical mode at 60.4 Hz and lying listeners (computed)
- **Corners, sub at 0.5 m:** at 60.4 Hz, lying G is +7.3 dB vs seated +3.6. Removing (0,0,1) from the sum gives +4.5, so the vertical mode adds about +2.8 dB for people on the floor.
- **Quarter-point layout (c):** there (0,2,0) is nulled, so the vertical mode stands alone and adds about 7.8 dB. Lying +8.0 vs seated +2.6.
- **No new notch from the split:** 59.1 and 60.4 Hz still overlap (bandwidths about 7.6 and 5.2 Hz, spacing 1.3 Hz), so it is one broad bump. At 2.90 m the lying peak was 6.7 dB at 59 Hz; now it is 7.3 dB at 60.5 Hz.
- **Driver height** (coupling cos(πz/Lz) = 0.85 at 0.5 m, 0.54 at 0.9 m, 0.02 at 1.4 m). Lying G at 60.4:

| Driver arrangement | Lying G at 60.4 Hz |
|---|---|
| 0.5 m | +7.3 |
| 0.9 m (high in a 1.2 m box) | +4.2 |
| 0.30 + 0.88 m pair | +6.3 |
| 0.5 + 1.4 m pair | +3.3 |

- Height changes things by 0.4 dB or less below 55 Hz.
- A driver at 1.4 m does not fit under the 2.0 m stack with a top on it (estimate). The feasible options are a 1.2 m box with the driver mounted high (about −3 dB), or a "lying" EQ preset (−3…−4 dB at 60 Hz, Q about 4).
- With the canceller (G4), lying G at 60.4 Hz is −1.6.

### 4. Recommendation
- **Placement:** keep the corner stacks and add a **rear-corner pair as an inverted, delayed canceller**: about −2.5 dB, about 18 ms, delay set on site in 0.5 ms steps.
- **Drivers:** 4 × 21SW152-4, one per 350 L box.
- **Tuning:** vented, **Fb 34 Hz**, 0.11 m² slot, 24 Hz BW4 high-pass.
- **Result (computed):** 126.6 dB flat (±3 dB, 28–80 Hz) with no PEQ. That is about 7 dB above 119 dB, and the worst-decile seats at 40 Hz reach 124 dB at that limit.

**What insisting on corners only costs**, even with 2 drivers per corner:
- About 6 dB more seat-average headroom (132.9 dB), but the worst-decile seats at 40 Hz sit 13.5 dB below the average, against 3.7 dB with the canceller. At a 119 dB setting that is about 105.5 dB vs about 115 dB at those seats, and more power cannot fix it.
- Seat sd at 28/40 Hz: 4.9/6.1 dB vs 0.8/1.4 dB.
- T60 (25–50 Hz): 0.46 s vs 0.20 s.
- Rear-aperture leak at 28 Hz: about 5 dB more relative to the seats.
- With 2 drivers in corners (127 dB flat), the worst-decile seat at 40 Hz is about 112 dB even at full output.
- A single rear sub is not a useful compromise.

**Model caveats:** resistive locally-reacting walls, apertures folded into wall β, point volume-velocity sources, coherent driver summation, no power compression, the room's back-pressure on the cones ignored. Verify the canceller delay and gain by measurement.

Files are in /private/tmp/claude-501/s/233873943112/scratchpad/followup/roomphys/:
- room.py
- control.py
- layouts.py
- layouts_out.txt
- box.py
- part2.py
- part2_out.txt
- decay.py
- part3.py
- part3_out.txt
- cancel_sens.py