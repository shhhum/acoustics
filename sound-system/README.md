# Sound-room loudspeaker study (subs, tops, horn, amplifiers, placement)

> **Location note (2026-12-11):** this study moved from
> `room-acoustics/docs/research/2026-12-08-subwoofer-typology/` to `sound-system/` at the repo root. Internal
> layout is unchanged (`report/`, `reports/`, `scripts/`). Hard-coded paths in the two control scripts and the
> recorded workflow scripts were updated to the new location; recorded outputs (`*_out.txt`, JSON results)
> were left as produced. Start with the newest addendum at the end of this file: later addenda supersede
> earlier text. The readable summary is `report/index.html` (EN / 繁中).

## First pass (2026-12-08): subwoofer typology, driver count, enclosure and power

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
   25–50 Hz decay from 0.46 s to 0.20 s (**decay comparison retracted in Addendum 5**: un-equalised vs canceller). It works below ~50 Hz only. A single rear sub is not a useful compromise.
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
| 25–50 Hz decay (**retracted as a benefit, see Addendum 5**) | 0.46 → 0.20 s | 0.48 → 0.26 s |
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
decay at normal operating level (28 Hz deficit 10 → 3 dB, 40 Hz ~12 → 6–7.5 dB, decay halved — **retracted in Addendum 5**), bought with ~6.3 dB of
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

## Addendum 4 (2026-12-08) — tops (low-mid, mid, high) and 2-point vs 4-point

Team: five Opus specialists (coverage model, low-mid/mid simulations, HF section, full-range horns, reference
survey), one architect, two adversarial reviewers; orchestration in `scripts/workflow-tops-design.js`.
Reports `reports/18`–`25`. Scripts and data: `scripts/tops/<role>/` (the reports cite the session scratchpad
path `…/scratchpad/tops/…`; the same files are here). 00 Simulator drafts: "Sound room tops - low-mid and mid"
(`cmxeicoze0001jn06phjry7rb`, rev 21) and "Sound room tops - full-range horns" (`cmxeicvjo0007jn06w1xcl71s`, rev 11).

**Evidence limits.** Nothing is measured. The coverage model is an image-source model (empty room, parametric
directivity, room 6.2 × 5.8 m with openings at 2.8 m — run before the exact geometry of Addendum 3; only the
opening-spill figure depends on that). The simulator is lumped/1-D and has no compression-driver model: the
whole mid/high horn band rests on datasheets. Prices are a mix of quoted web prices and assumptions; amplifiers
and DSP are not costed; availability in Taiwan was not checked.

### Recommendation (lead's synthesis; where the reviewers disagree is stated)

Per top, a 3-way with a coaxial compression driver, built as two boxes on the **1.0 m sub variant** (stack 2.0 m):

| Band | Range | Driver | Loading | Sens. | Max peak, 1 m free field |
|---|---|---|---|---|---|
| Low-mid | 100–400 Hz | 2 × B&C 12NW100 | vented, 110 L net, Fb ≈ 52 Hz | 95.4 dB/2.83 V | 127.3 dB |
| Mid | 400 Hz–4 kHz | B&C DCX464 (mid section) on B&C ME464 horn, 70° × 55° | horn, 300 Hz cutoff | 111.1 dB/W (datasheet) | 137.5 dB |
| High | 4–18 kHz | DCX464 (HF section), same horn | horn | 111.4 dB/W (datasheet) | 133.4 dB |

