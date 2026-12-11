# 29 — Can all four subs stand at the front? (front-consolidated layouts vs the rear canceller)

Date: 2026-12-09. Author: specialist sub-agent "frontsubs" (Claude Fable 5.2).
Scripts and raw outputs: `scripts/followup4/frontsubs/` (`fs.py` library, `step0…step5`, outputs in `out/`, chart data in `chart_data.json`).
Labels: **[S]** simulated by these scripts, **[D]** drawing/datasheet figure already in the study, **[E]** estimate. Nothing is measured.

## Plain-language answer

1. **What section 6 compared.** "Front corners only" was computed with **one box per front corner (2 boxes)**. "Front corners + rear pair" is all four boxes. The evenness and decay figures **do not depend on whether 2 or 4 boxes stand in the front corners** (difference ≤ 0.5 dB, 0.00–0.02 s) [S]. Only the "−6 dB headroom" figure compares against four boxes in the front corners.
2. **No all-front layout matches the rear pair.** Eight ways of placing the same four boxes along the front wall all leave the worst tenth of positions about **10–13 dB below the average from 28 to 50 Hz**, and the bass rings for **0.48–0.50 s**. With the rear pair it is **3 / 4–5 / 6–7 / 9–10 dB at 28 / 35 / 40 / 45 Hz** and **0.26 s** [S].
3. **No front-only DSP trick recovers it.** Delay, gain and polarity per box improve the front-only result by at most 2–4 dB, cost 2.5–14 dB of headroom, and make the doorways louder. Even an ideal per-frequency filter on each box typically cannot get below about 6–8 dB [S]. The reason is physical: the problem is a front-to-back standing wave, and sources that all sit at the front cannot cancel it.
4. **If everything must be at the front, use two boxes side by side in each front corner (layout A1).** Tops stay on the corner boxes exactly as now. It has **4 dB more headroom** than the rear-pair layout and is as good or better at 50–60 Hz. What is given up: a band across the room, about 2.5–4 m from the front wall, where deep bass is 10–13 dB weaker than elsewhere, and bass notes that hang about twice as long.
5. **Decide on site with one box.** Run the cables for the rear corners anyway. The same four boxes can stand at the front or front + rear with no hardware change; one afternoon of measurements decides (see "What to measure").

## 1. What the published comparison was

Sources: `reports/15`, `reports/16`, `reports/17`, `scripts/geomfix/physicist/part1_layouts.py`, `scripts/venue-exact/`.

| Item | What it was |
|---|---|
| "Front corners only" | Layout "a": **2 boxes**, one per front corner, in phase. Study geometry 6.2 × 5.8 m. |
| "Front corners + rear pair" | Layout "c": 2 front-corner boxes + 2 rear-corner boxes inverted, −2.5 dB, 17.5 ms late. |
| The lo–hi ranges | Two position grids: 8×8 (report 15) and 16×16 (reviewer, report 16). Three ear heights pooled (0.3 / 0.9 / 1.6 m). |
| Decay 0.48 → 0.26 s | Same two layouts, 25–50 Hz. |
| "−6 dB headroom" | Rear-pair layout (124.7 dB flat max) against **4 drivers** in the front corners (131.0 dB), layout "b": two drivers per corner at heights 0.25 and 0.90 m, same spot. |

Control, re-run before anything else (`out/step0_control_study_geometry.txt`) [S]:

| Worst-tenth deficit, dB, 28 / 40 / 45 / 50 Hz | 8×8 grid | 16×16 grid | Published |
|---|---|---|---|
| a: 2 boxes, front corners | 10.0 / 11.3 / 13.7 / 11.7 | 10.5 / 12.5 / 12.6 / 11.8 | 10.0–10.5 / 11.3–12.5 / 12.6–13.7 / 11.7–11.8 ✔ |
| b: 4 drivers, front corners | 10.0 / 11.6 / 13.2 / 11.5 | 10.5 / 12.6 / 12.8 / 11.8 | (not in the chart) |
| c: front corners + rear pair | 3.1 / 7.5 / 8.8 / 11.7 | 2.9 / 6.1 / 9.6 / 11.4 | 2.9–3.1 / 6.1–7.5 / 8.8–9.6 / 11.4–11.7 ✔ |

