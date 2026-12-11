# 49 — Five-sided corner sub: acoustic envelope for the port ("can it be two ports instead of one?")

Date: 2026-12-11. Author: Claude (engineer "envelope", follow-up 8). Scripts and raw output:
`scripts/followup8/envelope/` (results in `scripts/followup8/envelope/results/`).
**Nothing here is measured.** Every number is modelled (lumped / duct model of the box, numerical integration for
end corrections, potential-flow solve for bends), datasheet (driver parameters), or a labelled estimate.
This report is independent of where the port physically goes; it gives the numbers the layout engineers need.

Jargon used: *tuning (Fb)* = the frequency at which the air in the port and the air in the box resonate together;
*end correction* = the extra air just outside each end of a port that moves with it, so the port behaves longer
than it is; *effective length* = physical length + both end corrections; *r* = radius of a circle with the same
area as one port; *k* = end correction divided by r; *lumped* = port air treated as one solid slug;
*distributed* = port air treated as a pipe (it is also slightly springy); *pipe resonance* = the port's own
organ-pipe note; *chuffing* = audible wind noise from the port.

## 1. Verdict

1. **Yes, it can be two ports.** Two ports on one box simply add: what sets the tuning is the sum of
   (area ÷ effective length) over the ports. Air speed, output and tuning are the same as one port **provided the two
   ports have the same effective length** and the same total area. Modelled; cross-checked in the 00 Simulator
   (two ports of 0.0535 m² each gave the same 16.0 m/s as the recorded single port, length 730 mm each).
2. **What must not change is the total area: about 0.107 m².** Peak air speed depends only on total area:
   v ≈ 1.89 ÷ A m/s at a true 90 Vrms (1.71 ÷ A on the basis of the recorded figure). 0.107 m² gives the recorded
   16.0 m/s; 0.09 m² gives 19 m/s; 0.07 m² gives 24.5 m/s; 0.05 m² gives 34 m/s. The estimated loss of output from
   port turbulence grows roughly as 1 ÷ A² (about 1 dB at 0.107 m², 2 dB at 0.07, 3 dB at 0.05 — estimate).