- Lower box ≈ 0.42 m tall (two 12" side by side, mounted high), upper box ≈ 0.58 m (horn 575 × 505 × 460 mm);
  footprint ≈ 0.70 × 0.72 m; total ≈ 82 kg, hence two boxes and a wall strap. Toed in 45°, horn axis aimed at
  0.9 m height at the room centre.
- Crossovers LR4 at 100–120 Hz (sub low-pass moves up from 80–90 Hz), 400 Hz, 4 kHz; DSP per channel.
- Amplifiers per top: 2 × 2.0 kW @ 8 Ω (one per 12"), ≈ 250 W (mid), ≈ 150 W (high). Mid/high: 9–10 dB
  autoformer pad and **whole-chain** noise ≤ −76 dBu at the amp output (hiss ≈ 11 dB SPL at 1.5 m per channel;
  29 dB SPL with a typical DSP + 32 dB-gain amp even with the pad).
- Drivers + wood ≈ €1.84k per top (DCX464 €459 and ME464 $780 quoted; 12NW100 €230 assumed).

**Layout.** Buy and build **two** tops (front corners) first — prototype one — and cable/amp-provision all four
corners. Presets: ambient = 2-point stereo; club = 2-point, or with rear tops at −6 dB / ≤ 5 ms once they exist.
Rear subs stay in canceller mode (no conflict: rear tops are ≥ 21 dB down at 45 Hz).
Decide on rear tops after measuring the prototype with a standing crowd.
- *Disagreement kept on record:* the physics reviewer would build four tops from the start (2-point headroom
  is 0 ± 3 dB at the top of the brief) and says rear tops must carry 100 Hz upward (a 150 Hz high-pass on
  rear fills cuts the claimed hybrid margin from +3.9 to +2.2 dB). The practical reviewer would start with
  two and let the crowd test decide. The architect proposed cheaper 15" coaxial rear fills (15CXN88).

### Findings that survived review

1. **Low-mid headroom is set by cone area, not by the number of ways.** One 12" or 15" per top is 2–3 dB short
   in 2-point; 2 × 12" is the smallest low-mid that passes. (K7, a 2-way with 2 × 12", is within 1.2 dB of
   the 3-way.) The 3-way is justified by coherence: crossover-sum at a lying ear 1.5 m away is −2 dB
   (coax, 400 Hz) vs −10 to −17 dB (stacked horn / 2-way at 1 kHz); Doppler sidebands −37 vs −27 dB.
2. **Mid and high must be horn-loaded.** Direct-radiating 6.5"–10" mids are 6–9 dB short on voltage in 2-point
   and ≈ 3 dB short in 4-point; dome and AMT tweeters are 7–16 dB short at 5 m.
3. **2-point vs 4-point** (coverage model, 90° × 60°, ears 1.6 m): 4-point needs ≈ 4 dB less per top
   (125.8 vs 130.0 dBA peak at 1 m; 5.5 dB less at 125–250 Hz). Evenness depends on where people may stand:
   over the whole floor it is 1.9 vs 2.1 dB std with a +9.8 dB hot spot at the rear stacks; with a 1.0 m
   keep-out at every stack 1.26 vs 2.01 dB; with 1.5 m, 0.96 vs 1.62 dB (14.9 m² left). 4-point costs front
   localisation (front stack wins precedence on 39 % of the floor), 1.3–3.2 m² of floor, and twice the tops
   and channels. It does not improve stereo (clean zone 1.1–1.8 m² of 18.6 either way).
4. **Coverage:** 90° horizontal wanted (60° × 40° rejected: +0.3–0.6 dB std, +1.7 dB demand); vertical pattern
   barely matters (≤ 0.3 dB) and cannot be controlled below ≈ 1 kHz in this box anyway. Compact point source,
   not a short array. ME464 is 70° × 55°: ≈ +0.2 dB std, +0.9 dB mid/high demand — accepted. (**Amended in Addendum 6**: the demand figure is withdrawn; B&C's current sheet says 80° × 60°.)
5. **Requirement sensitivity:** 2-point margin of the recommended top is +1.4 dB at 103 dBA Leq with 15 dB
   crest and a +6 dB kick tilt; +4.4 dB at 12 dB crest; +7.4 dB at 100 dBA / 12 dB. Realistic: 0 ± 3 dB at the
   top of the brief. 103 dBA at the far seat implies ≈ 109 dBA near the stacks.

### Negative results

- Every 2-way top with a single woofer fails 2-point club use (−3.4 to −5.7 dB) — true at the top of the
  brief; at 100 dBA / 12 dB crest the 15" coaxial passes (+2.6 dB).
- Horn-loaded kick bins do not fit: the 15" fold collides in 660 × 520 × 720 mm; the 12" version is peaky
  (93.7 dB at 100 Hz, 106.5 dB at 200 Hz). A 100 Hz mouth needs 0.47 m² in half space.
- Multiple-entry horn (2 × 10NW64 + 4 × 6NSM51 + 1.4" driver): ≈ 105 dB/2.83 V from 100 Hz to 1 kHz and the
  best coherence, but −0.6 dB in 2-point (low-mid excursion), 60° × 40°, no compression-driver model in the
  simulator, entry notches at 1.66–1.96 kHz, hardest build. Research option only.
- B&C 8MDN51 on a mid horn cannot pass ≈ 1.05 kHz (mass corner 700 Hz); 8NSM64 can (to ≈ 1 kHz, +6.8 dB).
- Raising the sub crossover to use the sub driver's lower height does not even out 80–200 Hz (≤ 1 dB).
- 4-point with identical mono/stereo copies gives envelopment, not imaging; rear delay > 10 ms at −3 dB
  creates 7–12 m² of late arrivals.

### Corrections made by the reviewers (kept so the record is traceable)

- Architect's "at 80 Hz the low-mid excursion margin goes negative": wrong for 2 × 12NW100 (+3.0 dB); 120 Hz
  crossover adds +1.2 dB thermally, not 2–5 dB.
- Architect's hiss figure (≈ 10 dB SPL) used the amp-only noise; with the assumed DSP chain it is 29 dB SPL.
- Top weight 82 kg, not 65–75 kg. A "1.6 kW @ 8 Ω" channel leaves +0.4 dB; 2.0 kW is needed for the limiter voltage.
- A 0.70 × 0.72 m top toed in 45° needs a 1.0 m square in the corner and overhangs a square-on sub by up to
  0.30 m; its acoustic centre is 0.76 m from each wall (model used 0.55 m). Rotate the sub with it.
- B&C DE750TN has a 2" throat; the 1.4" candidates are DE980TN / DE900TN.

### To measure on the first top (in the room)

Polars (does 70° cover −32° to +50°?); response at 0.3 / 0.9 / 1.6 m ears (floor and ceiling notches both
fall near 173 Hz for standing listeners at 3.5 m); low-mid compression on kick material; DCX464 distortion at
400–600 Hz; hiss at 1.5 m with the real chain; 100 Hz alignment with the subs; **HF loss at 4–5 m with a
standing crowd** (not modelled anywhere — decides the rear tops).

## Addendum 5 (2026-12-09) — horn aiming, grilles, amplifiers, all-front subs; decay claim of the Addendum retracted

Prompted by the owner's questions on the report. Team: four Fable specialists, each followed by its own
adversarial reviewer (orchestration `scripts/workflow-followup4.js`). Reports `reports/26`–`29` (studies) and
`30`–`33` (reviews; **the reviews override the studies where they differ**). Scripts, raw outputs and chart data:
`scripts/followup4/<aiming|grille|amps|frontsubs>/` (each with a `review/` folder). Nothing is measured.
Authorship: Claude (Fable 5.2) agents, lead-edited; owner: shhhum.

**RETRACTION (reports 29 → 33).** "The rear canceller pair halves the 25–50 Hz decay (0.48 → 0.26 s)" — stated
in the Addendum, Addendum 2/3 and the HTML report — is **not a fair comparison and is withdrawn as a reason to
choose the rear pair**. Mechanism: with left-right symmetric subs only the 29.5 Hz depth mode is excited in that
band; the canceller's 17.5 ms delay is half a period there and acts as a ~12 dB cut on that mode, while the
front-only figure carried no EQ. One fitted cut on the all-front layout (29.75 Hz, −6 dB, Q 5.6) gives the same
0.26 s in the same model; the reviewer's independent model (uniform modal damping) gives 0.49 vs 0.48 s. The
evenness advantage of the rear pair stands (reproduced by an independent modal sum).

1. **Section-6 comparison clarified.** "Front corners only" = one box per front corner (2 boxes); "front corners +
   rear pair" = 4 boxes. 2 vs 4 boxes in the front corners changes the worst-tenth deficit by ≤ 0.5 dB. Only the
   "−6 dB headroom" figure is against 4 drivers at the front (idealised, one point); against two real boxes side
   by side per corner it is 3–4 dB.
2. **All-front layouts (nine four-box arrangements along the front wall).** All leave the worst tenth of
   positions 10–13 dB below the position average at 28–50 Hz (a front-to-back stripe 2.5–4 m from the front wall
   that moves with frequency), against 3 / 4–5 / 6–7 / 9–10 / 12 dB at 28/35/40/45/50 Hz with the rear pair.
   All-front is equal at 50 Hz and ~4 dB better at 60 Hz, has ~+9.0 dB headroom vs +5.7 dB, and needs no delay
   tuning. Best all-front arrangement: two boxes per front corner (corner box at 45° under the top, second box
   beside it on the front wall; 1.71 m of wall per side, 2.82 m free in the middle, ~2.4 m² [E]).
   **Negative results:** spreading along the wall, 2-high stacks, plinth of boxes on their sides, centre block,
   front "cardioid" (one behind the other), symmetric and asymmetric per-box delay/gain/polarity — none recovers
   the evenness (best DSP case 2–4 dB, at 2.5–14 dB headroom cost and louder doorways). Random-search "bound"
   for front-only DSP is not a proven bound (local refinement reaches 4.5–7 dB).
   **Sensitivity:** wall admittance ×2 → rear pair worth ~4 dB at 28–35 Hz, nil above; ×3 → nil. DJ position is
   2–3 dB louder in the bass with all-front. Per-height (16×16 grid): rear pair helps lying/seated to ~40 Hz,
   standing to ~45 Hz.
   **Decision rule:** pre-wire the rear corners; measure one box. Un-equalised 30 Hz decay < ~0.3 s → stay
   all-front. Otherwise compare layouts from single-box measurements at ≥ 25 fixed positions on the mean of
   28/35/40 Hz: < 2 dB stay front, > 4 dB rear pair, between → footprint decides.
   Unreviewed lead (report 29 §6): an asymmetric four-corner setting reaches 2–5 dB deficit to 50 Hz but makes the
   doorways 5–11 dB louder; not a setting to use.
3. **Horn aiming (reports 26, 30).** ME464 vertical data digitised from the datasheet map (±3°; B&C PDF says
   70° × 55°, web page 80° × 60°). Control: reproduces `tops/coverage/model.py` to 0.0000 dB. Fixed tilt of
   **about 10° down (8–13° equivalent within ~1 dB)**, built as a raked baffle inside a square box; a wedge puts
   the stack at 2.09–2.12 m (over the 2.00 m limit). Tilt does not change evenness (sd 2.3–2.5 dB for 0–15°);
   10° gives lying listeners +2.3 dB at 1.5 m / +1.5 dB zone mean and ~+2 dB treble close in; standing cost
   0.1–0.3 dB; off-axis model uncertainty ~±2 dB. 20–25° ("at the floor") rejected. No vertical control below
   ~900 Hz. Keep the horn box on top (swapped order equal in an empty room [S], expected worse behind a crowd
   [E]). Soffit-bounce benefit 2–4.5 dB is indicative only (depends on mouth position under the soffit). Floor
   comb for lying listeners is unchanged by tilt. This supersedes "aim at 0.9 m at the room centre" (13°) only
   in wording.
4. **Grilles / "waveguides" (reports 27, 31).** Flat hex grating ≥ ~55 % open over the sub cone and the 12" pair:
   < 0.1 dB below 400 Hz, ≤ 0.2 dB change on the low-mid (thin sheet), < 1 dB (18 mm ply). **Nothing dense
   across the sub port** (58 % grille: −1 to −2.5 dB at 28–34 Hz at full power, 23 m/s in the holes). Horn: fine
   hex sheet (10–12 mm cells, ≥ 60 %) ≈ 0.1 dB at 4 kHz, 0.4 dB at 16 kHz, or open; 38 mm cells cost 1 dB at
   8 kHz and 2.4–4.8 dB at 16 kHz. A 0.70 m mouth controls directivity only above ~400 Hz — no waveguide
   benefit on the 12" pair or the sub; recess/flare > 100 mm adds a 200–250 Hz resonance. Rattle is the real
   risk (thin steel on point fixings stays resonant at 50–130 Hz). Reviewer corrections recorded in report 31:
   NNNN's coaxial top does have a fine hex sheet over its horn; the study's low-mid "bump" table used the wrong
   reference; fixing-resonance figures assumed line supports.
5. **Amplifiers (reports 28, 32).** Control: hiss 29.4 / 11.3 dB SPL reproduced. Recommended: Powersoft
   Quattrocanali 8804 DSP+D (subs, +0.7 dB vs 90 V) + Powersoft Unica 8M 8K8 (two tops), 12 dB pad on each horn
   section (part not yet chosen; resistor pad to start), series capacitor on HF, digital feed. Horn hiss 10.5 dB
   SPL per channel, ~14 dB per stack at 1.5 m. 12" on the Unica: **no margin** (−1.0 to +0.4 dB vs the 153 V
   club need; ~1 dB under the 2 kW spec). Web prices ~USD 14.4–16.3k. Horns on an 8804/T904-class channel:
   20.4 dB SPL even with the pad (rejected). Quiet fallback: horns only on a small processor + Hypex NCx500
   amps, ~9.6 dB per stack, needs a digital feed. Study's "package B" (second 8804 on the 12") is **not** quieter
   per stack (12" channels on an 8804 hiss ~12 dB) — rejected. Low-cost set ~USD 6–7k, −2 dB kick headroom,
   unpublished noise. Limiters: driver limits are not a loudness cap; sub long-term limiter ~49 Vrms keeps the
   220 V / 20 A circuit within 16 A (4 × 63 Vrms could draw ~26 A). 16 Ω DCX464 hiss benefit unsupported.
6. **Report clarifications** (HTML): contents bar; plain-language notes on average level / peaks / headroom, on
   why the room makes up the sub-30 Hz loss of the 34 Hz tuning, and on the optional port plug (group delay
   ~40 → ~20 ms at 30 Hz, 7–10 dB less output at 30–40 Hz; audibility marginal, optional experiment).
7. **Fact-check of the HTML (2026-12-09, four independent checkers: subs/terms, aiming/grilles, amplifiers,
   Chinese text; 55 issues, all applied).** Notable corrections to the lead's first draft: "the room makes up the
   sub-30 Hz loss" holds for front-corner subs only (with the canceller the two tunings tie; only the 29.5 Hz depth
   mode is driven by symmetric subs); all-front is 2–3 dB *worse* at 80 Hz (equal at 50, ~4 dB better at 60);
   corner pairs are not the highest-headroom all-front layout (two-high stack +10.9 dB); the equalised 0.26 s decay
   needs a cut fitted to within ~1 Hz (else ~0.4 s); 25° tilt posture gap at 1.5 m is 2.1 dB, not 2.4; recess
   threshold is ~100 mm, not 60; FB464 saves one channel per top, not two; "bigger channel = more hiss" is false
   (Mezzo 604 is noisier than the 8804); the NCx500 figure needs a digital feed (analog ≈ 26 dB SPL); the 100 W
   resistor pad is safe only with the horn-mid limiter near 22 Vrms; "17 dB between both stacks" is geometrically
   impossible and replaced by ~14 dB per stack; all-front does not save floor area (2.4 vs 2.0 m²) — it frees
   the rear corners.

## Addendum 6 (2026-12-10) — how the ME464 horn shape was arrived at; three amendments to Addendum 4

Prompted by the owner: "ME464 was recommended but not sure we did a full analysis of how we arrived at that
shape." **We had not**: report 20 chose it because it is B&C's horn for the DCX464, plus one Keele-rule screen.
Team: three Fable specialists (market survey, coverage-angle sweep, loading/crossover physics) and one adversarial
reviewer; orchestration `scripts/workflow-followup5.js`. Reports `reports/34`–`36`, review `reports/37`
(**the review overrides the studies**). Scripts and data: `scripts/followup5/<candidates|coverage|loading|review>/`.
Nothing is measured. Authorship: Claude (Fable 5.2) agents, lead-edited; owner: shhhum.

**Verdict: keep the ME464.** Controls reproduced (aiming control 0.0000 dB; coverage baseline; reviewer's
independent direct-sound model gives 90x60 − 70x55 = −0.25 dB sd, +1.3 dB quiet tenth vs −0.27 / +1.3 dB).

1. **Coverage angle is a tie, not the reason.** 6,996-case sweep (H 50–120°, V 40–80°, mouth 0.27–0.70 m, toe-in
   30–55°, tilt). sd of level over the floor at toe 45°: 2.69 / 2.40 / 2.14 / 1.98 / 1.87 / 1.73 dB for
   50x40 / 60x40 / 70x55 / 80x60 / 90x60 / 120x60. With ±2 dB off-axis model uncertainty, 70–100° H × 50–60° V
   are ties; only ≤ 60° is clearly worse (quiet tenth −1.6 dB at 60x40, −2.5 dB at 50x40). Vertical 40–80°
   changes evenness ≤ 0.06 dB. Toe-in 40–50° flat; stereo overlap peaks at 45°. Tilt 10–20° flat (10° stands).
2. **Size is the reason.** The ME464 is the only horn on sale that fits the 0.70 m box, takes the DCX464 with
   maker's data and hands over at 400–450 Hz. Each step up costs the 12-inch pair (the weakest part): club margin
   +1.4 / +0.9 / +0.5 / −0.2 dB at 400 / 450 / 500 / 630 Hz; pair beamwidth 109 / 93 / 82 / 62°; lying-listener
   lobe at 1.5 m −1.9 / −2.5 / −3.2 / −5.5 dB. Large mouth also cuts tonal-balance spread over the floor from
   3.6 dB (0.27 m horn) to 1.4 dB. Mouth larger than the ME464: ≤ 0.3 dB on any measure.
3. **Alternatives.** > 30 horns surveyed. XT1464 (60x50, 380 mm; 500–650 Hz; cone margin +0.5 to −0.3 dB;
   ~EUR 420 less per top) is the fallback if the ME464 is unobtainable, and a candidate for rear tops (untested).
   RCF HF950 (90x50) ~600–700 Hz [E], no data. Horns that load to 300–400 Hz are ≥ 0.8 m or discontinued. Changing
   to a 2-inch coax (Axi2050, BMS 4594HE) does not help. Custom horn (90x50, up to 660x540x600 mm): gain below
   model uncertainty, similar cost, HF unverifiable without measurement gear — not now.
4. **Negative results / errors caught by the review (do not cite the withdrawn numbers).**
   - Report 36's "400 Hz is on the edge (+1.6 dB excursion margin); raise the crossover to 450–500 Hz" is
     **withdrawn**: it equalised the horn flat far below the crossover (98 % of computed travel came from below
     it). With the equaliser frozen below the crossover the margin is ≈ +13.7 dB at 400 Hz (±2 dB).
     Likewise "lowest crossover 500/630/710/400 Hz" → 350/450/560/300 Hz, and "a smaller horn means a 5–19 dB
     hole" was asserted, not computed (XT1464 at 630 Hz: −2.8 dB).
   - Report 34's evenness figures (1.87 / 1.97 dB) come from an older model generation; quote report 35 only.
   - The coverage model alone cannot choose between horns (it ignores the crossover) — the reason an angle-only
     analysis would have picked a small 90° horn.
   - ME464 turned on its side: worse (sd 2.75 vs 2.26 dB; stack 2.07 m).
5. **Maker's data.** B&C revised the ME464's stated coverage from 70 x 55 to 80 x 60 on 2020-10-20 (true −6 dB
   width unknown, 66–80°; result insensitive). B&C's own mid-section curve is −3 dB at ~390 Hz and falls
   ~27 dB/oct below: "300 Hz" is a flare label; the working limit is ~400 Hz (a press test says 300 Hz on the
   prototype horn — unresolved). One forum report of 5.5 dB unit-to-unit HF difference: buy a matched pair,
   measure on arrival.
6. **Amendments to Addendum 4 (not retractions of the design).** (a) "+0.9 dB mid/high demand" for the ME464 vs a
   90x60 horn is withdrawn — per unit of sound on the floor the ME464 needs ~0.5 dB *less* drive. (b) Mid
   sensitivity at 400 Hz is 108.0 dB, not 111.1; B&C's combination sheet lists 109.4 / 105.8 dB (mid / high) vs
   the 111.1 / 111.4 used — the 105.8 conflicts with B&C's own curve (110–114 dB at 4–16 kHz): **ask B&C and
   re-check the 12 dB high-section pad** of reports 28/32. (c) The low-mid/mid crossover is "400 Hz design value,
   adjustable 400–500 Hz in DSP, no boost below the crossover"; try 400/450/500 Hz on the prototype.
7. **What would change the answer:** bad measured distortion at 400–500 Hz; measured width < 65° (try toe-in 40°
   first); ME464 unobtainable; rear tops built; measurement gear bought; livelier walls (favours the ME464).
   Not surveyed: Beyma, Limmer large horns, P.Audio, PRV, made-to-order printed horns; no Taiwan price found.
8. **HTML:** new Summary before Part 1; new section 16 "Why this horn"; later sections renumbered (+1).

## Addendum 7 (2026-12-10) — a short Altec-style horn on the 12-inch pair: not worth designing in; triangular sub base recorded; a 2 dB drive-voltage error found in earlier low-mid figures (provisional)

Owner's question (2026-12-10): "how about adding a small waveguide to each of the low-mid drivers, like the
Altec Voice of the Theatre? Do some analysis on the limits of the design." Six agents (four analysts, two
adversarial reviewers); reports 38–43, scripts `scripts/followup6/`, workflow `scripts/workflow-followup6.js`.
Authorship: lead synthesis by Claude from the agents' reports. **Nothing measured.** Gains below come from 1-D
horn models and are upper bounds (realistically 50–100 % of the stated figure, ±1 dB).

1. **Verdict: do not design a horn into the low-mid box.** The reviewers agree; report 38's stronger wording
   ("adds no power, buys no headroom") was corrected by report 42 — it buys a little.
2. **Why the Altec comparison does not transfer.** The Altec 828 gives ONE 15-inch a 0.724 × 0.518 m mouth,
   0.36 m deep (drawing 3D438-03, confirmed) and is a horn only from ~200 Hz up (crossed at 500–800 Hz); below
   that it is a vented box. Our face holds TWO 12-inch in 0.70 × 0.42 m: each cell is 323 × 384 mm (not the
   0.33 × 0.40 m the analysts assumed), mouth-to-cone area ratio 2.3 against the Altec's 4.4. No
   Altec-proportioned version fits under the 2.00 m stack limit (25 mm spare in total).
3. **What a horn that fits would do (model, 1:1 throat, straight sides).**

   | Depth | Gain at 100 / 125 / 200 / 315 Hz | Headroom gained (voltage rule) | Box volume taken |
   |---|---|---|---|
   | 0.05 m | +0.2 / +0.4 / +0.9 / +1.7 dB | +0.7 dB | 10 L |
   | 0.10 m | +0.5 / +0.8 / +1.9 / +3.1 dB | +1.4 dB (realistically +0.7 to +1.4) | 21 L |
   | 0.15 m | +0.7 / +1.3 / +3.1 / +4.3 dB | +2.1 dB | 31 L |
   | 0.30 m | +2.0 / +3.5 / +7.6 / +3.0 dB | +4.2 dB | 63 L (does not fit: 42–48 L spare) |

   The pair's limit is the voltage/heat rule in the 100–177 Hz part of its band (cone travel has +5.7 dB spare),
   and that is exactly where a small horn adds least. Costs: response ripple 4.1 → 6.7–7.8 dB with a resonance
   at ~280–310 Hz (the Altec "honk" mechanism); pattern at 400 Hz narrows only ~8° (106–110° → 100–102°), no
   control below ~315 Hz; a fixed horn leaves no room to remove the drivers from the front (319 mm frame in a
   323 mm cell) so only a bolt-on insert is buildable; the ports must become one full-width slot; cones need a
   guard either way.
4. **If the owner still wants to try it:** a loose bolt-on 0.10 m insert (0.15 m at most, never 0.30 m) A/B'd on
   the first top, adopted only if it measures ≥ 1.5 dB at 100–180 Hz. Needs a measurement microphone the owner
   does not yet have.
5. **Cheaper routes to the same headroom** (report 43): sub crossover at 120 Hz (+1.2 dB, free); rear tops
   later (~4 dB less demand); and item 6 below. A third 12-inch or a 15-inch does not fit the box.
6. **Pipeline finding — PROVISIONAL, confirmed by three independent re-derivations but not yet re-run in the
   simulator app.** The recorded "per 2.83 V" direct-radiator curves for the 12NW100 pair were computed at
   2.26 V (the simulator drives V = √(P·R_dc)). At a true 2.83 V the pair is ~2.0 dB more sensitive, so the
   club-level margin quoted as **+1.4 dB in Addenda 4–6 and the HTML report is probably about +3.4 dB**, and
   earlier horn-vs-cone comparisons were biased against the cones by the same amount. Reports 19/23/28/32 and
   the HTML have NOT been changed yet; treat every "+1.4 dB" low-mid margin as understated until the lead
   re-runs the control.
7. **Second correction to earlier work:** the low-mid cones cannot sit 0.41 m below the horn centre as
   recorded; buildable is 0.44–0.49 m. The crossover dip for a listener lying 1.5 m away at 400 Hz is therefore
   −2.3 to −2.9 dB, not −1.9 dB (touches Addenda 4 and 6). Cone spacing is 0.335 m (0.35 m does not fit).
8. **Triangular-prism sub base (owner's idea, 2026-12-10; first recorded here, report 41 §, confirmed by both
   reviewers).** Right-isosceles footprint filling the corner with the outer volume of the two 705 × 717 × 975
   boxes: legs 1.422 m, front face 2.01 m, 1.005 m deep on the diagonal, vs the rectangular pair turned 45°
   which projects ~1.42 m. Lowest internal standing wave 128 Hz undivided, 185 Hz if split into two
   mirror-image halves — **keep it split**. The 0.717 m deep low-mid box overhangs the triangle by 62 mm at each
   rear corner (chamfer or shorten). The orientation angle is being studied separately (reports 44–48) before
   any decision on box shape.
9. **Negative results kept:** flare law changes nothing (±0.2 dB); 2:1 throat compression costs 0.3 dB; a
   bigger mouth at the same depth removes the gain; two horns vs one shared mouth identical within 0.2 dB; one
   12-inch in a full-width horn is worse than the present pair (−4 dB at 100 Hz).
10. **Unsupported / unsourced:** Altec "about 5 dB" mid-band gain (one hobby measurement, forum summaries); all
    cost figures in report 41; 1970s time-alignment history (from memory).

## Addendum 8 (2026-12-10) — best orientation of the whole front-corner stack: 45° (40–50° ties); the rectangular stack on the diagonal is the thing to drop, not the angle

Owner's question (2026-12-10): "find the optimum angle that this whole setup should be oriented before we
decide on triangular / non-rectangular speakers." Five agents (three analysts incl. an independent second
coverage model, two adversarial reviewers); reports 44–48, scripts `scripts/followup7/`, workflow
`scripts/workflow-followup7.js`. Authorship: lead synthesis by Claude. **Nothing measured.** Angle convention:
0° = facing straight down the room, 90° = facing across it along the front wall.