Decay 0.48 / 0.50 / 0.26 s (a / b / c). Flat max 131.0 dB (b) and 124.7 dB (c). All match the published values.
The copied model also reproduces `scripts/venue-exact/out/part1_S2_dims_open.{txt,json}` and `decay_S2_dims_open.txt` byte for byte (`control/out/`).

**So: evenness and decay are a property of *where* the boxes stand, not how many stand there.** Doubling the boxes in the front corners adds 6 dB of level everywhere and changes nothing else.

## 2. All-front layouts, all boxes in phase (exact geometry 6.24 × 5.81 × 2.84 m)

One variable: box positions. Same metric and grids as the published chart. Each cell is the 8×8–16×16 range. `out/step1_layouts.txt` [S].

**Worst-tenth deficit, dB below the position average (smaller is better)**

| Layout | 28 Hz | 35 Hz | 40 Hz | 45 Hz | 50 Hz | 60 Hz | 80 Hz |
|---|---|---|---|---|---|---|---|
| **REF-C front corners + rear pair (current)** | **3.0–3.1** | **4.0–4.9** | **6.2–7.4** | **8.9–9.8** | 12.0–12.2 | 13.7–14.8 | 9.1–9.3 |
| REF-A front corners, 2 boxes | 9.9–10.6 | 11.5–12.9 | 11.3–12.4 | 12.7–13.5 | 11.6–11.7 | 9.0 | 12.4–13.3 |
| A1 two per corner, side by side | 9.9–11.1 | 11.1–12.4 | 10.7–12.4 | 12.7–13.2 | 11.4–11.5 | 9.8–10.5 | 11.6–12.1 |
| A2 two per corner, stacked 2 high | 9.9–10.6 | 11.6–12.9 | 11.9–12.4 | 12.3–12.5 | 11.5–11.7 | 10.2–10.5 | 11.7–12.5 |
| B1 spread at 1/8, 3/8, 5/8, 7/8 | 10.0–11.9 | 11.2–12.1 | 10.3–12.7 | 10.8–12.5 | 11.6–11.9 | 12.6–12.7 | 10.5–13.4 |
| B2 corners + quarter points | 10.0–11.4 | 10.9–12.4 | 10.6–12.3 | 12.2 | 11.5–11.7 | 9.6–10.4 | 11.0–11.7 |
| C1 lying plinth, centred | 10.1–12.0 | 11.0–11.8 | 11.8–11.9 | 11.8–12.9 | 10.2–10.7 | 9.5 | 11.4–11.5 |
| C2 lying plinth, two wings from the corners | 10.0–11.2 | 11.0–12.4 | 10.8–12.4 | 12.1–12.8 | 11.3–11.9 | 9.9 | 11.1–11.9 |
| D1 corners + two at centre | 10.0–11.9 | 11.2–12.2 | 10.4–12.6 | 10.5–12.7 | 12.2–12.5 | 13.1–13.2 | 11.7–13.6 |
| D2 one centre block, 2 wide × 2 high | 10.0–11.8 | 12.0–12.4 | 11.4–12.7 | 12.0–12.1 | 9.2–9.4 | 9.0–9.6 | 10.9–11.5 |
| G1 two per corner, one behind the other | 9.8–10.2 | 11.9–12.9 | 12.5–12.6 | 12.8–12.9 | 12.5 | 6.6–6.9 | 13.9–16.6 |

**Other figures**

