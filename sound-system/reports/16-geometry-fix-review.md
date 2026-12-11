## Adversarial review: subwoofer study re-run with the corrected room geometry

The geometry, model numbers and the simulator correction all check out against my own re-run. The report is missing two things: an honest uncertainty on the worst-decile figures, and the fact that the canceller does not raise the worst seats' maximum level.

My scripts are in `/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/reviewer/` (`rv.py`, `rv_box.py`, `rv_diag.py`, `rv_d2.py`), with output in `rv_out.txt` and `rv_box_out.txt`. They import the unchanged `room.py` and `box.py`. I handled the opening count my own way: patching the aperture share in `room.py` (`ap_frac` = 0.03 per opening) and adding my own zero-order term for n openings.

1. **[CONFIRMED] Control.** My driver reproduces the stored corner G exactly (+11.0/+13.4/+9.8/+3.2/+1.0/+1.0/+3.2…) and the canceller optimum (J 3.69, inverted, 0.75, 18 ms). My 3-opening room matches `room.Room` exactly (difference 0.0).

2. **[CONFIRMED] Geometry.**
   - Front wall is y=0, the 6.2 m face; depth is y, 5.8 m.
   - Front sources at (0.5 / 5.7, 0.78, 0.25); rear sources at y 5.02.
   - Openings at x 0.02 / 6.18, y 2.8 ± 0.35, z 0.5–1.6. Variant R's rear opening is at y 5.78, x 3.1.
   - Seats: 8×8 grid, x 1.0–5.2, y 1.5–5.0, at z 0.3/0.9/1.6. This matches the brief.
   - The openings are folded into a uniform wall admittance. The model shows the pressure at each opening, but the field inside the room does not depend on where the openings are, which is correctly disclosed. Helmholtz resonance is 8.69 Hz (P) vs 10.64 Hz (R).

3. **[CONFIRMED] G(f) and all chart arrays** (P standing and pooled, old\* standing) reproduce to 0.1 dB.

4. **[CONFIRMED] Canceller optimum.** The author scanned only 12–22 ms and gain 0.4–1.0. My wide scan (0–30 ms, gain 0–1.2, both polarities) finds the same answer: inverted, 0.75, 17.5 ms for P and R, and 0.70 with the 1.6 + 0.9 m seats only.
   - Robustness confirmed: ±1 ms keeps 83/88 % of the benefit, ±3 ms keeps 22/33 %, and at +3 ms the 28 Hz deficit is 16.8 dB. With wall impedance ±30 % the re-optimised gain is 0.80/0.65.
   - Nit: 18 ms is 0.05 worse than the optimum on the objective, not 0.03.

5. **[CONFIRMED] Deficit table on the 8×8 grid.** Pooled: corners 10.0/11.3/13.7/11.7, canceller 3.1/7.5/8.8/11.7 dB at 28/40/45/50 Hz. Standing-only canceller: 4.3/6.5/11.6 dB at 40/45/50 Hz. Variant R is within 0.4 dB.

6. **[UNSUPPORTED precision] The worst-decile numbers depend on the seat grid.** On a 16×16 grid:
   - Corners: 10.5/12.5/12.6/11.8 dB. Canceller: 2.9/6.1/9.6/11.4 dB.
   - So the cut at 40 Hz is about 6.4 dB, not about 4 dB, and at 45 Hz about 3.0 dB, not 4.9 dB.
   - Quote these as ±1.5 dB ranges.

7. **[CONTRADICTION]** The text says the canceller "gives little at 45 Hz", but the report's own table shows 13.7 → 8.8 dB, a bigger cut than at 40 Hz. The denser grid backs the text, not the table.

8. **[CONFIRMED] Box in the room.**
   - The −0.9 dB simulator correction is applied exactly once (c4 Fb 34: 125.6 raw → 124.7).
   - Every flat-max, PEQ and worst-seat entry in the table reproduces.
   - c4 Fb 34 reaches 15.6 mm at 26.5 Hz (lumped model) at the operating point.