1. **Verdict: aim the horn at 45°.** Three independent coverage models (reports 44, 46, 47) put best evenness
   at 45–50° and the largest shared (both-tops) zone at 40°. **40–50° is a tie**; 35° and 55° are the edges
   (report 44's "40–55°" was narrowed by report 47: the shared zone at 55° is ~4 m² below best). ±5° build
   error and one stack 5° off are negligible.
2. **How flat.** Evenness varies ~0.3 dB over 20–60° (below model accuracy); what bounds the range is the
   shared zone (collapses below 30°: 6.7 m² at 20° vs 17–18 m² at 40–45°) and wall grazing (0° and 90°:
   evenness 3.3 / 4.1 dB vs 2.3 dB, 25–34 % of horn power onto the nearest wall first; quietest tenth 4.6 /
   6.7 dB down).
3. **Robustness.** Horn width 66–80°, wall absorption (reflectance 0.05–0.8), listener posture and room
   liveliness each move the optimum ≤ 5°. The one thing that could move it is the horn's real off-axis
   roll-off: a fast roll-off with a 66° horn prefers 50–55° (45° then 0.8 dB off). **Settling measurement on
   the first top:** level 60° off axis at 1–4 kHz — ≤ 13 dB down keep 45°; ≥ 16 dB down turn to 50–55°.
4. **Bass does not care about the angle, only about distance from the corner.** Seat-to-seat evenness is the
   same at every angle (0.2–0.3 dB). But the rectangular 1.41 × 0.717 m base turned 45° puts the 21-inch
   baffle 1.45 m from the corner instead of 0.74 m and loses **2.3–2.8 dB of 28–100 Hz level** (two
   independent modal sums; mostly above 70 Hz: −0.9 dB at 28–35 Hz, −6 dB at 90–100 Hz; size uncertain,
   direction reliable). Spinning the drivers about a fixed point changes 0.2 dB.
5. **Floor.** The rectangle at 45° takes ~1.7–1.8 m² per corner (0.50 m² sealed behind it) against ~1.05–1.08
   m² flat on a wall; this is flat across 35–55°, so floor chooses the shape, not the angle. Recess (≥ 0.55 m
   margin), side openings (≥ 1.31 m) and soffit (0.155 m) are clear at every angle.
6. **Position matters more than angle inside the tie band.** Moving the horn mouth from 1.03 m (rectangular
   stack at 45°) to ~0.75 m from each wall gains 0.3–0.8 dB of evenness in all 36 cases tested; 45° → 50°
   gains a median 0.06 dB. Reports 30/35 had assumed the 0.76 m position, which the rectangular stack at 45°
   does not reach.
7. **So the present Blender arrangement (rigid rectangular stack turned 45°) is the worst of the options on
   bass level and floor.** Two ways to keep the 45° aim without it (both restore the bass level and the ~0.75 m
   mouth position, ~1.08 m² floor):
   - **(a) Five-sided corner base at exactly 45°**: 1.23 m on each wall, 1.41 m baffle, two 0.23 m end faces,
     built as two mirror-image halves (0.73 × 1.23 × 0.975 m — pass a 0.97 m door; one piece does not). The
     top stands 35 mm proud of the base at its back corners or is chamfered. Mirror halves exist only at
     exactly 45°. The pure triangle of Addendum 7 item 8 (2.01 m baffle) is the same idea with sharp tips; the
     five-sided version is the practical one.
   - **(b) All-rectangular: sub base flat on the front wall, top alone turned 45° on it** (report 48; first
     proposed there). Costs a 0.285 m overhang of the top at 0.975–1.975 m height. Not coverage-modelled as a
     separate case beyond mouth position; the 100 Hz hand-over path difference is ≤ 0.75 m worst case.
8. **Negative / null results.** Low-mid pair (200, 400 Hz) does not constrain the angle (flat 0–55°); nor does
   100–200 Hz; level at the side openings changes < 2 dB from 20° to 90° (report 46's −2.8 dB at 90° corrected
   to ≈ −6 dB, still not decisive); "near side wall energy" alone is a misleading objective (it just moves to
   the front wall).
9. **Reviewer corrections kept:** report 44 misquoted report 35's tie rule (0.5 dB, not 0.3); report 46's
   "0.8 dB more even at 0.55 m" is not buildable (reachable 0.4–0.5 dB) and its A→B step changed two variables;
   report 46's control with reflections off is 2.83 dB (the recorded baseline included reflections; with them
   2.20 vs 2.14–2.16); sealed triangle 0.50 m² not 0.52. Unmodelled: the open pocket behind a rectangular stack
   at 45° is a quarter-wave well near 35–40 Hz; soffits, recess and cabinet shadow are not in the reflection
   models.