| Layout | Seat-to-seat sd 28/35/40/45/50/60/80 Hz, dB | Decay 25–50 Hz | Flat max | Headroom vs 119 dB | Doorways vs positions, 28/40/50 Hz | Floor area |
|---|---|---|---|---|---|---|
| **REF-C** | 1.9 / 2.7 / 4.1 / 5.8 / 6.0 / 7.2 / 5.8 | **0.26 s** | 124.7 dB | +5.7 dB | −2.8 / −11.1 / −5.0 dB | 2.02 m² (1.01 front + 1.01 rear) |
| REF-A (2 boxes) | 5.1 / 5.6 / 6.2 / 6.5 / 6.0 / 4.8 / 7.1 | 0.48 s | 124.0 dB | +5.0 dB | −4.4 / −12.3 / −3.8 | 1.01 m² |
| **A1** | 5.1 / 5.5 / 6.0 / 7.0 / 6.0 / 4.9 / 6.7 | 0.50 s | 128.8 dB | **+9.8 dB** | −4.2 / −11.9 / −6.2 | 2.02 m² |
| A2 | 5.0 / 5.6 / 6.2 / 7.0 / 6.1 / 5.4 / 6.4 | 0.50 s | 129.9 dB | +10.9 dB | −4.3 / −13.1 / −4.9 | 1.01 m² + ~0.7 m² top stands [E] |
| B1 | 5.1 / 5.4 / 5.9 / 5.8 / 6.1 / 5.8 / 8.1 | 0.50 s | 126.2 dB | +7.2 dB | −3.9 / −7.3 / −2.1 | 2.02 m² |
| B2 | 5.1 / 5.5 / 5.9 / 6.3 / 6.4 / 5.0 / 6.8 | 0.50 s | 127.8 dB | +8.8 dB | −4.2 / −10.7 / −7.7 | 2.02 m² |
| C1 | 5.2 / 5.4 / 6.2 / 6.5 / 5.8 / 5.0 / 6.5 | 0.50 s | 126.7 dB | +7.7 dB | −3.7 / −3.7 / **+2.8** | 2.80 m² |
| C2 | 5.1 / 5.5 / 5.9 / 6.3 / 6.2 / 5.0 / 6.6 | 0.50 s | 128.0 dB | +9.0 dB | −4.2 / −10.9 / −7.6 | 2.80 m² |
| D1 | 5.1 / 5.4 / 6.0 / 5.8 / 6.2 / 5.8 / 7.9 | 0.50 s | 126.2 dB | +7.2 dB | −3.9 / −7.1 / −1.7 | 2.02 m² |
| D2 | 5.2 / 5.6 / 6.4 / 6.2 / 5.5 / 5.5 / 6.2 | 0.50 s | 128.1 dB | +9.1 dB | −3.5 / −1.9 / **+3.9** | 1.01 m² + ~0.7 m² top stands [E] |
| G1 | 5.0 / 6.0 / 6.8 / 7.1 / 7.0 / 4.4 / 7.7 | 0.49 s | 129.0 dB | +10.0 dB | −4.6 / −9.0 / −0.2 | 2.02 m² (sticks out 1.43 m) |

Reading: sd on the 8×8 grid. Flat max = loudest level with the response equalised flat ±3 dB from 28 to 80 Hz, boxes at 90 V or 15 mm excursion, simulator correction −0.9 dB applied. Floor area from the box drawing 705 × 717 × 975 mm [D].

**Findings**

- All ten front-only rows sit within the ±1.5 dB grid noise of each other from 28 to 50 Hz. **There is no evenness winner among front-only layouts.**
- They differ in headroom (+7.2 to +10.9 dB), in how loud the doorways are, and in how well they hand over to the tops (section 5).
- Front-only layouts are **better than the rear pair at 50–60 Hz** (9–12 dB vs 12–15 dB) and have **4–5 dB more headroom**. The rear pair is better at 28–45 Hz and for decay.
- At full output the worst tenth of positions is nearly the same either way at 30–45 Hz, and front-only is far ahead at 50–60 Hz:

| Worst-tenth level at flat max, dB | 30 Hz | 35 | 40 | 45 | 50 | 60 | 80 |
|---|---|---|---|---|---|---|---|
| REF-C rear pair | 121.7 | 118.4 | 118.0 | 114.5 | 110.5 | 109.6 | 116.3 |
| A1 side by side | 120.4 | 118.8 | 116.7 | 112.6 | 115.8 | 124.0 | 118.4 |
| A2 stacked | 118.9 | 116.3 | 115.5 | 114.7 | 117.6 | 122.5 | 116.0 |

  So on a loud club night the weakest spots get about the same level either way. The rear pair's benefit is at normal and low level: even bass and short decay. That is the ambient-session case.

**Where the weak positions are (level vs distance from the front wall, averaged across the width and the three heights, dB re room average)** `out/step5_chart.txt` [S]

