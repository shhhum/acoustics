# Low-frequency physics for sizing the subs (6.2 × 5.8 × 2.9 m room)

**How I got the numbers.** I ran a modal-sum model, not a rule of thumb. It includes every mode below 450 Hz, plus a lumped "zero-order" (whole-room pressure) mode that includes the three apertures. Walls are treated as a locally reacting resistive impedance, fitted so that its diffuse absorption equals α = 1 − R from your data. The fitted Re(β) values are 0.074 at 20–30 Hz, 0.088 at 30–50 Hz and 0.136 at 50–100 Hz. Floor and ceiling use α = 0.03. Apertures use β ≈ 0.12, which is my estimate. Mode damping is δn = (c/2V)·Σ εi·Re(βi)·Si, with ε = 2 for surfaces the mode hits head-on and 1 for surfaces it runs along. The "rigid" comparison uses α = 0.05 everywhere. Front wall is x = 0 (the 5.8 m face with the tops). Listener grid is x 1.8–5.2 m, y 1.0–4.8 m, ears at 1.6 m (standing) and 0.9 m (seated). People are not modelled. Scripts are in `/private/tmp/claude-501/s/233873943112/scratchpad/` (`room_phys.py`, `modal_sum.py`, `fine.py`, `seats.py`, `h.py`). They are not committed.

## 1. Modes, damping, Schroeder frequency

Modes below 120 Hz. Q is damped / rigid; T60 is damped / rigid.

| f (Hz) | index | Q | T60 (s) |
|---|---|---|---|
| 27.7 | (1,0,0) | 6.4 / 48 | 0.51 / 3.8 |
| 29.6 | (0,1,0) | 6.7 / 51 | 0.50 / 3.8 |
| 40.5 | (1,1,0) | 6.0 / 59 | 0.33 / 3.2 |
| 55.3 | (2,0,0) | 7.4 / 97 | 0.30 |
| 59.1 | (0,0,1) | 11.4 (local-reaction) to 60–155 (ray bound) / 85 | 0.42 to 2.3–5.8 |
| 59.1 | (0,2,0) | 7.8 / 102 | 0.29 |

The rest are 62.7, 65.3 ×2, 66.1, 71.7, 81.0 ×2, 83.0, 83.6, 86.2, 88.1 ×2, 88.7, 92.9, 100.3, 101.9 ×2, 104.5, 106.1, 106.6, 110.1, 110.6, 114.5, 117.8 and 118.3 ×2 Hz. In the damped room these have Q 5.6–13 and T60 0.12–0.30 s; rigid Q is 77–204.

- **Modal gap:** between 30 and 55 Hz there is only one mode, (1,1,0) at 40.5 Hz.
- **Coincident modes:** 5.8 m is exactly 2 × 2.9 m, so (0,2,0) and (0,0,1) fall on the same frequency at 59.1 Hz (and again at 118.3 Hz).
- **Ringing:** at a mode the delay is about 1/δ. That is 73 ms at 28 Hz damped, against about 550 ms rigid.
- **Equivalent absorption:** A ≈ 29 / 33 / 43 m² at 25 / 40 / 70 Hz, mean α 0.20–0.30. Eyring T60 is 0.52 / 0.45 / 0.33 s.
- **Schroeder frequency:** 2000·√(T/V) gives 113–142 Hz. Modal overlap M reaches 1.0 at 40 Hz, 2.0 at 60 Hz and 3.4 at 80 Hz, so the room stops behaving modally at about 80 Hz. A rigid room would be about 340 Hz.

**Vertical mode at 59 Hz (unresolved).** The two models disagree. Grazing loss on locally reacting walls gives Q 11; floor and ceiling alone (ray bound) give Q 60–155. My judgement is to plan for Q 15–30 and measure it in the room.
- Standing ears (1.6 m) sit near its node: −16 dB relative to the peak.
- Seated ears (0.9 m) are only −5 dB down, and the floor, where bodies feel it, is at the peak. So floor-seated ambient sessions will hear this mode much more than a standing crowd.

## 2. Room gain

- **Apertures as a Helmholtz resonator:** room plus apertures resonate at f_H = (c/2π)·√(ΣS / (V·l_eff)) = 10.5 Hz (three openings of 2.1 m², l_eff 1.62 m). Above about 15 Hz the air in the openings is too heavy to vent the pressure.
- **Pressure-vessel term:** relative to half-space at 3 m it is 2πrc²/(ω²V). Sealed, that crosses 0 dB at about 23.5 Hz. With the apertures it is +5 dB at 20 Hz, 0 dB at 25 Hz and −3.4 dB at 30 Hz. **So the room gives no real pressure-vessel gain at or above 28 Hz.**
- **What you do get is the damped 27.7 / 29.6 Hz mode pair.** G(f) is the seat-averaged in-room SPL minus half-space SPL at 3 m, for one front-wall source, standing ears:

| Hz | 20 | 25 | 28 | 30 | 32 | 35 | 40 | 45 | 50 | 55 | 59 | 63 | 70 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G, damped (dB) | +9 | +11 | +14 | +10 | +7 | +3 | 0 | 0 | +2 | +5 | +5 | +3 | +1 |
| G, rigid (dB) | +8 | +13 | +28 | +13 | +8 | +4 | +1 | 0 | +3 | +23 | +25 | +10 | +4 |

- **Converting simulator SPL to in-room SPL:** SPL_room ≈ SPL_sim(half-space, 1 m) − 9.5 dB + G(f).
  - G already includes the floor, wall and corner boundary effects. Do not also add the usual +6 / +12 dB boundary gain.
  - Moving the subs from the wall centre to the corners adds only +1 to +3 dB at 40–60 Hz.
- **Caveat:** the flexing of the 6 mm plywood is not modelled, so values below 25 Hz are the least reliable.

## 3. Level targets and displacement

Half-space displacement: p_rms = ρ(2πf)²·Vd / (2πr√2), so Vd = 2√2·π·r·p / (ρω²).

**Targets** (rule of thumb, from memory):
- **Ambient:** sub-band LZeq 85–95 dB, peaks up to 105 dB.
- **Club:** sub-band LZeq 108–112 dB. Good clubs run about 100–103 dBA, with dBC typically 10–15 dB higher. Sub-band crest factor is 8–10 dB, so the system must reach 118 dB sine-equivalent, and I'd design for 120–121 dB at Xmax.

**Weighting** (calculated): A-weighting is −39.5 / −34.5 / −30.3 dB at 31.5 / 40 / 50 Hz; C-weighting is −3.0 / −2.0 / −1.3 dB. So 115 dBZ at 40 Hz is only 80.5 dBA: the sub band barely moves LAeq but dominates LCeq and LCpeak.

**Exposure limits** (from memory, verify locally): WHO 2022 venue standard 100 dB LAeq,15min; DIN 15905-5 99 dB LAeq,30min and 135 dB LCpeak; UK workplace rules 85 / 87 dBA and 137 dBC peak. Staff exposure is the binding constraint.

Required Vd (litres, peak) for 120 dB in half-space:

| r | 30 Hz | 40 Hz | 50 Hz |
|---|---|---|---|
| 2 m | 8.3 | 4.7 | 3.0 |
| 3 m | 12.5 | 7.0 | 4.5 |
| 4 m | 16.7 | 9.4 | 6.0 |

Scale by 0.79 for 118 dB and by 0.18 for 105 dB. Applying G at 3 m:
- **Front-wall layout:** 30 Hz needs 3.9 L, 40 Hz needs 7.0 L, 50 Hz needs 3.6 L.
- **Distributed layout H** (4 cabinets at quarter-points of front and rear walls): 14 L, 9.5 L and 3.9 L.
- **Ambient at 105 dB:** at most about 1.3 L, i.e. one driver.

## 4. Driver count and what a horn really buys

Per driver at Xmax: 0.168 m² × 15 mm = 2.52 L (2.43 L for the 21DS115). The 21IPAL gives 3.70 L.

- **Front-wall layout:** 40 Hz (the modal gap) sets the requirement.
  - 7.0 L needs 2.8 drivers, so 3 is the minimum.
  - 2 drivers reach only 117 dB at 40 Hz, which is marginal.
  - 4 drivers (10.1 L) reach 123 dB at 40 Hz, 128 dB at 30 Hz and 129 dB at 50 Hz (seat average, 3 m, at Xmax).
- **Layout H with 4 drivers:** 117 dB at 30 Hz, 120.6 dB at 40 Hz, about 122 dB at 50 Hz.
- **Recommendation: 4 × 21" (15 mm Xmax).** At the 118 dB target the cones run at no more than half Xmax, which keeps distortion low. 2 × 21IPAL is the minimum acceptable alternative.

**Power** (estimate): from flat sensitivity of about 97 dB/W, 123 dB needs about 224 W per driver. A sealed box is 3–6 dB down at 40 Hz, so allow 0.5–1 kW per driver. Displacement, not power, is the limit.

**Horns:**
- Ideal horn loading cuts cone excursion for the same output by √((ka)²/2) = 0.12 (−18 dB) at 40 Hz (ka = 0.169). That is an upper bound, and it needs a mouth circumference of at least λ, i.e. mouth area λ²/4π divided by the boundary factor:

| Mouth area needed | Free space | Half space | Floor + wall | Corner |
|---|---|---|---|---|
| 40 Hz | 5.9 m² | 2.9 m² | 1.5 m² | 0.73 m² |
| 30 Hz | 10.4 m² | 5.2 m² | 2.6 m² | 1.3 m² |

