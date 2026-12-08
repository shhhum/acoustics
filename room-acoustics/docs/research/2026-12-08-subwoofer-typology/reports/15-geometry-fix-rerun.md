## Subwoofer study with the room geometry corrected (front wall = 6.2 m face, depth 5.8 m, side openings 2.8 m from the front)

### 0. Control (run first, unchanged model)
I copied the scripts into `.../geomfix/physicist/orig/` and repointed their paths. Every result matches the stored outputs:
- `control.py`: all 18 frequencies match.
- `layouts.py`: output is identical to `layouts_out.txt`. Corner G at 25/28/30/35/40/50 Hz is +11.0/+13.4/+9.8/+3.2/+1.0/+3.2. Canceller optimum is a 0.75, τ 18.0 ms.
- `part2.py` and `part3.py`: outputs identical.
- `decay.py`: 0.46 s (corners) and 0.20 s (canceller).
- `g4_hpf27.py`: flat max 126.6 (canceller) and 132.9 (corners) dB.
- Review canceller scripts: 18 ms / 0.75.

### Method
- **Same room, rotated.** `geom.py` subclasses the unchanged `room.py`; with 3 openings it reproduces it exactly (max difference 0.0). The new orientation is the same box, so the mode set and wall β are identical; only source, seat and opening positions move.
- **Openings are folded into a uniform wall admittance.** The only explicit change I can make is the leak area: P has 4.2 m² (aperture fraction 0.06, two lumped openings), R has 6.3 m².
- **What the model resolves about opening position:**
  - It does resolve the pressure at each opening, so the leak proxy is position-correct.
  - The room's interior field does not know where the openings are.
  - I added an optional variant (P-pos/R-pos) that places the opening damping at its real position. It changes G by ≤0.3 dB, T60 by ≤0.02 s and the canceller optimum not at all.
  - Reason: the assumed opening admittance (β 0.12) is close to the wall's (0.074 at 28 Hz). If a real doorway behaves closer to an open hole, the model under-states the opening effects.
- **Sources (review convention):** 0.78 m from the front or rear wall, 0.5 m from the side wall, z 0.25 m. Layout (b) uses z 0.25 + 0.90. Comparisons use equal total volume velocity.
- **Seats:** 8×8 grid, 1.5–5.0 m deep × 1.0–5.2 m across, at z 0.3, 0.9 and 1.6 m.
- **old\*** means the old orientation run with these same conventions, so the comparison isolates the rotation.

### 1. Layouts, variant P
Seat sd and worst-decile deficit are pooled over all three heights.

| Layout | sd 28/40/45/50 | decile deficit 28/40/45/50 | T60 25–50 Hz | side openings re seats, 28/40/50 Hz |
|---|---|---|---|---|
| a corners | 5.1/6.2/6.6/6.1 | 10.0/11.3/13.7/11.7 | 0.48 s | −9.9/−9.2/−2.5 |
| b 2 per corner | 5.0/6.2/6.8/6.1 | 10.0/11.6/13.2/11.5 | 0.50 s | −9.9/−9.6/−3.3 |
| **c canceller** | 1.9/4.0/5.9/6.0 | **3.1/7.5/8.8/11.7** | **0.26 s** | −3.5/−9.3/−5.7 |
| d corners + rear pair in phase | 3.9/6.0/6.4/7.1 | 6.4/12.5/12.4/12.9 | 0.34 s | −0.2/−3.1/−5.8 |
| dH layout H | 3.7/5.9/6.2/6.9 | 6.8/13.5/13.3/14.7 | 0.37 s | +1.6/+1.6/+0.3 |
| e quarter points | 5.1/6.0/5.9/6.2 | 10.1/10.3/10.7/11.3 | 0.50 s | −9.4/−0.9/+1.3 |