## Addendum 9 (2026-12-11) — owner's decision: five-sided ("trapezoidal") corner sub base at 45°; port layout for it is NOT yet designed

- **Decision (owner, 2026-12-11):** "let's go with the trapezoidal sub design" — option (a) of Addendum 8 item 7:
  the five-sided corner base at exactly 45°, built as two mirror-image halves. Footprint, corner at the origin
  and walls along the axes (m): (0,0) → (1.228,0) → (1.228,0.231) → (0.231,1.228) → (0,1.228); front face
  1.41 m; split along the diagonal to the face midpoint (0.7295,0.7295), 1.032 m from the corner. Each half is
  a four-sided box with sides 1.228 / 0.231 / 0.705 / 1.032 m and angles 90° / 135° / 90° / 45°, 0.975 m tall,
  plan area 0.5055 m² — the same outer volume (≈ 493 L) as one 705 × 717 × 975 mm box.
- **Volume accounting (lead's hand calculation, estimates):** outer ≈ 493 L; plywood ≈ 90 L (the perimeter is
  ~12 % longer than the rectangle's, so ~6 L more wood than the audited rectangular box: 408 L inside → ~402 L);
  port and shelf ≈ 78 L; driver 17 L (estimate carried from the first pass); bracing ≈ 10 L; working air ≈ 298 L
  against the 304 L audited for the rectangular box. Not audited by a second party.
- **Open problem — the port must be redesigned for this shape.** The rectangular box's 604 × 177 mm floor slot,
  ~0.7 m long, does not fit: the depth behind the front face falls from 1.03 m at the dividing wall to 0.33 m
  at the outer end, so a full-width slot of that length runs into the wall-side panel. Candidates (none
  modelled): a narrower, taller port against the dividing wall; a folded port; a smaller-area shorter port
  (higher air speed). Tuning (34 Hz), port air speed and net volume need re-checking before any cut list.
- Also still open from Addenda 7–8: the provisional 2 dB low-mid drive-voltage finding (control not yet re-run);
  HTML report, Mandarin PNGs and the Blender model do not yet show this decision.

## Addendum 10 (2026-12-11) — port for the five-sided sub half: two stacked slots on the short end face; the same drive-voltage error found in the sub runs

Owner's question (2026-12-11): the rectangular box's port does not fit the five-sided half — "can it be two
ports instead of one?" Five agents (acoustic envelope, layout enumeration, designer, two adversarial
reviewers); reports 49–53, scripts `scripts/followup8/`, workflow `scripts/workflow-followup8.js`. Lead
synthesis by Claude. **Nothing measured.**