| Distance from front wall | A1 all-front: 28 / 35 / 40 / 45 / 50 Hz | REF-C rear pair: 28 / 35 / 40 / 45 / 50 Hz |
|---|---|---|
| 1.5 m | +0.8 / +3.5 / +3.6 / +3.4 / +2.9 | −1.3 / +1.0 / +1.2 / +1.3 / +1.3 |
| 2.0 m | −3.0 / +1.8 / +2.7 / +2.8 / +2.4 | −1.4 / 0.0 / 0.0 / −0.2 / −0.7 |
| 2.5 m | **−9.9** / −1.4 / +0.7 / +1.6 / +1.8 | −1.0 / −0.7 / −0.9 / −1.4 / −2.4 |
| 3.0 m | **−10.1** / −7.6 / −3.1 / −0.9 / +0.3 | −0.3 / −1.0 / −1.3 / −1.9 / −3.0 |
| 3.5 m | −3.2 / **−13.0** / **−11.3** / −6.0 / −2.8 | +0.3 / −0.9 / −1.1 / −1.5 / −2.1 |
| 4.0 m | +0.6 / −4.0 / −8.5 / **−11.2** / −7.2 | +0.7 / −0.4 / −0.5 / −0.5 / −0.4 |
| 4.5 m | +2.8 / +0.3 / −1.9 / −4.3 / −5.5 | +1.0 / +0.3 / +0.3 / +0.6 / +1.2 |
| 5.0 m | +4.1 / +2.6 / +1.3 / −0.1 / −1.5 | +1.2 / +1.1 / +1.4 / +1.9 / +2.7 |

With everything at the front, each bass note has a quiet stripe across the room, and the stripe moves from 2.5–3 m (28 Hz) to 3.5 m (35–40 Hz) to 4 m (45 Hz). No single spot is bad for all notes, but the middle-to-rear of the floor loses different notes by 10–13 dB. With the rear pair the front-to-back profile is within ±3 dB.

**By ear height (8×8 grid, A1 vs REF-C, deficit dB at 28 / 35 / 40 / 45 / 50 Hz)** [S]

| Height | A1 all-front | REF-C rear pair |
|---|---|---|
| Lying 0.3 m | 10.0 / 11.7 / 9.5 / 12.1 / 10.7 | 3.2 / 6.1 / 10.5 / 8.4 / 14.3 |
| Seated 0.9 m | 10.0 / 12.0 / 10.0 / 11.5 / 10.5 | 2.3 / 4.6 / 7.8 / 12.5 / 8.5 |
| Standing 1.6 m | 9.8 / 13.7 / 12.3 / 12.5 / 11.5 | 1.9 / 3.0 / 4.5 / 6.8 / 12.0 |

For people lying on the floor the rear pair helps only below about 35 Hz. For standing people it helps up to 45 Hz.

## 3. Front-only DSP: gain, delay and polarity per box (candidate e)

Positions fixed, DSP is the variable. Same objective as the study's canceller scan. `out/step2_dsp.txt` [S].

| Test | Result |
|---|---|
| (i) Second pair delayed / attenuated / inverted against the first pair, left-right symmetric. All 9 front layouts. | Deficit at 28–50 Hz stays 9–13 dB. Decay 0.46–0.49 s. Headroom +2.6…+9.6 dB (change +0.5 to −7 dB). **No benefit.** The optimiser only finds long delays (18–24 ms) that flatten the frequency response, which EQ does for free. |
| (ii) All four boxes independent, left and right allowed to differ. | Best cases (A1, D1): deficit **8.0–9.8 / 6.8–8.2 / 8.3–9.7 / 8.2–10.6 / 8.7–10.3 dB** at 28/35/40/45/50 Hz. That is 2–4 dB better than in phase, still 2–5 dB worse than the rear pair at 28–40 Hz. Decay 0.37–0.46 s over all layouts. Headroom −5.3…+6.4 dB, i.e. 2.5–14 dB lost (A1: −2.5 dB, below target). Doorways 4–11 dB louder (A1: +0.6 / −1.3 / −2.6 dB re the positions). |
| (iii) Ideal bound: best possible complex weight per box, chosen separately at each frequency (120 000 random draws). | Front-only, across the nine layouts: **4.4–9.8 dB at best** from 28 to 50 Hz (typically 6–7 dB), and that optimum throws away 4–27 dB of level. With the level loss capped at 6 dB: 5.7–10.2 dB. Same four boxes in the four corners: **1.9 / 2.0 / 2.2 / 3.3 / 4.2 dB** with 0–7 dB loss. |
| "Cardioid-style" from the front: second box standing in front of the first (G1), rear one delayed/inverted. | No better than the others: (i) 10.0 / 12.3–13.6 / 12.6–12.9 dB at 28/35/40 Hz. A 0.72 m front-to-back spacing is far too small against an 11.6 m wavelength at 29.5 Hz. |