3. **Two ports cost a little length.** Split into two, each port must be about 80 mm longer than the single port
   of the same total area (730 vs 651 mm on the study's convention) — unless the two mouths sit side by side, in
   which case they behave like one mouth and most of that penalty disappears. Port air volume rises from 70 to 78 L.
4. **A short port plus a long port is not acceptable.** The air speed in each port goes as 1 ÷ (its effective
   length), *not* by its area. The short port takes the air and chuffs first; the long one idles and puts its pipe
   resonance into the working band. Example: 400 mm + 1.9 m (equal areas) gives 27.6 and 7.8 m/s and a −10 dB
   hole at 88 Hz. Lengths within about ±10 % of each other are fine (19.4 / 16.0 m/s). Two ports of *different
   area* are fine if their effective lengths are equal.
5. **The real port will be shorter than the study's 651 mm — probably 400–500 mm for one port of 0.107 m²
   (530–600 mm each for two ports).** Three effects the recorded design left out all lower the tuning: the port
   air is itself springy (−1.0 Hz), the mouth sits on the floor (−1.9 Hz), and the other half's mouth is alongside
   (−1.1 Hz). A sharp bend goes the other way (+1.4 Hz). Uncertainty on the built tuning is about ±1.5 Hz, so
   **build the port long and trimmable and set it by impedance sweep with both halves in place.**
6. **Recorded-figure caveat (pipeline finding).** The recorded "16.0 m/s at 90 V" is really a figure for
   **81.7 Vrms**: the simulator converts "2025 W" to volts with the 3.3 Ω coil resistance, not the 4 Ω nominal.
   At a true 90 Vrms the same port runs at **17.7 m/s** and the cone reaches 14.0 mm (not 12.7 mm) with the 27 Hz
   high-pass. All comparisons below are like-for-like, so the area conclusion is unaffected. See section 5.
7. **Sealed or passive radiator: neither is a substitute.** Sealed loses 5–10 dB at 28–40 Hz at the same voltage.
   Passive radiators would have to sweep about 9 L of air; that is three or four 21-inch drone cones and there is
   no face to put them on.

## 2. Envelope table — one port carrying the whole area, 300 L net, 34 Hz

Box and drive: B&C 21SW152-4 in 300 L net, 34 Hz, 27 Hz 4th-order Butterworth high-pass (the study's protection
filter). "True 90 V" = 90 Vrms at the terminals (2025 W into 4 Ω nominal). "Recorded basis" = 81.7 Vrms, the
voltage the recorded simulator run actually used — compare this column with the recorded 16.0 m/s.

| Total area m² | Length, study convention (k 1.45, lumped) mm | Tuning if built to that length (port air as a duct) Hz | Realistic length A mm | Realistic length B mm | Peak air speed, true 90 V m/s | Peak air speed, recorded basis m/s | Air travel at the mouth, peak mm | Pipe resonance c/2L Hz | Pipe resonance incl. ends Hz | Port air L | Est. output lost to port turbulence at 30–40 Hz, K 0.5 / 1 / 1.5 dB |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.030 | 116 | 34.0 | 62 | 10 | 63.0 | 57.2 | 300 | 1477 | 665 | 3 | 3.6 / 5.1 / 6.1 |
| 0.040 | 180 | 33.9 | 116 | 55 | 47.2 | 42.9 | 225 | 952 | 499 | 7 | 2.5 / 3.8 / 4.7 |
| 0.050 | 247 | 33.8 | 173 | 105 | 37.8 | 34.3 | 180 | 695 | 399 | 12 | 1.8 / 2.9 / 3.7 |
| 0.060 | 315 | 33.7 | 232 | 158 | 31.5 | 28.6 | 150 | 544 | 333 | 19 | 1.4 / 2.3 / 3.0 |
| 0.070 | 385 | 33.6 | 290 | 211 | 27.0 | 24.5 | 129 | 445 | 285 | 27 | 1.1 / 1.8 / 2.5 |
| 0.080 | 456 | 33.5 | 349 | 264 | 23.6 | 21.5 | 113 | 376 | 249 | 36 | 0.8 / 1.5 / 2.0 |
| 0.090 | 528 | 33.3 | 406 | 318 | 21.0 | 19.1 | 100 | 325 | 222 | 48 | 0.7 / 1.2 / 1.7 |
| 0.100 | 601 | 33.1 | 462 | 370 | 18.9 | 17.2 | 90 | 286 | 200 | 60 | 0.6 / 1.0 / 1.5 |
| **0.1069 (recorded slot)** | **651** | 33.0 | 500 | 405 | **17.7** | **16.1** | 84 | 263 | 187 | 70 | 0.5 / 0.9 / 1.3 |
| 0.110 | 674 | 32.9 | 517 | 421 | 17.2 | 15.6 | 82 | 254 | 181 | 74 | 0.5 / 0.9 / 1.3 |
| 0.120 | 748 | 32.7 | 570 | 471 | 15.7 | 14.3 | 75 | 229 | 166 | 90 | 0.4 / 0.8 / 1.1 |
| 0.130 | 822 | 32.4 | 621 | 519 | 14.5 | 13.2 | 69 | 209 | 154 | 107 | 0.4 / 0.7 / 0.9 |

How to read the length columns:

- **Study convention** — what the recorded design and the simulator assume: 0.85 r inside + 0.6 r outside, port air
  as one slug. Use it only to compare with the recorded 651 mm.
- **Realistic A** — mouth flush in the big front face *and on the floor* (computed k_out 1.15), inner end as the
  study (k_in 0.85), port air as a duct. Use for a mouth that is well away (≥ 0.35 m) from the dividing wall.
- **Realistic B** — as A, plus the other half's mouth right alongside across the dividing wall, or a mouth on the
  short end face beside the side wall (computed k_out 1.5–1.6), and an inner end that runs along a panel
  (k_in ≈ 1.0, estimate). Expect the built length between A and B. All are straight-port lengths; for bends see 3(d).
- The peak air speed is at 33.4 Hz in every row; across 25–60 Hz it is lower everywhere else.
- Speed does not depend on the end corrections or on the number of ports — only on total area (and on box losses
  and the high-pass filter, see section 6).

**Air-speed criterion used.** Clean: at or under about 17 m/s (5 % of the speed of sound — the classic limit
attributed to R. H. Small, "Vented-Box Loudspeaker Systems", JAES 1973; cited from memory, not re-read; it is
also the 00 Simulator's default warning line, whose documentation says "15 to 20 m/s is typical and higher for
flared ports"). Likely audible on bare sine tones: 25–30 m/s and above (hobby and trade guidance, e.g. the
diyAudio wiki "How to get a vent that doesn't chuff" and Speaker Box Lite's port guide quote 17–25 m/s as the
onset and about 30 m/s as a PA upper limit; these are rules of thumb, not measurements). With music, port noise
at these levels is partly masked by 125+ dB of bass. No grille is planned over the port, which helps (a grille
adds its own noise).

**Loss and compression risk.**
- Friction on the port walls is negligible at any area in the table (wall-loss Q of 250–600 against a box-loss
  Q of about 8). Two, three or four ports do not change that. Negative result: wall friction is not a reason to
  avoid multiple ports.
- What matters is turbulence at the two ends at high level. Estimated with a simple "exit loss" (pressure drop
  K × ½ρv²; K ≈ 0.5 well-rounded ends, 1 plain edges, 1.5 sharp edges plus a sharp bend — handbook-style
  estimates, not measured): about 1 dB of output lost at 0.107 m², 2 dB at 0.07 m², 3 dB at 0.05 m². Round every
  port edge with the biggest radius that fits (≥ 20 mm; 40 mm+ on the mouth if possible).
- At full drive the air at the mouth travels ±84 mm (0.107 m²). No practical roundover avoids flow separation at
  that level; the roundover lowers the noise and loss, it does not remove them.

**First pipe resonance.** For every area up to 0.13 m² as a single straight port it is 150 Hz or higher, more than
half an octave above a 100–120 Hz crossover. Smaller area means a shorter port and a higher, safer pipe
resonance. Keep any single port under about 0.9 m effective length (pipe resonance ≥ 190 Hz) — see 3(b).

## 3. The two-port questions

### (a) Two identical ports vs one of the same total area (0.1069 m² total)

| Ports | Area each m² | Length each, study convention mm | Length each, port air as a duct mm | Total port air L | Peak speed (true 90 V) m/s | Pipe resonance c/2L Hz |
|---|---|---|---|---|---|---|
| 1 | 0.1069 | 651 | 600 | 70 | 17.7 | 263 |
| 2 | 0.0535 | 730 (+78) | 670 | 78 | 17.7 | 235 |
| 3 | 0.0356 | 764 (+113) | 701 | 82 | 17.7 | 224 |
| 4 | 0.0267 | 785 (+134) | 719 | 84 | 17.7 | 218 |

Why longer: the end correction scales with the size of each mouth, so two small mouths get less "free" length
than one big one, and the port itself must make up the difference. With realistic end corrections two ports of
0.0535 m² come out at about **600 mm each** (mouths on the floor, far apart), **530 mm** (mouths close together or
beside a wall), or **490 mm** (the inner port of four in an assembled stack pair). Losses: unchanged for practical
purposes. Air speed: unchanged. Simulator cross-check: 729.5 mm each, 16.04 m/s, 235 Hz (own model: 729.5 mm,
16.05 m/s on the recorded basis, 235 Hz).

If the two mouths are side by side in the same face they load each other: computed outer end correction for two
231 × 231 mm mouths rises from k 0.84 (alone) to 1.10 (36 mm apart), 1.04 (100 mm), 0.96 (300 mm), 0.92 (600 mm).
Two mouths 36 mm apart are, acoustically, nearly one mouth.

### (b) Two ports of different length and/or area

How they combine (derivation): both ports see the same pressure difference (box pressure inside, room outside).
Each port is an acoustic mass M = ρ × L_eff ÷ A. Masses in parallel add as reciprocals:
1/M_total = Σ A_i ÷ (ρ L_eff,i). Tuning Fb = (c ÷ 2π) × √( Σ(A_i ÷ L_eff,i) ÷ V_box ).
The air speed in port i is (pressure) ÷ (ω ρ L_eff,i) — the area cancels. So:

- **speed in each port ∝ 1 ÷ its effective length**; v_i = v_single × L_eff,single ÷ L_eff,i, where "single" is
  the one-port design of the same total area (L_eff 0.919 m, 17.7 m/s);
- for a given peak speed, unequal lengths always need *more* total area than equal lengths;
- shortening one port forces the other to grow much faster than in proportion.

| Case (total 0.1069 m²) | Port 1: area, length | Port 2: area, length | Speed 1 / 2 m/s (true 90 V) | Worst change in output 28–120 Hz vs one port |
|---|---|---|---|---|
| equal, equal | 0.0535, 730 mm | 0.0535, 730 mm | 17.7 / 17.7 | +0.4 dB |
| mild mismatch | 0.0535, 650 mm | 0.0535, 826 mm | 19.4 / 16.0 | +0.4 dB |
| | 0.0535, 550 mm | 0.0535, 1024 mm | 22.0 / 13.4 | +0.5 dB |
| short + long | 0.0535, 450 mm | 0.0535, 1444 mm | 25.4 / 9.9 | −7.2 dB at 111 Hz |
| short + long | 0.0535, 400 mm | 0.0535, 1896 mm | 27.6 / 7.8 | −9.9 dB at 88 Hz |
| areas 2:1, same effective length | 0.0713, 700 mm | 0.0356, 764 mm | 17.7 / 17.7 | +0.3 dB |
| areas 2:1, big one short | 0.0713, 500 mm | 0.0356, 1922 mm | 22.6 / 7.8 | −9.2 dB at 86 Hz |
| areas 2:1, small one short | 0.0356, 400 mm | 0.0713, 1150 mm | 29.3 / 11.9 | +1.9 dB at 120 Hz |

(Lengths on the study convention, lumped; the output comparison uses the duct model for both.)

Verdict: a deliberately short + long pair is **not acceptable** — the short port chuffs (25–29 m/s where a
matched pair gives 17.7) and the long port's half-wave resonance (c ÷ 2L: 119 Hz at 1.44 m, 90 Hz at 1.9 m) lands
in or next to the working band. **Rule for the layout: match effective lengths within ±10 %; keep every port
under about 0.9 m.** Note that "same effective length" is not "same physical length" when the mouths are in
different places: a mouth beside the side wall or beside the other half's mouth has 40–100 mm more outer end
correction than a lone mouth on the floor (section 3e), so that port should be physically shorter by that much.

A practical test for a built pair: block one port at a time and measure the tuning by impedance sweep. For two
equal-area ports each alone should give the same tuning (about 24 Hz); for unequal areas the two single-port
tunings should be in the ratio √(A1 ÷ A2). If they are not, the port with the higher single-port tuning is the
one that will run fast.

### (c) Triangular or trapezoidal cross-section (ports built into a corner)

- **Inertia / tuning: unchanged.** For a straight port of constant cross-section the acoustic mass is ρL ÷ A
  whatever the shape (the air moves as a slug at 34 Hz; the viscous layer on the walls is 0.4 mm thick). Use the
  geometric area.
- **End correction: shape matters only slightly.** Computed outer end correction for 0.1069 m² in a large face:
  square k 0.84; trapezium 400/200 × 356 mm k 0.83; triangle with a 45° apex k 0.81; right-isosceles triangle
  (legs 462 mm) k 0.80; the recorded 604 × 177 slot k 0.77; tall 170 × 629 slot k 0.76. So a triangular port
  needs about 5–8 mm more length than a square one of the same area. Negligible.
- **Losses: slightly worse, not importantly.** A right-isosceles triangle has 21 % more wall than a square of
  the same area (hydraulic diameter 0.586 × leg vs 0.707 × leg for the equivalent square). Wall friction is
  negligible anyway. At high level the sharp 45° corner carries little flow, so the triangle behaves like a port
  of slightly smaller area — estimate 5–10 % (guess, not modelled). Fill the acute corner with a fillet and size
  the triangle about 10 % over.
- **Buildability note for the layout:** a triangular port in the sharp 45° corner at the room-corner end of the
  box cannot reach an open face directly (that corner touches only the wall-side panel and the dividing wall);
  it would need a run along the dividing wall to the front face. Its mouth would then be right next to the other
  half's mouth — fine acoustically (use "Realistic B" lengths).

### (d) A 90° bend or a fold

Computed with a potential-flow (Laplace) solve of the bent duct, bend in the thin direction of a slot of height h:

| Shape | Acoustic length compared with the centre-line length |
|---|---|
| sharp 90° bend, square outer corner | **0.44 h shorter** |
| sharp 90° bend, outer corner half cut off at 45° | 0.43 h shorter |
| 90° bend, outer corner fully mitred at 45° | 0.25 h shorter |
| 180° fold round a thin divider, turn-round gap = h | the whole turn beyond the divider tip acts as 1.1 h |
| same, gap 0.75 h / 0.5 h | 1.2 h / 1.45 h |

So a bend does **not** add length beyond the centre line; it takes a little away, because the air cuts the
corner. For the recorded L-shaped slot (h = 177 mm) that is 78 mm, worth about +1.4 Hz of tuning. A 135° turn
(the angle that occurs naturally in this cabinet) was not solved; expect roughly half the 90° figure (guess).
Size the turn-round gap of a fold at least equal to the port height.

Turbulence: a sharp bend is the worst single feature for port noise. Handbook steady-flow loss coefficients
(from memory — Idelchik / Crane style values, not re-read): sharp 90° mitre about 1.1–1.3 velocity heads;
radiused bend (inner radius ≥ the duct height) or turning vane about 0.2–0.4; 180° sharp fold about 2. In the
loss estimate of section 2 a sharp 90° bend moves K from about 1 to about 2 (roughly doubling the compression:
0.9 → 1.6 dB at 0.107 m²; 1.8 → about 3 dB at 0.07 m²). **Prefer a straight port; if it must bend, bend once,
radius the inside corner, and do not reduce the area through the bend.** The recorded rectangular design already
had one sharp bend, so "no worse than the recorded design" allows one.

Port volume rule: the folded part still displaces box volume. With the realistic lengths (400–500 mm for one
port) a straight port should fit along the dividing wall (1.03 m available) without any fold.

### (e) Mouth on the short end face; ports of the two halves next to each other

- **Phase / summation with the driver.** The end face is 45° from the baffle and at most about 0.6 m from the
  cone centre. At 34 Hz the wavelength is 10 m; the two sources are 0.06 wavelengths apart. Loss of summed output
  in the worst direction is under 0.15 dB at 34 Hz, and the port contributes little above 50 Hz. In a room corner
  it is immaterial. **A mouth on the end face is acoustically as good as one on the front.**
- **End correction is larger there.** The end face is narrow and its mouth sits in a three-way corner (face,
  floor, side wall). Computed k_out: 1.46 for a 170 × 629 mm mouth (0.107 m²), 1.56 for 170 × 315 mm
  (0.0535 m²) — against 1.15 for a mouth on the front face at the floor and 0.6 assumed by the study. The port
  must be 40–60 mm shorter than the same port on the front face. The side wall there is the room's rockwool
  wall; if it is soft at 34 Hz the mirror effect is weaker and the figure moves back toward 1.15 (unknown).
- **Air blast along the wall.** A mouth on the end face blows ±84 mm of air at up to 18 m/s along the side wall
  surface, 18 mm from it. Anything loose on that wall (fabric, rockwool facing) will flap. Estimate, flagged for
  the practical reviewer.
- **Two halves' mouths next to each other (stack pair, driven together).** The dividing plane acts as a mirror,
  so each mouth sees more outside air mass. Computed tuning shift when the second half is put in place: 34.0 →
  32.5 Hz for 300 × 356 mm mouths 30 mm from the dividing plane; 34.0 → 33.0 Hz for 604 × 177 mm mouths; 34.0 →
  33.4 Hz if the mouths are 350 mm from the dividing plane. **Consequences:** (i) design the length for the pair,
  not the single half; (ii) measure and trim with both halves assembled and both driven; (iii) one half used
  alone will tune 0.5–1.5 Hz higher — harmless.
- **Four ports (two per half).** Computed k_out with two 231 × 231 mm mouths per half on the floor: inner port
  (next to the dividing plane) 1.92, outer port (400 mm further out) 1.58. The difference is 44 mm of effective
  length in about 0.9 m (5 %), so the two ports of one half run at speeds 5 % apart if cut to the same length.
  Acceptable; or cut the inner port 40 mm shorter.
- The other corner's stack is 5 m away: its effect on the end correction is under 5 mm. Ignore.

### (f) Giving up the port

**Sealed.** With the port left out the box is about 370 L sealed. At a true 90 Vrms with the 27 Hz high-pass
(own model): 114.6 / 116.2 / 118.4 / 120.4 dB at 28 / 30 / 34 / 40 Hz against 119.9 / 123.8 / 128.7 / 128.8 dB
vented — a loss of **5.3 / 7.7 / 10.4 / 8.4 dB**. The sealed cone also exceeds its 15 mm limit from 28 to about 38 Hz
(16.0 mm at 34 Hz), so the usable voltage drops to 67–80 V there and the real loss at the limit is 6.2 / 9.7 /
11.6 / 8.4 dB. To get the vented output back would take about three times the drivers and boxes. Sealed remains
what the README already says it is: a quiet-session mode via a port plug, not the main mode. (Control: the
recorded sealed run, 112.4 / 116.1 / 118.1 / 119.5 dB at 25/30/35/40 Hz, is reproduced as 112.3 / 116.0 / 118.1 /
119.5.)

**Passive radiator** (a drone cone with no motor that replaces the port air). At 34 Hz and full drive the port
air sweeps about **9.0 L peak**; the driver itself sweeps 2.5 L at its limit. A drone therefore needs about 3.6
times the driver's swept volume: one 21-inch drone would have to move ±46 mm (impossible), two ±24 mm (only
with special long-throw units), three or four ±10–13 mm with ordinary 21-inch suspensions. Modelled output with
generic drones (assumed: same cone area and suspension as the driver, loss Q 7) is 2.4–5.3 dB below the port at
34 Hz and 3.6–10.5 dB below at 30 Hz for four down to one drone; with softer low-loss drones (assumed 3× the
compliance, Q 15) two units come within 1–2 dB at 30–40 Hz but need ±24 mm. Each drone also puts a notch at its
own resonance (15–26 Hz) and steepens the roll-off below tuning. The front face (0.705 × 0.975 m) holds one
21-inch frame (553 mm), not two, and the other open face is 0.19 m wide. **Rejected: no room, extra cost of two
to four drone units per box, and no gain over a port.** Drone parameters are assumptions; no specific product
was modelled.

