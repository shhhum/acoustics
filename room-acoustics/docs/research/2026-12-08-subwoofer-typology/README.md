# Subwoofer typology, driver count, enclosure and power for the sound room

- **Date:** 2026-12-08
- **Question (Andrew):** subs for the ~6.2 × 5.8 m sound room, B&C 21" drivers; how many, which horn typology
  (the eight 00 Simulator types), plus push-push and push-pull; enclosure size and power.
- **Method:** ten Claude Opus agents orchestrated by Claude Fable 5.2 — seven specialists in parallel
  (room physics, drivers, three 00 Simulator groups, amps/DSP, build), then three adversarial reviewers.
  Workflow script: `scripts/workflow-first-pass.js`. Full unedited reports: `reports/01…10`.
  Scratch models the agents wrote: `scripts/` (not unit-tested; two independent modal sums agree within ~1 dB).
- **Status:** first pass. Brief used a 2.9 m ceiling and no stack-height limit. A follow-up pass
  (2.84 m acoustic height after the 60 mm filled raised floor; 2.0 m speaker stack in 2.1 m corners;
  Fb 29 vs 34 Hz; horn retry at the corrected tuning) is running and will be appended as an addendum.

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