- **Standing-only canceller deficit** at 40/45/50 Hz is 4.3/6.5/11.6 dB, against 12.4/12.8/13.1 dB for corners.
- **Variant R** (rear opening kept) is within ±0.4 dB of P everywhere.
- **Canceller re-optimised:** inverted, a 0.75, τ 17.5 ms in both P and R. With only the 1.6 + 0.9 m seats it is a 0.70.
  - The old 18 ms setting is within 0.03 of the new optimum on the objective (seat sd + flatness), i.e. effectively unchanged.
  - Delay ±1 ms keeps about 80 % of the benefit. ±3 ms keeps only 20–35 %, and at +3 ms the 28 Hz deficit is 16.8 dB, worse than no canceller.
  - Wall admittance ±30 % costs <0.1 on the objective; the re-optimised gain is 0.80/0.65 with the delay unchanged.
- **Opening-leak index** (sum over openings, 25–80 Hz, re the seats): P +2.0 to +2.2 dB, R +6.0 to +6.8 dB, old +5.7 to +7.1 dB.

**Chart arrays (P, standing 1.6 m; frequencies 25, 28, 30, 35, 40, 45, 50, 55, 59, 63, 70, 80 Hz):**
- Corners only: `[8.0, 11.8, 12.7, 4.6, 1.1, 0.5, 2.3, 6.0, 6.6, 4.9, 0.6, 0.5]`
- Canceller (0.75 / 17.5 ms): `[2.3, 1.5, 1.5, -0.3, -1.4, -2.0, -1.9, -1.3, 0.2, 1.3, -2.1, -0.3]`
- Pooled over three heights, corners: `[8.0, 11.8, 12.6, 4.0, 0.0, -0.9, 0.9, 4.9, 6.6, 5.6, 2.1, 2.5]`
- Pooled, canceller: `[1.7, 0.8, 0.7, -1.4, -2.7, -3.4, -3.3, -2.4, -0.7, 1.0, -0.2, 1.5]`
- old\* standing, for overlay: corners `[10.3, 13.0, 9.7, 3.4, 1.0, 0.8, 2.6, 5.6, 6.5, 5.3, 1.2, 1.0]`, canceller `[3.2, 2.0, 1.0, -0.5, -1.7, -2.4, -3.0, -3.0, -0.9, 1.2, -1.5, 0.0]`

### 2. Physics: what changed
- **Which modes the front pair drives.** A symmetric front pair cancels odd width modes. Now that is the 27.7 Hz mode (6.2 m) and the 40.5 Hz tangential, and it drives the 29.6 Hz depth mode.
  - The room-gain peak moves from 28 to 30 Hz: +13.0/+9.7 becomes +11.8/+12.7 at 28/30 Hz, and 25 Hz drops 2.3 dB.
  - The 40 Hz gap is unchanged (+1.1 dB).
- **Why the canceller now helps less.** It still kills the depth modes (29.6/59.1 Hz). But the lateral second mode fell from 59.1 to 55.3 Hz, both pairs drive it at the corners, and its tail sets the 40–50 Hz residual.
  - Removing that one mode in the model cuts the 40 Hz deficit from 7.5 to 4.6 dB.
  - Result: the canceller still helps at 28/40 Hz, gives little at 45 Hz and nothing at 50 Hz.
- **Side openings.** At 2.8 m they sit 0.1 m from the node of the 29.6 Hz depth mode (cos = 0.05), and the width modes they would see are cancelled. So they are quiet, −9 to −10 dB re the seats at 28–40 Hz, and light up near 55–60 Hz.
- **No rear opening.** The rear wall is an antinode of every depth mode and was the loudest opening (+3.8 to +5.0 dB re the seats).
  - Removing it lowers the opening leak by 4.0–4.6 dB. If walls leak as much as openings (README finding 7), total leakage falls by about 1.5 dB.
  - Damping of the lowest modes changes negligibly in this model: Q goes 6.4→6.5 and 6.7→6.9, and the Helmholtz resonance moves from 10.6 to 8.7 Hz, below the high-pass.
  - With a real, more open doorway, the 29.6 Hz depth mode would ring more than modelled. That is the mode the canceller targets.

### 3. Box in the room
300 L net, 90 V or Xmax limited, flat ±3 dB from 28 to 80 Hz, cut-only PEQ, simulator correction −0.9 dB already applied. Seats are pooled over three heights; values in brackets use the 1.6 + 0.9 m seats only.