## 4. Method

- **Box model** (`model.py`): standard electro-mechano-acoustic circuit of driver + box + ports. Driver
  parameters are exactly those embedded in the study's recorded simulator run (B&C datasheet values:
  Re 3.3 Ω, Bl 32.5 Tm, Mms 0.46 kg, Cms 51 µm/N, Rms 13.6 kg/s, Sd 0.168 m², Le 1.5 mH; 0.1 Ω cable). Air:
  1.2 kg/m³, 343 m/s. Box loss: one leak resistance, Q 8.35, fitted to the recorded run's box impedance
  (0.012 dB rms). Any number of ports in parallel; each either a lumped mass or a lossless duct with the
  end-correction masses at its ends. Optional level-dependent end loss solved by iteration (first-harmonic
  equivalent resistance of a K·½ρv² pressure drop).
- **Envelope** (`02_envelope.py`): only total port area changes; length follows to hold 34 Hz.
- **Two ports** (`03_two_ports.py`): total area held at 0.1069 m²; one property changed per row.
- **End corrections** (`04_shape_endcorr.py`): low-frequency radiation mass of a flat mouth in a large face =
  (1 ÷ 2πS) × double integral of 1/R over the mouth, plus the same integral to every in-phase neighbour or mirror
  image (floor, side wall, dividing plane). Checked against the textbook circle (0.8488 r → 0.849) and square
  (0.4732 √S → 0.473) and the closed form for the 604 × 177 rectangle (141.7 mm → 141 mm).