1. **Answer: yes — and what fixes the fit is moving the port, not splitting it.** Two identical ports of the
   same total area behave as one (same air speed and loss; each needs to be a little longer). Two ports of
   different length do NOT work: flow divides by length, the short one runs fast (e.g. 27.6 vs 7.8 m/s) and a
   −10 dB hole appears near 88 Hz — keep effective lengths within ±10 %.
2. **Recommended design ("P-128S", report 51 as corrected by reports 52/53).** A channel 128 mm wide running
   back along the wall-side panel, opening on the short 0.23 m end face, divided at mid-height by a structural
   shelf into **two stacked openings of 128 × 451.5 mm** (0.1156 m² total — slightly more than the rectangular
   box's 0.107 m²). The front face stays uncut apart from the driver hole.
   - **Length: 555–615 mm for 34 Hz** (up to ~675 mm if the room's rockwool wall beside the mouth is
     acoustically transparent). Report 51's 490 mm would tune to 35–36 Hz — corrected by the physics review.
     Build the fixed partition at 500 mm with a sliding extension board reaching 750 mm; first trial 650–700 mm.
   - Net air 296–304 L; peak port air speed 15.6–15.8 m/s against 17.0 m/s for the rectangular box on the same
     basis (true 90 V); response within −0.1 / +0.4 dB of the rectangular design, 25–120 Hz.
   - **Trim on the first box** by impedance sweep (multimeter + resistor method in report 51): target the dip
     at 33.7 Hz with both halves in place in the corner and driven. The wall beside the mouth shifts tuning by
     about −2.2 Hz; it is the main uncertainty (±1.5 Hz overall).
   - **Before cutting:** measure the real driver's motor diameter (not published; 250 mm assumed gives 55 mm
     clearance to the partition, 300 mm gives 37 mm, less the 18 mm strap).