Why (ii) helps a little: making left and right different switches on the side-to-side standing waves at 27.5 and 40.3 Hz, which fill in part of the front-to-back stripe. The cost is that the bass is then different on the left and right halves of the room, the doorways sit on the loud ends of those waves, and the setting is fragile (±1 ms of delay error or ±30 % wall change moves the deficit by 2–3 dB, `out/step3_robust.txt`).

**Answer to "is there a front-only DSP trick that recovers part of what the rear canceller gives?"** Part, on paper: roughly a third to a half of the gap at 28–40 Hz, little of the decay, at a cost of 2.5–14 dB headroom and louder doorways. Not recommended.

## 4. Ranking and recommendation for "everything at the front"

Evenness and decay are equal for all front-only layouts, so the ranking is on headroom, doorways, hand-over to the tops, and practicality.

| Rank | Layout | Headroom | Tops stand | For | Against |
|---|---|---|---|---|---|
| 1 | **A1 two per corner, side by side** | +9.8 dB | On the corner boxes, as now. Horn centre 1.71 m. | No new stands. Centre 3.1 m of the front wall stays free for the DJ and the 1.94 m recess. Best hand-over of the all-front options. Quiet doorways. | Each side occupies 1.56 m of front wall. |
| 2 | C2 lying plinth in two wings (two boxes end to end from each corner, 1.95 m long, 0.71 m high) | +9.0 dB | On the outer plinth box with a 0.26 m riser (plinth 0.73 m with feet + riser + 1.0 m top = 1.99 m; horn centre 1.70 m). | A low bench line instead of two towers. Same acoustics as A1 within 0.8 dB. | 2.80 m² instead of 2.02 m². Each wing takes 1.97 m of wall, leaving 2.3 m in the middle. Riser needed to keep the horn at 1.7 m. |
| 3 | A2 two per corner, stacked 2 high (1.95 m) | +10.9 dB | Cannot go on top (stack is 1.95 m under a 2.0 m limit). On separate 1.0 m stands next to the stacks. | Smallest sub footprint (1.01 m²). Highest headroom. | Needs two top stands (~0.7 m² [E]), so the total is no smaller than A1 in practice. An 88 kg box [D] has to be lifted onto another one and strapped. Upper driver at 1.2 m. |
| 4 | B2 corners + quarter points | +8.8 dB | Corner boxes. | — | Inner boxes stand free on the floor at 1.56 m; nothing gained over A1. |
| 5 | C1 centred plinth, 3.9 m long | +7.7 dB | Plinth ends + 0.26 m riser (tops 2.9 m apart), or corners on stands. | Fits under the recess (0.73 m with feet vs 0.78 m sill). Can carry the DJ table. | 2 dB less headroom than A1. Doorways up to 9 dB louder at 50 Hz (+2.8 dB re the positions). Decks standing on subwoofers: vibration and vinyl feedback risk [E]. DJ surface needs a ~0.25 m riser to reach working height [E]. With tops in the corners the hand-over is the worst of all (section 5). |
| 6 | D1 corners + centre pair; B1 eighths | +7.2 dB | Corner / outer boxes. | D1's centre pair is a 1.41 m wide, 1.0 m high block: DJ-table height. | Lowest headroom. Poor hand-over. Upright boxes (0.975 m) cover the bottom 0.2 m of the recess. |
| 7 | D2 one centre block 2×2 | +9.1 dB | Stands. | Compact. | 1.41 × 1.95 m wall of boxes in front of the recess. Loudest doorways (+3.9 dB at 50 Hz). |
| — | G1 one behind the other | +10.0 dB | Corner boxes. | — | Sticks 1.43 m into the room for no gain. |

**Recommendation if everything must be at the front: A1.** Two boxes side by side in each front corner, all four in phase, same amplifier channels as planned (4 × ≥ 2 kW at 4 Ω). Tops on the corner boxes. C2 is the alternative if a low bench reads better than two towers.

**What is given up against the rear pair (A1 vs REF-C, exact geometry)** [S]