- **Bends** (`05_bend_laplace.py`): 2-D potential flow in the bent duct, own conjugate-gradient solver; checked on
  a straight duct (exact).
- **Sealed / passive radiator** (`06_sealed_pr.py`), **as-built tuning and pair lengths** (`07_asbuilt_and_pairs.py`).
- Tools: python3 + numpy only (scipy and matplotlib are not installed).

## 5. Control check (done before any new result)

Target: the study's recorded rectangular box — 300 L, 34 Hz, slot 604 × 177 mm (0.106908 m²), length 651.2 mm,
"2025 W", 27 Hz high-pass; 00 Simulator run `cmxefokvk0021jp06fqpl4mt5` (copied to
`results/control_recorded_run3_final_COPY.json`).

| Quantity | Recorded | Own model | Live simulator re-run 2026-12-11 |
|---|---|---|---|
| Tuning from area and length | 34.0 Hz | 34.000 Hz | 34 Hz |
| Port length for 34 Hz | 651.2 mm | 651.2 mm | 651.2 mm |
| Pipe resonance c/2L | 263.4 Hz | 263.4 Hz | 263.4 Hz |
| Peak port air speed, 27 Hz high-pass | 16.02 m/s at 33.1 Hz | 16.05 m/s at 33.4 Hz (at 81.75 V) | 16.04 m/s at 33.5 Hz |
| Peak port air speed, 24 Hz high-pass | 16.6–17.3 m/s (report 13, nine boxes) | 16.9 m/s (at 81.75 V) | — |
| Cone travel maximum | 12.73 mm | 12.74 mm (at 81.75 V) | — |
| Output 20–120 Hz | curve | within 0.17 dB (at 81.75 V) | — |
| Electrical impedance 20–120 Hz | curve | within 3 % (0.1 % away from the peaks) | — |

