# Subwoofer typology, driver count, enclosure and power for the sound room

- **Date:** 2026-12-08
- **Question (Andrew):** subs for the ~6.2 × 5.8 m sound room, B&C 21" drivers; how many, which horn typology
  (the eight 00 Simulator types), plus push-push and push-pull; enclosure size and power.
- **Method:** ten Claude Opus agents orchestrated by Claude Fable 5.2 — seven specialists in parallel
  (room physics, drivers, three 00 Simulator groups, amps/DSP, build), then three adversarial reviewers.
  Workflow script: `scripts/workflow-first-pass.js`. Full unedited reports: `reports/01…10`.
  Scratch models the agents wrote: `scripts/` (not unit-tested; two independent modal sums agree within ~1 dB).
- **Status:** first pass (2.9 m ceiling, no stack-height limit) plus a same-day follow-up — see
  "Addendum" at the end, which **supersedes** the first-pass tuning, box volume and placement.
  **Geometry correction (same day):** both passes modelled the room with the front wall on the 5.8 m side and
  three openings. That was wrong. "Addendum 2" re-runs the placement model with the corrected geometry and
  **retracts the placement numbers** in the Addendum (items 4 and 6); cabinet, driver and horn findings are unaffected.

## Evidence base and its limits

- Simulator workspaces (drafts in Andrew's 00 Simulator account, expire ~2026-12-15 unless kept):
  FLH/BLH/offset/stubbed `cmxee9ph20009jv067ggj0ebx` rev 14; tapped/compound/paraflex/MEH
  `cmxee9wuv000ljv065whsu9lh` rev 13; direct radiators `cmxee9uxo000fjv067g0ucym8` rev 14.
- Room model: modal sum with wall impedance fitted to the wall-engine reflection values
  (0.57–0.62 at 20–30 Hz … 0.21 at 100–150 Hz), apertures as a lumped leak. Not validated against a
  measurement; the 59 Hz vertical-mode Q is unresolved (11 to >60 depending on model).
- All simulations are linear. Push-pull distortion cancellation, port compression, power compression
  and horn-throat nonlinearity are **not** simulated. No Hornresp cross-check.
- Level targets, regulations and several commercial references are from memory (flagged in the reports).

## Findings that survived review

1. **The room gives no pressure-vessel gain above ~25 Hz** (aperture Helmholtz ≈ 10.5 Hz), but its damped
   27.7/29.6 Hz mode pair adds ~+10…14 dB at 28–30 Hz for any front-wall source. At 40–45 Hz (modal gap,
   only the 40.5 Hz tangential mode) it adds ~0 dB. Conversion: in-room seat average ≈
   SPL(half-space, 1 m) − 9.5 dB + G(f), with G = +11/+14/+10/+3/0/+2/+5 dB at 25/28/30/35/40/50/55 Hz.
   **40 Hz, not 30 Hz, sizes the system.** Do not add boundary gain on top of G.
2. **Output is displacement-limited at 30–50 Hz for every candidate.** One 21" (2.52 L at 15 mm) tops out at
   115.6/120.6 dB at 30/40 Hz (half-space, 1 m) as a sealed radiator. Horn efficiency saves amplifier power,
   which is not the scarce resource here.
3. **Driver: B&C 21SW152** (Xvar 16 mm ≥ Xmax 15 mm). The 21DS115's Xvar is 11.5 mm, so every 21DS115 figure
   quoted at 15 mm is ~2.3 dB optimistic. 21IPAL: Xvar 15 mm (no real advantage), needs the OEM IpalMod — rejected.
   21SW150 is discontinued. 21" beats 18" by +2.2…4.7 dB usable displacement per driver at lower €/litre.
4. **Vented 21SW152, 350 L net, Fb 29 Hz** (sim): F3 27 Hz; at 90 Vrms (2 kW / 4 Ω) ≈ 127 / 126.4 / 126 dB at
   30/40/60 Hz (1 m half-space); group delay 44/14/5 ms at 30/40/60 Hz incl. 22 Hz HPF. The simulated
   600×130 mm slot is too small (22.5 m/s at 89 V); needs ≥ ~0.11 m². The simulator's "T" max-SPL values are
   inflated (they assume voltage above the amp/driver rating at impedance peaks) — use fixed-voltage numbers.
5. **Driver count:** in-room at 40 Hz ≈ 117 dB per vented driver, ~123 dB for two, ~129 dB for four on the
   front wall (~126.5 dB in the four-position layout). Club target 118–120 dB sine-equivalent.
   Two is the minimum; **four** gives 6–9 dB of headroom (cones well under half excursion) and allows mode control.
6. **Placement matters more than typology.** Seat-to-seat range at 28 Hz: 12 dB for any front-wall-only layout,
   4 dB for front + rear pairs ("layout H"), at the cost of the 28 Hz room gain and ~3 dB at 40 Hz.
   Cardioid/end-fire and a double-bass array are not worthwhile in a room this small and damped.
7. **Leakage is set by the walls and apertures, not the subs:** venue ≈ 6–13 dB below the room
   (≈100–104 dBZ at 30–60 Hz at club level). Walls and apertures leak about equally. Unchecked: neighbours,
   structure-borne paths, Taiwan low-frequency noise limits.
8. **Power:** operating need is small (~100–700 W peak per driver). Specify 4 channels of ≥ 2 kW into 4 Ω
   (≥ 90 Vrms), one driver per channel, DSP on board; one dedicated 220 V / 20 A circuit. Amp rack outside the
   room (fan noise during ambient sessions).

## Typology verdicts (first pass)

| Type | Simulated result (per driver) | Verdict |
|---|---|---|
| Vented direct radiator | 350 L net, F3 27 Hz, ~126–127 dB at 90 V, GD 44 ms @30 Hz | **Recommended** |
| Sealed + Linkwitz transform | 200 L, 116/120.6 dB at 30/40 Hz, GD 19 ms @30 Hz | Best transient; needs ~2× the drivers. Port-plug "ambient mode" worth testing |
| Tapped horn | 507 L net (640–720 L ext.), F3 29 Hz, 129.5 dB @40 Hz, 117 dB @25 Hz, GD 58–72 ms @30 Hz; no valid fold found | Parity per litre with vented; not worth the build risk unless folding is solved |
| Paraflex | 458 L, F3 28 Hz, 128.3 dB @40 Hz (21DS115 at 15 mm → ~126 at Xvar), notch ~115 Hz | Runner-up horn; two resonators, no verified 21" plan |
| Front-loaded horn | ~760 L, F3 37 Hz, 8 dB ripple | Rejected: 0.5 m² mouth vs 5.2 m² needed at 30 Hz |
| Offset-driver horn | ~760 L, F3 35 Hz, 11 dB ripple, GD 50 ms @40 Hz | Rejected |
| Stubbed horn | ~810 L, F3 34 Hz, 10 dB ripple | Best of the front-loaded family, still rejected |
| Back-loaded horn | ~590 L, F3 38 Hz; front and mouth cancel below 40 Hz, comb notch 121 Hz | Rejected |
| Compound horn | 1009 L, +2.5 dB sensitivity, +7.5 dB peak at 105 Hz | Rejected: twice the volume |
| Multiple-entry horn | ~1046 L for two drivers; behaves as two drivers at one throat | Wrong tool for a sub |
| Bandpass 4th/6th | −3 dB band 37–56 Hz / 46–68 Hz | Rejected: cannot hold 28–90 Hz (negative result) |
| Push-push (opposed) | Cancels 245/436 N reaction force at 30/40 Hz at Xmax; not the 1.8 kPa box pressure; no distortion benefit | Mounting option, not a typology. Low value here: cones run ~11 dB below limit, and it forces 2×21 boxes (fewer positions) |
| Push-pull (one inverted) | Cancels even-order distortion (10–25 dB claimed, from memory/patent; unsimulated); exposed motor | Optional refinement; doubling driver count already gives −6 dB H2 / −12 dB H3 |

## Open contradictions (handed to the follow-up)

- **Tuning:** Fb 28–30 Hz (two reviewers) vs 33–36 Hz (one reviewer, because the room already adds 10–14 dB at 28 Hz
  for front-wall layouts). Depends on layout; a removable port extension keeps both open.
- **Placement:** corner stacks under the tops vs four positions. Rear subs need a ~55 Hz low-pass and their own delay.
- **Conversions:** three different half-space→in-room conversions were used; only the modal one is retained.
  Reports 05 and 06 over-state in-room level by 4–12 dB at 40 Hz. Report 06's "2.2 kW coil dissipation in a
  sealed box" is wrong (≈130 W); its venue-spill estimate is 3–8 dB optimistic. Report 07's SBIR-from-venue-shell
  claim and "built into the gap" layout are unsupported.

## To measure before committing

Build one vented 21SW152 box; in the finished room measure seat-averaged response at 28/40/59 Hz against the model,
59 Hz decay, room-to-venue level difference at club level, port noise at the limiter ceiling, a rattle sweep
(6 mm ply, overhead FRP grating and LED fixtures), and T/S of the delivered drivers.

## Addendum (2026-12-08, follow-up pass) — supersedes tuning, volume and placement above

New constraints from Andrew: floor raised 60 mm on a filled slab (cable channels only are hollow) → acoustic
height ≈ 2.84 m; FRP grating / LED structures at 2.10–2.38 m; speakers go in the two front corners where clear
height is 2.10 m, total stack 2.00 m. Four more Opus agents (layout/tuning model, corner cabinet in the simulator,
horn retry, adversarial review): `reports/11…14`, scripts and raw simulator output in `scripts/followup/`,
workflow in `scripts/workflow-followup.js`. Simulator drafts: corner plinth `cmxeffuuz000ljp06aifd1m8b` rev 20;
horn retry `cmxeffjev000djp06ogkfmjpr` rev 12.

**Control reproduced first:** the room model at 2.90 m returned the first-pass G at all 18 frequencies; 2.84 m
changes it by ≤ 1 dB. Vertical mode moves 59.1 → 60.4 Hz (Q ≈ 11.6, assumes ceiling α 0.03 — unverified).

1. **Tuning resolved: Fb 34 Hz.** Simulator: +3.2 dB at 40 Hz, −2.6 dB at 30 Hz, −5.6 dB at 25 Hz vs Fb 29; the room
   covers 25–30 Hz. In-room (flat ±3 dB, 28–80 Hz, cut-only EQ): +1.8 dB for corner layouts, tie with the canceller
   layout; needs a broad −3/−4 dB cut instead of a −10…−12.5 dB notch. Protection high-pass must be **27 Hz BW4**
   (24 Hz lets an Fb 34 box exceed 15 mm at 25 Hz).
2. **Volume: 300 L net is enough** (350 L buys 0.3–0.8 dB — negative result for size).
3. **Sealed rejected as the main mode** (0–2 dB above target with cones at the limit), but a gasketed **port plug**
   (≈370 L sealed, group delay 20/11 ms at 30/40 Hz) is the right ambient-session mode at low level.
4. **Placement: corner stacks alone are the weak point.** With subs only in the front corners, the worst tenth of
   listening positions sit 9.5–13 dB below the average at 40 Hz (11–15 dB at 45–50 Hz); more drivers do not fix it.
   Adding a **rear-corner pair as an inverted, delayed canceller** (start −2.5 dB, 18 ms; optimum robust to ±30 % wall
   impedance, but ±3 ms destroys it → set on site) cuts that to 3.3–5.3 dB at 40 Hz and 5–10 dB at 45–50 Hz, and
   25–50 Hz decay from 0.46 s to 0.20 s. It works below ~50 Hz only. A single rear sub is not a useful compromise.
   Cost: ~6 dB of seat-average headroom vs all four drivers in the front corners.
5. **Cabinet (1×21SW152-4, 300 L net, Fb 34 Hz, 18 mm birch, 408 L gross):** 640 × 656 × 1175 mm + 25 mm feet
   (1.2 m sub, leaves ~0.78 m for the top) or 705 × 717 × 975 mm (1.0 m sub). Slot 604 × 177 mm, centre-line length
   651 mm (L-shaped), 16.6–17.3 m/s peak at 90 V, pipe resonance ~264 Hz. ~88 kg. Mounting the driver high (~0.9 m)
   in the 1.2 m box takes ~3 dB off the 60 Hz vertical mode for listeners lying on the floor.
   At 90 Vrms, half-space 1 m (simulated): 123.6 / 128.6 / 128.3 / 126.6 / 126.2 / 126.5 dB at 30/35/40/50/60/80 Hz.
6. **Expected system (4 boxes, canceller layout, 4 × 2 kW/4 Ω):** ≈125–126 dB flat seat average, worst-tenth
   positions ≈120–122 dB at 40 Hz at that limit — about 6 dB above the 119 dB target.
7. **Horn retry (genuine: 20+ variants, valid fold):** tapped horn "TH-35", 21SW152-4, 3.0 m path, 458 L net,
   folds to 800 × 800 × 1200 mm (768 L ext.); F3 33.6 Hz; +7.4 dB per driver at 40 Hz vs the 350 L/Fb 29 vented
   reference, −1 to −3 dB at 30 Hz, −7 dB at 25 Hz; 140 dB peak at 191 Hz (needs LR4 ≤ 90 Hz), 28 Hz high-pass.
   **Per external litre it ties** a 2×21 vented 600 L box (134.2 dB vs 132.9 dB at 40 Hz at 90 V) and is 6–7 dB
   weaker at 25–30 Hz; driver buried behind an airtight hatch; forces a 1.2 m sub. Rejected for this target.
   Paraflex cannot be folded by the tool (est. ≥ 820 L ext.); offset-driver 580 L and 2.8 dB less — negative results.
8. **Mounting:** opposed push-push in a corner needs ≥ 150 mm to the rockwool wall (100 mm: −0.3 dB) and makes the
   wall-side driver unserviceable in place; front-firing magnet-out push-pull pairs do not fit the baffle. Neither is
   recommended. Single front-firing boxes on M10 steel cone feet in **fixed** cups (reaction ≤ ~430 N at the operating
   point; friction alone is marginal), feet ≥ 50 mm off cable-channel covers; no thin rubber pads (bounce at 29–37 Hz).
   Top speaker on an elastomer pad **plus a positive restraint** (strap), ≥ 50 mm below the grating.

**Corrections recorded by the follow-up review**
- Horn-retry runs were driven at 99.1 Vrms, not 90 V (simulator sets V = √(P·Znom)); absolute SPLs in report 12 are
  0.83 dB high and "V for 15 mm" 10 % low. Horn-vs-reference differences are unaffected.
- The lumped box model reads ~0.9 dB hot vs the simulator; flat-max figures above are already corrected.
- Report 13's 2×21 box: plugged volume is ~715 L, not 790 L, and its 1.0 m version cannot hold two staggered drivers.
- Port velocity differs ~30 % between the two lumped models; the simulator figures are used.

**Still unverified:** canceller delay/gain (model treats walls as purely resistive), ceiling absorption with the
grating, floor-slot end correction (Fb may land 1–2 Hz low → impedance sweep), Taiwan pricing, neighbour/low-frequency
noise limits, all nonlinear behaviour.

**Prototype plan:** build one box; confirm Fb by impedance sweep and check port noise; place it in each of the four
corners in turn and measure transfer functions at ~25 positions at lying and seated heights; combine layouts and
canceller delay/gain offline before building the other three. Then the rattle sweep (20–200 Hz, dwells at
27.7 / 29.6 / 40.5 / 55.3 / 59.1 / 60.4 Hz) on the grating and LED fixtures.

## Addendum 2 (2026-12-08) — geometry correction; retracts placement numbers in the Addendum

Andrew's correction: the **front wall is the long (6.2 m) side**, depth 5.8 m; there are **two openings, in the two
short side walls, centred 2.8 m from the front**. No rear opening was mentioned: solid rear wall is the primary case
(P), "rear opening kept" a sensitivity case (R; within ±0.4 dB of P inside the room). Opening size still assumed
(~1.0 × 2.1 m each). Re-run + independent review: `reports/15`, `reports/16`; scripts `scripts/geomfix/`;
workflow `scripts/workflow-geometry-fix.js`.

**Control:** the unchanged scripts reproduced every stored old-geometry output before the geometry was changed; the
reviewer's own driver code reproduced both the control and the corrected results to 0.1 dB.

| Item | Addendum (wrong geometry) | Corrected |
|---|---|---|
| Room gain, front corners, 28 / 30 / 40 Hz | +13.4 / +9.8 / +1.0 dB | +11.8 / +12.7 / +1.1 dB (peak moves to 30 Hz) |
| Canceller setting | inverted, −2.5 dB, 18 ms | inverted, −2.5 dB, **17.5 ms** |
| Worst-tenth deficit at 28 Hz, corners → canceller | — | 10.0–10.5 → 2.9–3.1 dB |
| Worst-tenth deficit at 40 Hz | 9.5–13 → 3.3–5.3 dB | **11.3–12.5 → 6.1–7.5 dB** |
| Worst-tenth deficit at 45 Hz | 11–15 → 5–10 dB | 12.6–13.7 → 8.8–9.6 dB |
| Worst-tenth deficit at 50 Hz | (as above) | 11.7–11.8 → 11.4–11.7 dB (**no benefit**) |
| 25–50 Hz decay | 0.46 → 0.20 s | 0.48 → 0.26 s |
| Flat max, 4 boxes with canceller, Fb 34 | ≈125–126 dB | 124.7 dB (Fb 29: 125.8 dB) |
| Flat max, 4 drivers in front corners, Fb 34 | ≈132 dB | 131.0 dB |
| Opening leak index (openings vs positions) | +5.7…+7.1 dB | +2.0…+2.2 dB (solid rear wall) |

**What changed physically.** The front pair now cancels the 27.7 Hz width mode and drives the 29.6 Hz depth mode. The
canceller still removes the depth modes, but the second width mode (55.3 Hz) is driven by both pairs and its tail sets
the 40–50 Hz residual, so the benefit at 40–45 Hz is smaller and at 50 Hz is gone. The side openings sit 0.1 m from the
node of the 29.6 Hz depth mode, so they are quiet (−9 to −10 dB re the positions at 28–40 Hz) **[retracted — see Addendum 3: openings are 0.49 m from the node, about −4 dB at 28 Hz]**; removing the rear
opening cuts leakage through openings by ~4 dB (~1.5 dB total if walls leak as much as openings).

**New negative result (reviewer).** At full output the canceller does **not** raise the worst tenth of positions:
118.1 / 114.6 / 110.7 dB at 40 / 45 / 50 Hz with the canceller vs 117.5 / 114.8 / 118.1 dB with all four drivers in the
front corners. Neither layout brings the worst tenth to 119 dB at 45–50 Hz. The canceller's value is evenness and
decay at normal operating level (28 Hz deficit 10 → 3 dB, 40 Hz ~12 → 6–7.5 dB, decay halved), bought with ~6.3 dB of
average headroom. Worst-tenth figures move ±1.5 dB with the density of the position grid.

**Tuning.** Fb 34 still wins clearly for corners-only (+3.6 dB flat, +4.5 dB at the worst 40 Hz positions). With the
canceller it is a tie within model error (Fb 29 +1.1 dB flat; Fb 34 +1.8 dB at the worst 40 Hz positions, faster
decay). Keep Fb 34 and the port-extension option. Fb 34 with the canceller reaches ~15.6 mm at 26.5 Hz in the lumped
model (reads ~10 % high) — at the limit.

**Recommendation stands, with weaker placement claims:** four identical 300 L / Fb 34 boxes; front-corner stacks; rear
pair as an inverted canceller (−2.5 dB, ~17.5 ms, set on site, effective below ~45 Hz). Because the same four boxes can
be re-deployed as two-per-front-corner (+6 dB average, better at 50 Hz, worse evenness and decay), the prototype
measurements should decide between the two layouts, possibly per preset.

**Model limit:** openings are folded into the wall admittance with β 0.12 (close to the wall's own); a real doorway is
more open, so the 29.6 Hz depth mode may ring more than modelled and opening effects are under-stated.

## Addendum 3 (2026-12-08) — exact geometry from the owner's venue model; one sentence of Addendum 2 retracted

The owner supplied the venue's 3-D model. Geometry extracted with `scripts/venue-model/fbx_parse.py`
(`sound_room_geometry.json`); placement model re-run in `scripts/venue-exact/` with the control reproduced
first (byte-identical). Full table: `reports/17-venue-model-exact-geometry.md`.

- Room is 6.24 m wide × 5.81 m deep × 2.84 m; rear wall solid (assumption confirmed). Openings are centred
  3.39 m from the front wall (assumed 2.8 m), 0.97 × 2.16 m each (same area).
- The 2.13 m height limit is a 1.0 m deep soffit along the whole of both side walls, not only the corners.
  Front wall is 0.48 m deep with a 1.94 m wide central recess. Neither is in the acoustic model.
- In-room results move by ≤ 0.4 dB and ≤ 0.02 s, below the robustness spread. No recommendation changes.
  Canceller optimum unchanged (−2.75 dB, 17.75 ms on a fine grid; flat within 0.1 of the objective).
- **Retracted:** Addendum 2's "openings are 0.1 m from the node of the 29.6 Hz depth mode, so they are quiet
  (−9 to −10 dB at 28–40 Hz)". They are 0.49 m from it: about −4 dB at 28 Hz and −13 dB at 40 Hz with
  front corners only. Leak index 25–80 Hz: +1.2 dB (front corners), −0.4 dB (canceller), was +2.2.
- Unconfirmed: which long wall is the front (taken as the louver wall, from the owner's render); whether the
  "Removable" bar-side panels are ever opened during sessions (not modelled).