| Layout / box | Flat max | PEQ | Worst-decile seat at 40 Hz |
|---|---|---|---|
| b4, Fb 34, HPF 27 | 131.0 | 29.5 Hz −5.5 dB Q2.8; 61 Hz −1.5 dB Q11 | 117.5 |
| b4, Fb 29, HPF 27 | 127.4 | 27.5 Hz −11 dB Q2; 59.5 Hz −4 dB Q11 | 113.0 |
| c4, Fb 34, HPF 27 | 124.7 (124.3) | 80 Hz −7.5 dB Q0.7; 34.5 Hz −1.5 dB Q11 | 118.1 (121.7) |
| c4, Fb 29, HPF 27 | 125.8 (126.2) | 82 Hz −5 dB Q4 | 116.3 (119.5) |

- **Fb 34 still wins, but only clearly for corners-only:** +3.6 dB flat, +4.5 dB at the worst-decile 40 Hz seat.
- **With the canceller it is a trade-off.** Fb 29 gains +1.1 dB flat because Fb 34 is Xmax-limited at 28 Hz. Fb 34 gains +1.8 dB at the binding 40 Hz worst-decile seat and decays faster (0.26 vs 0.31 s).
  - I would keep Fb 34 but call it a tie within model error; keep the port extension option.
- **Excursion flag:** c4 Fb 34 reaches 15.6 mm at 26.5 Hz (lumped model, about 10 % high), at the 15 mm limit.

### 4. Lying listeners and the 60.4 Hz vertical mode
No material change. Corners at z 0.25 give a lying peak of +8.8 dB (old\* +8.5), of which the vertical mode adds 4.9 dB. Mounting the driver at 0.9 m cuts it by 3.9 dB. With the canceller the lying peak is +3.3 dB at 66 Hz.

### 5. README headline numbers, old → corrected (P)
| Item | Old | Corrected |
|---|---|---|
| Corner G at 28/40 Hz | +13.4/+1.0 (old\* +13.0/+1.0) | +11.8/+1.1; 30 Hz +9.7 → +12.7 |
| Canceller gain/delay | 0.75 / 18 ms | 0.75 / 17.5 ms (18 ms equivalent) |
| Worst decile at 40 Hz, corners vs canceller | 9.5–13 vs 3.3–5.3 | 11.3 (12.4 standing) vs 7.5 (4.3 standing) |
| Worst decile at 45–50 Hz | 11–15 vs 5–10 | 13.7/11.7 vs 8.8/11.7 |
| Decay, corners → canceller | 0.46 → 0.20 s | 0.48 → 0.26 s (old\* 0.46 → 0.22) |
| Flat max / worst decile at 40 Hz | 125–126 / 120–122 | 124.7 / 118 (122 without lying seats) |
| Headroom cost of the canceller | ~6 dB | 6.3 dB |

**The recommendation still stands, with weaker canceller benefits:** 4 × single vented 300 L Fb 34 boxes, front-corner stacks plus a rear-corner inverted canceller at about −2.5 dB and 17.5 ms, set on site.
- The canceller still cuts the 28 Hz deficit 10 → 3 dB and the 40 Hz deficit by about 4 dB (8 dB for standing listeners), and roughly halves the decay.
- It no longer helps at 50 Hz.
- At full output, the worst-decile seats including lying positions reach about 118 dB at 40 Hz, about 1 dB under the 119 dB target, so that margin is gone.
- With no rear opening, leakage through the openings drops by about 4 dB.

### Files
All in `/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/`:
- `geom.py` — wrapper around the unchanged room model, with the corrected geometry
- `part1_layouts.py` → `part1_out.txt`, `part1_out.json` — layouts, canceller scan and robustness
- `robust.py` → `robust_out.txt` — canceller robustness in seat sd / decile terms
- `diag.py`, `diag2.py` → `diag_out.txt`, `diag2_out.txt` — seat window, mode Q, leak index, mode-kill check
- `decay2.py` → `decay2_out.txt`, `decay2_out.json` — 25–50 Hz decay
- `part3_box.py` → `part3_box_out.txt` — box in the room, flat max and PEQ
- `part4_lying.py` → `part4_lying_out.txt` — lying listeners and the vertical mode
- `orig/roomphys/*_rerun.txt` — control reruns of the original scripts