| | A1 all-front | REF-C rear pair | Gap |
|---|---|---|---|
| Worst-tenth deficit 28 Hz | 9.9–11.1 dB | 3.0–3.1 dB | 7–8 dB worse |
| 35 Hz | 11.1–12.4 dB | 4.0–4.9 dB | 7 dB worse |
| 40 Hz | 10.7–12.4 dB | 6.2–7.4 dB | 4–6 dB worse |
| 45 Hz | 12.7–13.2 dB | 8.9–9.8 dB | 3–4 dB worse |
| 50 Hz | 11.4–11.5 dB | 12.0–12.2 dB | equal |
| 60 Hz | 9.8–10.5 dB | 13.7–14.8 dB | 4 dB **better** |
| 80 Hz | 11.6–12.1 dB | 9.1–9.3 dB | 2–3 dB worse |
| Decay 25–50 Hz | 0.50 s | 0.26 s | twice as long |
| Headroom vs 119 dB | +9.8 dB | +5.7 dB | 4.1 dB **better** |
| Doorways vs positions 28/40/50 Hz | −4.2 / −11.9 / −6.2 dB | −2.8 / −11.1 / −5.0 dB | about equal |
| Floor area | 2.02 m², all at the front | 2.02 m², half in the rear corners | same area, rear corners freed |
| Tuning | None needed beyond EQ | Delay must be set on site to ±1 ms | simpler |

The headroom cost of the rear pair is 5.9 dB against the study's idealised "4 drivers in one spot" (130.6 dB) but 4.1 dB against real side-by-side boxes (128.8 dB) and 5.2 dB against a real 2-high stack (129.9 dB).

**Robustness of the conclusion (wall impedance ±30 %)** `out/step3_robust.txt` [S]

| Walls | A1 deficit 28 / 35 / 40 / 45 Hz (8×8) | A1 decay | REF-C deficit 28 / 35 / 40 / 45 Hz | REF-C decay |
|---|---|---|---|---|
| As modelled | 9.9 / 12.4 / 10.7 / 13.2 | 0.50 s | 3.1 / 4.9 / 7.4 / 8.9 | 0.26 s |
| 30 % harder (admittance ×0.7) | 11.3 / 12.9 / 11.5 / 14.1 | 0.68 s | 3.6 / 4.2 / 7.1 / 9.2 | 0.35 s |
| 30 % softer (admittance ×1.3) | 8.9 / 11.7 / 10.1 / 11.5 | 0.39 s | 3.0 / 5.2 / 6.4 / 8.8 | 0.23 s |

The gap stays 3–8 dB at 28–45 Hz in all three cases. A2 and C2 behave like A1 (same file). Moving the assumed acoustic centre from 0.78 m to 0.40 m off the wall, or the driver from 0.25 m to 0.49 m height, changes A1 by ≤ 1 dB at 28–50 Hz.

## 5. Sub-to-top hand-over at 100–120 Hz

Geometry-only check at 110 Hz (direct sound, no room), `out/step4_crossover.txt` [S]. One common delay is allowed (a DSP can always do that). What matters is the spread across the listening area that no delay can remove, and the resulting dip where sub and top overlap. A quarter wavelength at 110 Hz is 0.78 m or 2.3 ms.

| Layout | Tops | Common offset to dial in | Spread that remains (10th–90th pct) | Dip at hand-over: median / worst tenth | Positions worse than −3 dB |
|---|---|---|---|---|---|
| Sub under the top (REF-A, REF-C) | on corner sub | +0.2 ms | 3.5 ms | −0.5 / −5.0 dB | 14 % |
| **A1 side by side** | on corner sub | −0.2 ms | 4.1 ms | −0.5 / −5.7 dB | 18 % |
| A1 | on inner sub | +0.7 ms | 4.3 ms | −0.7 / −6.1 dB | 19 % |
| A2 stacked | on stands inboard | +0.7 ms | 4.2 ms | −0.8 / −5.8 dB | 17 % |
| C2 plinth wings | on outer plinth box | −0.4 ms | 4.4 ms | −0.5 / −6.8 dB | 20 % |
| B2 corners + quarter points | on corner subs | −0.4 ms | 4.6 ms | −0.5 / −7.5 dB | 21 % |
| C1 centred plinth | on plinth ends | −0.2 ms | 5.0 ms | −1.0 / −6.9 dB | 26 % |
| C1 centred plinth | in corners on stands | −0.6 ms | 6.8 ms | −2.2 / −15.3 dB | 44 % |
| B1 eighths | on outer subs | −0.1 ms | 6.1 ms | −1.1 / −12.1 dB | 31 % |
| D1 corners + centre pair | on corner subs | +0.4 ms | 6.6 ms | −1.5 / −12.6 dB | 39 % |
| D2 centre block | in corners on stands | +3.6 ms | 6.7 ms | −1.8 / −14.6 dB | 39 % |
| D2 centre block | flanking the block | −1.2 ms | 4.4 ms | −1.0 / −4.2 dB | 18 % |