9. **[MISSING] At full output the canceller does not raise the worst seats.** Worst-decile seat level, all three heights (1.6 + 0.9 m only in brackets):

   | Hz | b4 corners only | c4 canceller |
   |---|---|---|
   | 40 | 117.5 (115.6) | 118.1 (121.7) |
   | 45 | 114.8 (115.0) | 114.6 (117.9) |
   | 50 | 118.1 (117.1) | 110.7 (113.0) |

   - At full output the canceller adds nothing at 40–45 Hz and loses 7.4 dB at 50 Hz.
   - With the canceller, the worst tenth of seats is limited at 50 Hz to about 111 dB, about 8 dB under 119 dB. That is worse than the "about 1 dB under at 40 Hz" the report states.
   - The old geometry had the same hidden problem (old\* 111.7 dB at 50 Hz).
   - At a 119 dB average setting the canceller is still better or equal at every frequency.

10. **[CONFIRMED] Decay, 25–50 Hz:** P corners 0.48 s → canceller 0.26 s; old\* 0.45–0.46 s → 0.22 s.

11. **[CONFIRMED] Physics.**
   - Modes: 27.7 Hz (1,0,0) width, 29.6 Hz (0,1,0) depth, 55.3 Hz (2,0,0).
   - Removing the 55.3 Hz mode cuts the 40 Hz deficit from 7.5 to 4.6 dB.
   - Opening leak index: P +2.0/+2.2 dB, R +6.0/+6.8 dB. In R the rear opening is +3.8/+5.0 dB.
   - Mode Q: 6.39 → 6.47 and 6.68 → 6.77 (the report says 6.9; trivial).

12. **[UNVERIFIED] The position-resolved openings variant (P-pos/R-pos).** The formula is consistent with the uniform fold-in when summed, but I did not re-run it.

### Headline numbers I stand behind (variant P)

| Item | Value |
|---|---|
| Corner G, standing, at 28/30/40 Hz | +11.8 / +12.7 / +1.1 dB |
| Canceller setting | inverted, 0.75 (−2.5 dB), 17.5 ms (0.70 with seated + standing seats only) |
| Worst-decile deficit at 40 Hz, corners vs canceller | 11.3–12.5 vs 6.1–7.5 dB |
| Worst-decile deficit at 45/50 Hz, corners | 12.6–13.7 / 11.7–11.8 dB |
| Worst-decile deficit at 45/50 Hz, canceller | 8.8–9.6 / 11.4–11.7 dB |
| Decay, corners → canceller | 0.48 → 0.26 s |
| Flat max, simulator-corrected: b4 Fb 34 / c4 Fb 34 / c4 Fb 29 | 131.0 / 124.7 / 125.8 dB |
| Worst-decile seat at full output, c4, 40/45/50 Hz | 118.1 / 114.6 / 110.7 dB |
| Worst-decile seat at full output, b4, 40/45/50 Hz | 117.5 / 114.8 / 118.1 dB |
| Opening leak index, P vs R | +2.0–2.2 vs +6.0–6.8 dB |

Chart arrays (P, standing 1.6 m; 25, 28, 30, 35, 40, 45, 50, 55, 59, 63, 70, 80 Hz):
- Corners: `[8.0, 11.8, 12.7, 4.6, 1.1, 0.5, 2.3, 6.0, 6.6, 4.9, 0.6, 0.5]`
- Canceller: `[2.3, 1.5, 1.5, -0.3, -1.4, -2.0, -1.9, -1.3, 0.2, 1.3, -2.1, -0.3]`

**Verdict:** The recommendation (4 × 300 L Fb 34 boxes, front corners plus an inverted rear-corner canceller at about −2.5 dB and 17.5 ms, set on site) stands for evenness and decay: 28 Hz deficit 10 → 3 dB, 40 Hz about 12 → 6–7.5 dB, decay halved, at about 6.3 dB less seat-average headroom. The report must add two things: at full output the canceller does not raise the worst seats at 40–45 Hz and is about 7 dB worse at 50 Hz than four front-corner drivers, and neither layout brings the worst tenth of seats to 119 dB at 45–50 Hz.