The control reproduces — **but only at 81.75 Vrms, not 90 Vrms.** With 90 Vrms my model reads 10.1 % (0.84 dB)
higher at every frequency: 17.7 m/s, 14.0 mm. Evidence that the recorded run used 81.75 V for the cone and port:

1. the simulator's own documentation: "Load voltage … V = √(P × R)" with R "the effective DC resistance of the
   wired driver load" — √(2025 × 3.3) = 81.75 V;
2. a live re-run at 2454.5 W (= 90² ÷ 3.3) gives 17.66 m/s, equal to my model at 90 V (17.68 m/s);
3. a force balance on the simulator's own numbers at 33.2 Hz: its current (15.26 A, which is where the study's
   "90 V" came from) would give 701 N of motor force, but its cone and box-pressure figures need at most 638 N —
   ratio 0.909 = 81.75 ÷ 90. Its current/impedance outputs and its motion outputs are for two different voltages.

This also explains the README note "the lumped box model reads ~0.9 dB hot vs the simulator": it was not hot;
the simulator tables are for 0.84 dB less drive than labelled. **For the lead:** recorded "at 90 V" levels are
about 0.8 dB conservative, and recorded cone travel and port speed are 10 % optimistic (rectangular design at a
true 90 V: 17.7 m/s, 14.0 mm at 26.9 Hz with the 27 Hz high-pass — still under the 15 mm limit). I have not
edited the README or earlier reports. Confidence: high (three independent lines), but it is my inference about a
third-party tool; a one-line question to the simulator's author would settle it.