- Even the current "sub under the top" stack has a 14 % share of positions with a dip, because the bass is mono from both sides while each top is on one side.
- **A1, A2 and C2 keep the hand-over almost as good** (18–20 %) because subs stay within about 0.7 m of the tops.
- **Any layout that puts subs at the centre while tops stay at the corners roughly doubles to triples the affected area** (31–44 %). If a centred layout is chosen, the tops should move in to the ends of the sub array, or the crossover should drop to 80–90 Hz [E], which the 2 × 12" low-mid box can take.

## 6. Side result: the four-corner layout has more to give (lead, not reviewed)

The same free four-box scan applied to **four corners** (front pair + rear pair), with left and right allowed to differ, found a setting that the symmetric canceller scan could not: `out/step2_dsp.txt`, `out/step3_robust.txt` [S].

| | Symmetric canceller (current) | Asymmetric four-corner setting |
|---|---|---|
| Setting | rear pair inverted, −2.5 dB, 17.5 ms | front-left 0 dB / 0 ms; front-right −6.0 dB / 6.0 ms; rear-left −6.9 dB / 4.0 ms; rear-right inverted −3.7 dB / 19.5 ms |
| Deficit 28 / 35 / 40 / 45 / 50 Hz | 3.0–3.1 / 4.0–4.9 / 6.2–7.4 / 8.9–9.8 / 12.0–12.2 dB | 5.0–5.3 / 2.2–2.4 / 2.5–2.7 / 3.8–4.2 / 5.2–5.3 dB |
| Decay | 0.26 s | 0.28 s |
| Headroom | +5.7 dB | +5.3 dB |
| Doorways vs positions 28/40/50 Hz | −2.8 / −11.1 / −5.0 dB | **+2.2 / 0.0 / +1.0 dB** (5–11 dB louder) |
| Walls ±30 % (8×8) | 28–50 Hz within ±1 dB | 4.1–5.7 / 2.1–2.7 / 2.2–4.2 / 3.8–4.3 / 5.2–5.6 dB; decay 0.24–0.45 s |
| Delay ±1 ms | 28 Hz rises to 6.3 dB at +1 ms | 3.2–6.8 / 1.7–3.3 / 3.3–3.5 / 3.3–5.5 / 4.8–6.2 dB |

This would remove the "no benefit at 50 Hz" negative result of the canceller. It is one optimiser run on one objective, not independently reviewed, it makes the doorways much louder, and the bass is no longer left-right symmetric. It needs four independent DSP channels (already planned: 4 amplifier channels). Treat it as a reason to keep the four-point option open and to measure all four corners, not as a setting to use.

## Negative results

1. **No all-front position set improves evenness or decay.** Ten layouts, all 10–13 dB at 28–50 Hz and 0.48–0.50 s. Spreading along the wall (B1, B2, C1, D1) removes the 55 Hz side-to-side wave but not the front-to-back ones, which set the result.
2. **Spreading the subs along the front wall costs headroom**: −1.0 dB (B2) to −2.6 dB (B1, D1) against A1 (128.8 dB). The hole in the response between 40 and 50 Hz gets deeper when boxes leave the corners (average room gain at 45 Hz: −1.9 dB A1, −2.6 dB B2, −4.0 dB B1, −3.9 dB D1), and a flat response can only be as loud as its weakest band.
3. **Centre-heavy layouts make the doorways louder**: +2.8 dB (C1) and +3.9 dB (D2) re the positions at 50 Hz, against −4 to −8 dB for corner layouts.
4. **Symmetric front-only delay/gain/polarity: no benefit** (deficit unchanged, headroom +0.5 to −7 dB).
5. **Asymmetric front-only DSP: small benefit, high price** (2–4 dB better deficit; headroom down 2.5–14 dB; doorways 4–11 dB louder; fragile). With "seat-to-seat sd only" as the objective the result is the same (A1: 5.7 → 5.2 dB mean sd, headroom +3.4 dB; the rear pair gives 4.65 dB).
6. **Front "cardioid" (one box behind the other): no benefit**, and it sticks 1.43 m into the room.
7. **Stacking two subs high does not shrink the total footprint in practice**: the tops then need their own stands.
8. **The 2 vs 4 question is not an evenness question**: 2 or 4 boxes in the front corners differ by ≤ 0.5 dB in deficit.