- A smaller mouth only gives roughly one octave of resonant relief, like a port, with an estimated 10–20 ms group delay. That is small next to the room's own 73 ms at 28 Hz.
- A horn's 1.8–2.5 m path adds 5–7 ms of delay that must be aligned to the tops.
- **Key point:** the room already adds 10–14 dB at 25–30 Hz. Put the enclosure's displacement relief at 38–48 Hz, not 28–30 Hz. A sealed or low-Q box with F3 around 40 Hz plus the room's rise gives a roughly flat in-room response to about 25 Hz. A horn or tapped horn tuned to 28–30 Hz would stack on the 27.7 Hz mode.

## 5. Placement

Same total volume velocity in every case, standing ears.

| Layout | G at 28 / 40 / 50 Hz | Seat range at 28 / 40 Hz |
|---|---|---|
| A: front-wall centre | +14 / 0 / +2 | 12 / 17 dB |
| B: front corners | +14 / +1 / +4 | 12 / 19 dB |
| F: front pair at ¼ and ¾ width | +14 / +1 / +2 | 12 / 15 dB |
| H: front + rear pairs at ¼ and ¾ width | 0 / −3 / +1 | 4 / 13 dB |
| D: 4 wall midpoints | −1 / −6 / −7 | 2 / 5 dB |
| E: 4 corners | +1 / −1 / +3 | 6 / 20 dB |

**Recommendation: mono, 4 floor-standing cabinets.**
- **Front pair** at y = 1.45 m and 4.35 m. This cancels the width modes at 29.6, 59.1 and 88.7 Hz and keeps each sub within 1.2 m of its corner top.
- **Rear pair** at the same y positions, flanking the centred aperture.
- **Wiring:** each pair on its own DSP channel (gain, delay, PEQ).
- **Club preset:** weight the front pair to use the 25–32 Hz rise.
- **Ambient preset:** drive all four equally. This suppresses the 27.7 Hz axial mode (seat range 4 dB instead of 12 dB) and its ringing.

**Options I rejected:**
- **Layout D** is the most uniform, but 3 of the 4 midpoints are apertures and it costs about 6 dB at 40–50 Hz.
- **Stacking two subs at z = 0.725 / 2.175 m** does null the vertical modes (confirmed in the model), but it gave no improvement at standing ear height.
- **Cardioid / end-fire:** critical distance is 0.057·√(QV/T) ≈ 1.2 m. Listeners at 2–4 m are in the room's modal field, so directivity does not change the in-room-to-venue ratio.
- **Double-bass array:** a true one needs a 2 × 2 grid per wall (8 or more cabinets). A floor-level approximation (rear pair inverted, 16 ms delay) tightened 40 Hz to −5…−1 dB but lost 2–9 dB at 40–80 Hz. Not justified when the walls already absorb 40–60 %.

## 6. Leakage to the venue

L_venue − L_room ≈ 10·log(S_t / A_v), from a diffuse energy balance. Sound coming back from the venue adds only about +0.1 dB.

- **S_t (transmission area):**
  - Walls: 63.3 m² × 10^(−TL/10) = 1.3–4.0 m².
  - Apertures: 6.3 m² × α_ap, where my impedance estimate gives α_ap = 0.20–0.31 at 30–60 Hz, so 1.3–2.0 m².
  - Total about 2.6–6 m².
- **A_v (venue absorption):** about 312 m² of hard surface at α 0.03–0.08, plus the room's 69.6 m² outer plywood face at α 0.2–0.4 (its panel resonance is about 67 Hz). Total 23–53 m².
- **Result:** the venue sits 6–13 dB below the room, about 8–9 dB centrally. At club level (LZeq 110–112 dB) that is about 100–104 dBZ in the venue at 30–60 Hz. The hard venue's own modes (11.1, 21.4, 22.1, 33.2 Hz …) will give hot and dead spots of about ±10 dB.
- **Walls and apertures leak about equally**, so closing every aperture gains only about 1.5–3 dB. Directivity does essentially nothing to this ratio.

**What does reduce leakage:**
- Layout H: for the same 40 Hz level it puts about 10 dB less energy into the 28 Hz modes. That is the band with the lowest TL (12 dB), and it has a pressure peak across the whole rear wall.
- A high-pass filter at 25–28 Hz.
- Low-frequency absorption in the venue: doubling A_v gives −3 dB.
- Keeping subs at least 1 m from the apertures (not quantified).

## Not verified

- Wall-impedance fit and grazing-absorption model, so the 59 Hz Q is uncertain.
- Aperture absorption α_ap.
- Plywood flexing below 30 Hz.
- Absorption from the audience.
- Every SPL target and regulation figure above is from memory.

Measure in the room before the final EQ: RT per third-octave band, the 59 Hz decay, and the venue level against the room level.