Other simulator cross-checks (temporary overrides, nothing saved; `results/00audio_crosscheck_2026-12-11.json`):

| Case | Simulator | Own model (recorded basis) |
|---|---|---|
| one port 0.07 m² | 385.1 mm, 24.50 m/s, 445 Hz | 385 mm, 24.5 m/s, 445 Hz |
| two ports 2 × 0.053454 m² | 729.5 mm each, 16.04 m/s, 235 Hz | 730 mm each, 16.05 m/s, 235 Hz |
| control port as a duct, length held | tuning at or below 32.4 Hz; duct resonance 186.7 Hz | 33.0 Hz; 187 Hz |

The last row disagrees by at least 0.6 Hz. The simulator treats the whole effective length, including the
end-correction air, as springy pipe; my model makes only the air inside the port springy (an energy-method hand
check gives 33.0 Hz for mine and 32.3 Hz for the simulator's assumption). I believe 33.0 Hz is nearer, but treat
the distributed-port shift as −1.0 to −1.7 Hz.

Where the recorded design would really tune, one effect at a time (own model, `results/07_asbuilt_and_pairs.txt`):
as designed 34.0 Hz → port air as a duct 33.0 → mouth on the floor 31.1 → sharp bend (78 mm shorter) 32.5 →
second box's mouth alongside 31.4 Hz. The README already warned "Fb may land 1–2 Hz low"; this puts numbers on it.

## 6. Limits and uncertainty

- **Nothing measured.** Small-signal model only, apart from the one estimated turbulence term.
- **Air speed** is sensitive to things other than area: box loss Q of 5 / 8.35 / 15 gives 14.1 / 17.7 / 21.3 m/s
  at 0.107 m² (real large plywood boxes are usually Q 5–10, so the table is more likely high than low); a 24 Hz
  instead of 27 Hz high-pass gives 18.6 m/s; ±20 L of net volume changes the speed by under 1 %. Relative
  comparisons between port options are much firmer (a few %) than the absolute figure (about ±20 %).
- **Net volume** is not set by this report. For reference, port air is 70 L (one port, study length), 78 L (two
  ports), or about 45–55 L at the realistic lengths; the shorter realistic port returns 15–25 L to the box
  compared with Addendum 9's 78 L "port and shelf" allowance (which included the wood). ±20 L of net volume moves
  the tuning by ∓1.1 Hz with the same port.
- **End corrections** assume a mouth in a large rigid flat face with rigid floor and walls. The real face is
  1.41 m wide with a second box above it — close enough; allow ±15 % on each end correction, i.e. about ±40 mm
  of port length or ±0.7 Hz. The inner-end figures (0.85–1.0 r) are textbook values, not computed for this box.
  The rockwool side wall may not act as a mirror at 34 Hz. Overall built-tuning uncertainty about ±1.5 Hz →
  trim on the prototype.
- **Turbulence loss** (K model) is an order-of-magnitude estimate; real ports can do better (good flares) or
  worse (sharp bends, asymmetric flow). The chuffing thresholds are rules of thumb.
- **Bends**: 2-D solve, bend in the thin direction only; a bend in the wide direction of a slot, or a 135° turn,
  was not solved. A probe of "inner port end facing a panel" was tried and discarded (the 2-D geometry created
  an artificial side channel); use the rule of thumb instead: keep the inner end at least one port height
  (smaller dimension) away from any facing panel, and away from the driver's magnet.
- **Not modelled**: panel flexing, standing waves inside the box (the long 1.03 m dimension has its first
  internal mode near 170 Hz, close to the pipe resonances — keep the inner port end away from the box's
  mid-length if convenient), coupling between the cone and the port mouth, the port plug for sealed mode, heat.
- **Driver removal, door width, grille**: not affected by anything here (geometry engineers' scope).

## 7. Points for other engineers (JSON)

Full file: `scripts/followup8/envelope/results/envelope_points.json` (all columns). Compact copy — area m²,
lengths in metres for ONE port carrying the whole area, speeds in m/s:

```json
{"box": "21SW152-4, 300 L net, 34 Hz, 27 Hz BW4 high-pass", "status": "modelled, not measured",
 "speed_rule": "v_peak = 1.89 / A_total at true 90 Vrms; 1.71 / A_total on the recorded (81.75 V) basis; independent of port count",
 "length_rule": "sum(A_i / Leff_i) = 0.1164 m for 34 Hz in 300 L (lumped); Leff_i = L_i + (k_in + k_out) * sqrt(A_i/pi); keep all Leff_i equal; subtract ~8 % for the port-air-as-duct effect at 0.107 m2 total",
 "k_values": {"study": [0.85, 0.60], "front_face_on_floor": [0.85, 1.15], "beside_other_half_or_side_wall": [1.0, 1.55], "inner_of_four_ports": [1.0, 1.9]},
 "points": [
  {"area": 0.03, "L_study": 0.116, "L_real_A": 0.062, "L_real_B": 0.010, "v_90V": 63.0, "v_recorded_basis": 57.2},
  {"area": 0.04, "L_study": 0.180, "L_real_A": 0.116, "L_real_B": 0.055, "v_90V": 47.2, "v_recorded_basis": 42.9},
  {"area": 0.05, "L_study": 0.247, "L_real_A": 0.173, "L_real_B": 0.105, "v_90V": 37.8, "v_recorded_basis": 34.3},
  {"area": 0.06, "L_study": 0.315, "L_real_A": 0.232, "L_real_B": 0.158, "v_90V": 31.5, "v_recorded_basis": 28.6},
  {"area": 0.07, "L_study": 0.385, "L_real_A": 0.290, "L_real_B": 0.211, "v_90V": 27.0, "v_recorded_basis": 24.5},
  {"area": 0.08, "L_study": 0.456, "L_real_A": 0.349, "L_real_B": 0.264, "v_90V": 23.6, "v_recorded_basis": 21.5},
  {"area": 0.09, "L_study": 0.528, "L_real_A": 0.406, "L_real_B": 0.318, "v_90V": 21.0, "v_recorded_basis": 19.1},
  {"area": 0.10, "L_study": 0.601, "L_real_A": 0.462, "L_real_B": 0.370, "v_90V": 18.9, "v_recorded_basis": 17.2},
  {"area": 0.106908, "L_study": 0.651, "L_real_A": 0.500, "L_real_B": 0.405, "v_90V": 17.7, "v_recorded_basis": 16.1},
  {"area": 0.11, "L_study": 0.674, "L_real_A": 0.517, "L_real_B": 0.421, "v_90V": 17.2, "v_recorded_basis": 15.6},
  {"area": 0.12, "L_study": 0.748, "L_real_A": 0.570, "L_real_B": 0.471, "v_90V": 15.7, "v_recorded_basis": 14.3},
  {"area": 0.13, "L_study": 0.822, "L_real_A": 0.621, "L_real_B": 0.519, "v_90V": 14.5, "v_recorded_basis": 13.2}],
 "two_ports_of_0.0535_each": {"L_study": 0.730, "L_study_duct": 0.670, "L_real_A": 0.599, "L_real_B": 0.531, "L_inner_of_four": 0.487}}
```

## 8. Files

- `scripts/followup8/envelope/model.py` — the box/port model
- `01_control.py`, `02_envelope.py`, `03_two_ports.py`, `04_shape_endcorr.py`, `05_bend_laplace.py`,
  `06_sealed_pr.py`, `07_asbuilt_and_pairs.py` — run in that order from the folder (01 writes the fitted loss)
- `results/*.txt`, `results/*.json` — outputs; `results/00audio_crosscheck_2026-12-11.json` — simulator
  cross-check (hand-transcribed headline values, run IDs inside); `results/control_recorded_run3_final_COPY.json`
  — copy of the study's recorded run used as the control

Sources named: R. H. Small, "Vented-Box Loudspeaker Systems", J. Audio Eng. Soc., 1973 (5 % of sound speed
limit; from memory). 00 Simulator documentation, "Ports and end correction", "Port Velocity" and "Controls and
fields › Input power" (read 2026-12-11). diyAudio wiki, "How to get a vent that doesn't chuff"; Speaker Box
Lite, "Port area calculation guide" (rule-of-thumb thresholds, found by web search 2026-12-11, not peer
reviewed). Bend loss coefficients: general fluid-handbook values from memory (Idelchik; Crane TP-410), not re-read.