## Caveats

- Nothing is measured. The model is the study's modal room model: rigid-box mode shapes, walls as a uniform resistive lining, doorways folded into the wall lining. It does not include the side soffits, the cross beam, the front-wall recess or the removable bar-side wall (same limits as report 17).
- Boxes are point sources at their acoustic centre. Two boxes 0.7 m apart are far closer than a wavelength below 80 Hz, so this is adequate for the sub band, less so at the 100–120 Hz hand-over.
- Worst-tenth figures move ±1.5 dB with the position grid; differences smaller than that between layouts are not meaningful. That is why the front-only layouts are called equal.
- Real thin-ply-on-rockwool walls may absorb more at 28–45 Hz than modelled. That would shrink both the problem and the rear pair's advantage (see the "30 % softer" row: gap still 3–7 dB). Only a measurement can say by how much.
- The hand-over check (section 5) is direct-sound geometry at one frequency. It ranks layouts; the absolute dip depths are indicative [S, simplified].
- Top-stand footprint (~0.35 m² each), DJ-table height and turntable-on-sub vibration are estimates [E].
- The flat-max figures assume cut-only EQ and the lumped box model; they carry the same ±1 dB uncertainty as in report 15.
- Section 6 is an unreviewed lead.

## What to measure on site (decides front-only vs rear pair)

With the one prototype box, before building the other three:

1. Put the box in turn at: front-left corner, front-left inner position (side by side with the corner spot), rear-left corner. If time allows, the three mirror positions on the right.
2. For each, measure the transfer function (sweep, 20–200 Hz) at about 25 positions spread over the floor, at lying (0.3 m) and seated (0.9 m) height, plus 8–10 at standing height (1.6 m). Add one microphone in each doorway.
3. Offline, sum the measurements to build (a) A1 all-front and (b) front corners + rear pair with the delay and gain scanned. Compare:
   - worst-tenth deficit at 28, 35, 40, 45 Hz;
   - 25–50 Hz decay time;
   - level in the doorways.
4. Decision rule [E]: if measured all-front is within about 3 dB of the rear-pair result at 28–40 Hz and the decay difference is under 0.1 s, stay all-front (simpler, more headroom, rear corners free). The model predicts a 4–8 dB gap and 0.50 vs 0.26 s; if the room shows that, the rear pair earns its floor space, at least for the ambient preset.
5. Either way, run the two sub cables to the rear corners during fit-out. Then the choice stays a preset and a ten-minute move of two boxes, not a rebuild.

## Files

- `scripts/followup4/frontsubs/control/` — unchanged copies of `venue-exact/{room,geom,box,part1_exact,decay_exact}.py` and `followup/roomphys/part2.py`; `control/out/` = byte-identical re-run of the exact-geometry control.
- `fs.py` — layouts and metrics (evenness, decay, flat max/headroom, doorway level).
- `step0_control.py` → `out/step0_control_*.txt` — harness control on study and exact geometry.
- `step1_layouts.py` → `out/step1_layouts.{txt,json}` — all layouts in phase.
- `step2_dsp.py` → `out/step2_dsp.{txt,json}` — per-box DSP scans and the ideal bound.
- `step3_robust.py` → `out/step3_robust.{txt,json}` — wall ±30 %, delay ±1 ms, source-convention and objective sensitivity.
- `step4_crossover.py` → `out/step4_crossover.{txt,json}` — hand-over geometry at 110 Hz.
- `step5_chart.py` → `chart_data.json`, `out/step5_chart.txt` — chart data and the depth profile.

Run any step with `uv run --with numpy python3 stepN_*.py` from the folder (step 2 takes about 7 minutes).