3. **Fallback ("F8-106S"):** two stacked 106 × 451.5 mm slots on the front face at the dividing wall, 470–500 mm
   long, 280–283 L, 18.2–18.4 m/s (7–8 % faster than the rectangular box); cuts the baffle loose from the
   dividing wall and leaves a 44 L closed void. Use only if the end face is unusable.
4. **Builder's corrections (report 53):** top glued from the start, trim through the driver hole (reach works
   to ~600 mm of port); one sliding extension board, not strips; a 45° glue wedge holds the baffle's outer
   edge and is structural; seal and fillet the acute 45° corner before closing (unreachable after); a
   mid-height window brace behind the motor plus a post (bare panels resonate at 68–96 Hz, hand formula); about
   92 kg per half; passes a 0.97 m door upright only (729.5 mm); recessed handles, none over the port; one NL4
   low on the baffle. **Unaddressed clash:** the top box standing 35 mm proud means 25 mm beyond the wall
   plane — chamfer the top box or stand the base 25 mm off both walls (which moves the port mouth to 43 mm from
   the wall and must then be included in the tuning trim).
5. **Negative results:** front-face ports beside the driver all run faster (19–21 m/s); slant-cut floor slot
   21–30 m/s at its short side; folded/hairpin ports tune 29–31 Hz and use 107–125 L; round tubes fail
   (4 × 150 mm: 27 m/s); above ~0.12 m² no length tunes this box to 34 Hz; sealed loses 5–10 dB at 28–40 Hz;
   passive radiators need 3–4 drones with no face for them.
