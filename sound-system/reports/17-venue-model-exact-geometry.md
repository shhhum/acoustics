# 17 — Exact geometry from the owner's venue model; sub placement re-check

Date: 2026-12-08. Authors: lead (Claude Fable 5.2, geometry extraction) and one physicist sub-agent (re-check).
Source: `night_snacks_interior_model.fbx` supplied by the owner (ASCII FBX 7.7, metres, Y up; not committed, 74 MB).
Extraction: `scripts/venue-model/fbx_parse.py` → `scripts/venue-model/sound_room_geometry.json`.
Re-check scripts and outputs: `scripts/venue-exact/` (control in `control/`, results in `out/`).

## Geometry (model vs study assumption)

| Item | Study assumed | Model |
|---|---|---|
| Inner finished plan | 6.2 × 5.8 m | 6.24 m wide (along front wall) × 5.81 m deep |
| Floor to slab | 2.84 m | 2.84 m |
| Rear wall | solid (assumed) | solid, hallway behind — confirmed |
| Side openings, centre from front wall | 2.8 m | 3.39 m (span 2.91–3.88 m) |
| Opening size | 1.0 × 2.1 m | 0.97 × 2.16 m (4.19 m² total, same) |
| 2.1 m height limit | corners | 2.13 m under a 1.0 m deep soffit along the whole of both side walls |
| Cross beam | — | underside 2.28 m, 3.37–3.65 m from front, side to side |
| FRP grating | 2.10–2.38 m | 2.40 m (LED bars 2.61 m) |
| Front wall | as other walls | 0.48 m build-up (others 0.23 m); central recess 1.94 m wide, 0.78–2.05 m high, 0.25 m deep (louver lights) |

Front wall = the long wall carrying the louver installation, identified from the owner's render
`SoundRoom+White.png` (lead's inference, not confirmed by the owner). If the front is the opposite long wall
the openings are centred 2.41 m from it. Three wall panels beside the bar-side opening and its threshold are
named "Removable" in the model; an opened wall is not modelled anywhere in this study.

## Re-check of the placement model (control reproduced first)

Control: `part1_layouts.py` reproduces `part1_out.txt` byte-for-byte (max JSON difference 0).

| Quantity | Study (6.2 × 5.8, openings 2.8 m) | Exact (6.24 × 5.81, openings 3.39 m) |
|---|---|---|
| Modes < 65 Hz | 27.66 / 29.57 / 40.49 / 55.32 / 59.14 / 60.39 / 62.73 | 27.48 / 29.52 / 40.33 / 54.97 / 59.04 / 60.39 / 62.39 |
| G, four in front corners, 28/30/40/45/50 Hz | +11.8 / +12.6 / +0.1 / −0.8 / +1.0 | +11.9 / +12.6 / +0.1 / −0.8 / +1.2 |
| G, canceller (−2.5 dB, 17.5 ms) | +0.8 / +0.7 / −2.7 / −3.4 / −3.3 | +0.7 / +0.7 / −2.7 / −3.3 / −3.1 |
| Worst-tenth deficit, front corners, 28/40/45/50 Hz | 10.0 / 11.6 / 13.2 / 11.5 | 9.9 / 11.7 / 13.2 / 11.5 |
| Worst-tenth deficit, canceller | 3.1 / 7.5 / 8.8 / 11.7 | 3.1 / 7.4 / 8.9 / 12.0 |
| 25–50 Hz decay, Fb 34 (front → canceller) | 0.50 → 0.26 s | 0.48 → 0.26 s |
| Canceller optimum, fine scan | −2.75 dB, 17.75 ms | −2.75 dB, 17.75 ms |
| Pressure at openings re seats, 28/40/50 Hz, front corners | −9.9 / −9.6 / −3.3 | −4.3 / −12.8 / −4.4 |
| Same, canceller | −3.5 / −9.3 / −5.7 | −2.9 / −11.3 / −5.2 |
| Opening leak index 25–80 Hz | +2.2 (both) | +1.2 front corners / −0.4 canceller |

Attribution (one change at a time): all in-room changes come from the dimension change (largest: +0.36 dB on
the canceller's 50 Hz deficit). Moving the openings 2.8 → 3.39 m changes in-room gain/deficit by ≤ 0.01 dB
(≤ 0.2 dB even with a far more open doorway, admittance 0.5). Everything in-room is below the spread of the
earlier robustness runs (0.1–1.5 dB for wall admittance ±30 %).

Above the spread — one correction: the openings are 0.49 m behind the node of the 29.5 Hz depth mode, not
0.1 m. With front corners only they are ~5.6 dB louder at 28 Hz and ~3 dB quieter at 40 Hz than Addendum 2
stated. The statement "openings are quiet (−9 to −10 dB at 28–40 Hz)" is retracted; at 28 Hz it is about −4 dB.

## Verdict

No recommendation changes: four 300 L boxes, Fb 34 Hz, front-corner stacks with the rear pair as an inverted
delayed canceller (set on site) or all four in front. The canceller still gives no benefit at 50 Hz (negative
result stands: 11.5 dB front corners vs 12.0 dB with canceller).

Not modelled: side soffits, cross beam, front-wall recess and its deeper build-up, removable bar-side wall.