6. **Pipeline finding in the SUB runs — PROVISIONAL, same mechanism as Addendum 7 item 6.** The recorded
   rectangular-box control (34 Hz, 651.2 mm, 16.02 m/s, 12.73 mm) reproduces only at 81.75 V, not the 90 V
   stated: the simulator converts "2025 W" using the 3.3 Ω coil resistance, and its recorded run is internally
   inconsistent (electrical outputs at 90 V, mechanical at 81.75 V). Three independent models agree. At a true
   90 V the recorded port runs 17.7 m/s and the cone reaches 14.0 mm (not 12.7 mm). **Sub excursion and port
   speed figures in earlier addenda and the HTML are therefore ~10 % low; not yet corrected there.** Also:
   the recorded 651 mm port would in practice tune near 31–32.5 Hz because real end corrections are longer
   than the convention used; driver datasheet values are 547 mm diameter and 18.5 kg (study used 553 mm, 16 kg).
7. **Unsupported / open:** port air-speed criterion (Small 1973, ~5 % of sound speed) confirmed at second hand
   only; 20–30 m/s "chuffing" thresholds unsupported; whether the rockwool wall acts as a mirror; air blast
   along the room wall (hard cheek panel suggested, untested); plywood thickness assumed 18 mm with 36 mm
   baffle and top.

## Addendum 11 (2026-12-23) — acoustically transparent fabric: no Taiwan stockist of Duvaltex; Camira Lucia CS closest; China limited by an import ban; fire rule depends on fixing and room class

Owner's questions (2026-12-23): the best Duvaltex alternative obtainable in Taiwan, then suppliers in mainland
China and the fire-testing concern. Nine research agents, each followed by an adversarial fact-checker; report
`reports/54-acoustic-fabric-sourcing.md`; scripts `scripts/workflow-fabric-taiwan.js`,
`scripts/workflow-fabric-china.js`; raw agent returns in `scripts/fabric/`; bilingual page for the design agency
`fabric-sourcing/index.html`. Lead synthesis by Claude. **Desk research only: nothing measured, no supplier
contacted; the search tool could not open several Taiwanese and Chinese shop pages.**

1. **No Taiwan stockist of Duvaltex / Guilford of Maine and no local fabric with published acoustic data.**
   Benchmark: FR701 is 100 % polyester, 296 g/m², 168 cm, maker-stated 95 % transparency.
2. **Walls:** Camira Lucia CS (Trevira CS, 265 g/m², 170 cm, EN 13501-1 B-s1,d0) is the closest documented
   substitute; no Taiwan agent. Gerriets Trevira CS stage fabrics are a second import. Local curtain-trade
   flame-retardant cloth is available by the metre but undocumented acoustically and often too dense.
3. **Speaker fronts:** RC Textile (New Taipei mill, no published specs) or akustikstoff.com (measured charts,
   Taiwan not in its shipping list). Marketplace cloth is ≈ NT$240–440 per metre with no documents.
4. **China:** only one maker with a product page (Begoodtex BG-297, 1,000 m minimum, described as blackout);
   no seller showed a lab report for a transparent fabric. **Taiwan bans several mainland fabric constructions
   (MW0):** yarn-dyed or printed textured-polyester wovens, polyester–cotton blends and all weft-knit synthetic
   fabric. Dyed woven polyester (5407.52, 5407.61.90, 5407.69.90, 5512.19) is permitted. Customs classification
   of a real fabric is not established. A small-quantity exemption (≤ NT$32,000, 40 kg) is reported in the
   press; official text not read.
5. **Fire:** the flame label (Fire Services Act art. 11) covers curtains and stage drapes in listed premises;
   fabric bonded to a wall is interior finish under Building Technical Regulations art. 88. **Fabric stretched
   on a frame is addressed by no ruling found.** Only Taiwan-certified businesses may draw labels, after a
   Taiwan lab test; a foreign certificate does not substitute. The room's use class is not established.
6. **Negative results and reviewer corrections** are in report 54 §6–7 (notably: the researcher's "no
   small-quantity import route" was refuted; the "foreign certificates not accepted" ruling is narrower than
   usually quoted).
7. **Housekeeping:** Addenda 9 and 10 (commits a52671f, 26696e0) were pushed after PR #10 was merged and never
   reached main; they are carried into main by the same PR as this addendum.

## Addendum 12 (2026-12-23) — fabric skin specification template: airflow resistance governs; two fabrics; walls ≤ 200–300, speakers ≤ 50 Pa·s/m

Owner (2026-12-23): Duvaltex was named arbitrarily; find the optimum specification to use as a template.
Three studies and two adversarial reviews (reports 55–59), synthesis in `reports/60-fabric-spec-template.md`,
scripts in `scripts/fabric-spec/`, bilingual page updated (`fabric-sourcing/index.html`). Lead synthesis by
Claude. **Calculation and desk research; nothing measured.**

1. **Specific airflow resistance (ISO 9053-1) is the parameter; weight is not.** Loss in front of a speaker
   ≈ 20·log10(1 + Rs/826): 0.5 dB at 49 Pa·s/m, 1 dB at 101, 3 dB at 341.
2. **Two fabrics.** Wall facing: ≤ 200 target, ≤ 300 accept, > 400 reject, fabric plus scrim. Speaker cloth:
   ≤ 50, verified only by the owner's insertion-loss test (four layers ≤ 1.9 dB, 1–10 kHz). No cloth over ports.
3. **Rest of the template** (fibre, construction, weight, width, abrasion, fastness, fire, supply) and the
   construction notes (black scrim, re-tensionable fixing, tougher lower band) are in report 60 §2.
4. **Duvaltex's "95 % transparency" is an absorption test**; neither Duvaltex nor Camira publishes Rs. Published
   anchors: Kvadrat Valenna 47, Gerriets Banner Material CS 72, Gerriets Super Canvas CS 212.5.
5. **Reviewer corrections and open points** in report 60 §3–4, including an unconfirmed layer order in the
   project wall file and the absence of any measured insertion loss paired with a measured Rs.

## Addendum 13 (2026-12-23) — wall fabric matched to the presented wall: Rs ≈ 900 (600–1,200) Pa·s/m; speaker cloth dropped; felt does not match

Owner (2026-12-23): no fabric for the speakers; find fabric matching the wall on slide 06C; Chinese sites may be
browsed in the owner's Chrome. Record in `reports/61-fabric-matching-presentation-wall.md`; sweep script in
`room-acoustics/scripts/sweep_fabric_presentation_wall.py`; research and verifier notes in
`scripts/fabric-wall-match/`. **Calculation and desk research; nothing measured.**

1. **The slide's wall assumes a facing of 900 Pa·s/m at 0.3 kg/m².** This contradicts Addendum 12's wall limit
   (≤ 200–300), which is superseded for the purpose of matching the slide.
2. **On this wall fabric resistance is a trade:** more absorption at 100–300 Hz, less above 1 kHz. Window to
   match the slide: 600–1,200 Pa·s/m, 250–350 g/m². Screening: 83–108 mm/s at 100 Pa (converted, uncertain).
3. **Published fabrics in the window:** Svensson Sense 623, Kvadrat Punkto 631, Remix Flow 722, Melu Acoustic 747
   (all ~300 cm, inherently FR polyester, curtain fabrics); wool Alle 868 and Steelcut Trio 3 910 (140 cm, heavy).
4. **Negative: 3 mm PET felt at 0.3 kg/m² is ~95–210 Pa·s/m** and does not match; no ~3 mm fabric in the window found.
5. **China:** no seller publishes any airflow figure; listings and prices recorded; felt, nonwoven and ≥ 85 %
   polyester woven may be imported, blends and weft knits may not; the small-quantity exemption is now confirmed
   from the official notice (CIF ≤ NT$32,000, ≤ 40 kg).
6. **Taiwan:** TTRI tests air permeability for NT$1,200 per sample; no ISO 9053 lab found in the region.

