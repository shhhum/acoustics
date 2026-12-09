# 30 — Adversarial review of report 26 (tops: vertical aiming)

Date: 2026-12-09. Author: review subagent (Claude), for the lead engineer.
Reviewed: `reports/26-tops-vertical-aiming.md`, `scripts/followup4/aiming/*`.
My own calculation and its output: `scripts/followup4/aiming/review/review_calc.py`, `review_calc_out.txt`.

**Labels.** [S] = computed (by me unless stated). [D] = datasheet/source with URL. [E] = estimate. Nothing is measured.

## Verdict

**The recommendation stands, with corrections.** About 10° down, fixed, built as a raked baffle, horn box on top.
No number that the decision rests on is wrong. The corrections are about wording, mixed reference points,
one mislabelled table, an understated uncertainty, and three practical points (soffit geometry, the prototype
test, the floor-mat advice).

## What I re-ran and reproduced

| Check | Result |
|---|---|
| `control.py` (specialist's control against `tops/coverage/model.py`) | Reproduces: 0.0000 dB [S]. It only tests the direct path with the old parametric lobe. |
| `digitise.py`, `run_aiming.py`, `make_chart_and_extras.py` (run in a scratch copy) | Outputs byte-identical to the saved files, including `results.json` and `chart_data.json`. |
| My own pixel read of the −12 dB edge at 7 frequencies | Within 1.1° of the specialist's table (e.g. 2 kHz 51.6° vs 51.6°, 16 kHz 31.3° vs 32.4°) [S]. |
| Colour scale of the map | Dark red really is "above −12 dB" (ticks −6 inside dark red, −12 at its edge). The −12 dB reading is right. |
| My own side-section model (separate code, same contour table) | Section-3 table and the level-vs-distance table reproduce to 0.0–0.1 dB; std dev 2.35 / 2.36 / 2.44 dB at 0 / 10 / 15° (report 2.37 / 2.36 / 2.45) [S]. This also covers the reflection paths the control did not test. |
| Sources | PDF says 70° × 55°, cutoff 0.3 kHz, 575 × 505 × 460 mm, 4.8 kg [D: https://marketing.bcspeakers.com/ME464.pdf]. Product page says 80° × 60° [D: https://www.bcspeakers.com/en/products/horn/1-4/0/ME464]. Both as claimed. |
| Chart JSON vs report text | All 6 summary rows and the 3 level-vs-distance rows match exactly. Valid JSON, no NaN. Two small geometry notes below. |

Numbers I independently confirm [S]: angles to reach (lying 43 / 25 / 13°, seated 28 / 15 / 8°, standing 4 / 2 / 1° at 1.5 / 3 / 6 m); axis meets 0.9 m at 4.59 m for 10°; posture gap at 1.5 m 8.4 / 6.1 / 4.5 / 2.8 dB at 0 / 10 / 15 / 20°; mean levels −12.0 / −10.5 / −8.9 (0°) and −10.5 / −9.5 / −9.1 (10°); lying treble at 1.5 m −6.5 → −4.3 dB; soffit bounce for lying −5.8 → −10.3 dB; power above horizontal at 2 kHz 50 / 33 / 26 / 20 %; floor-comb first nulls 579 / 867 / 1732 Hz; Maekawa 8.5 / 12.8 dB vs 10.7 / 15.8 dB at 4 m; wedge heights; Keele 911 Hz.

## Problems found

### Numbers and wording

1. **[ERROR, small] "Front-to-back change in level (1.5 m to 6.0 m)" is mislabelled for lying listeners.** The column is max minus min inside the zone, not 1.5 m versus 6.0 m. Lying level peaks at 2–3 m.
   Corrected [S]: lying, 1.5 m → 6.0 m: **2.0 dB at 0°, 3.6 dB at 10°, 4.7 dB at 15°** (the report's 3.3 / 4.3 / 5.1 dB are the range within the zone). Seated and standing rows are right. The chart JSON key `front_to_back_dB` carries the same max-minus-min values; label it "range within 1.5–6 m".

2. **[QUALIFIER MISSING] The headline mixes two reference points.** "About 1.5 dB more level … for people lying close" is the zone average (1.5–6 m), not close. "About 2 dB more top-end" is the single worst spot (1.5 m), not the average.
   Corrected [S], 10° versus 0°, lying: **level +2.3 dB at 1.5 m, +1.5 dB zone average, +0.7 dB at 6 m; treble +2.2 dB at 1.5 m, +1.3 dB zone average.** Seated: +1.7 dB at 1.5 m, +1.1 dB average.

3. **[ERROR, small] "Anything from 7.5° to 12.5° gives the same result within 0.7 dB."** I get up to 1.0 dB (soffit bounce ±1.0, posture gap ±0.8, lying level at 1.5 m ±0.6) [S]. Corrected: "within about 1 dB".

4. **[ERROR, small] Standing cost at 10°.** The report's 0.2 dB / 0.3 dB come from subtracting rounded table entries. Unrounded: **−0.13 dB level, −0.22 dB treble** [S]. Say "0.1–0.2 dB". Conclusion unchanged.

5. **[QUALIFIER MISSING] "Treble balance: 0 dB = same balance as on axis" is not true as defined.** The figure includes air absorption (0.10 and 0.30 dB/m [E] at 8 and 16 kHz), which alone gives −0.7 dB averaged over the zone for someone exactly on axis. Directivity-only values [S], lying / seated / standing: 0°: −2.2 / −0.8 / 0.0 dB; 10°: −0.9 / −0.2 / −0.2 dB. The differences between tilts are unaffected.

6. **[ERROR, small] "Beyond 3 m all three postures are within 1.5 dB at any tilt."** Baseline gives 1.6 dB at 0° and 1.8 dB at 20°; with the published nominal lobe it is 3.0 dB at 0° [S]. Corrected: "within about 1.5 dB for tilts of 5–15°; up to 3 dB at 0° if the horn is as narrow as its nominal figure".

7. **[QUALIFIER MISSING] The baseline lobe is the widest plausible one, so the benefit of tilt is, if anything, understated.** The assumed bell shape gives 64–73° at −6 dB. B&C's own nominal figure is 55° (PDF) or 60° (web page). The map cannot settle this because it shows nothing above −12 dB. Re-run with −6 dB pinned at the nominal figure [S]:

   | Lobe assumption | Lying zone-mean gain, 10° vs 0° | Posture gap at 1.5 m, 0° → 10° | Standing cost at 10° | Std dev 0° / 10° |
   |---|---|---|---|---|
   | Specialist baseline (bell, 64–73°) | +1.5 dB | 8.4 → 6.1 dB | −0.1 dB | 2.35 / 2.36 |
   | Web nominal 60° | +1.9 dB | 9.4 → 7.5 dB | −0.2 dB | 2.46 / 2.35 |
   | PDF nominal 55° | +2.0 dB | 9.5 → 7.8 dB | −0.3 dB | 2.52 / 2.35 |
   | Contours 3° narrower / wider (digitising error) | +1.7 / +1.4 dB | 9.1 → 6.6 / 7.8 → 5.6 dB | −0.1 dB | 2.37 / 2.34, 2.34 / 2.38 |

   So: **absolute levels off axis carry about ±2 dB of model uncertainty** (at 25° off axis the bell lobe says −3 dB, the nominal lobe −5 dB). The benefits quoted (1.5–2.3 dB) are the same size as that uncertainty. The *direction* is robust in every case; the size is not. The report's "no sharp optimum" is right, and "evenness best at 10°" in its sensitivity table is narrating 0.02 dB differences — delete that phrase.

8. **[QUALIFIER MISSING] One top only.** The model has a single stack. The second front top (5 m away, shallow angle to everyone) fills in near-stack lying positions, so real posture gaps near a stack will be somewhat smaller than 6–8 dB. The single-top numbers are a worst case.

### Soffit

9. **[QUALIFIER MISSING] The soffit numbers depend on a dimension nobody has drawn.** The model puts the source point 0.55 m from each wall (inherited from `model.py`), so the soffit lip is 0.64 m ahead. A 0.705 × 0.72 m box pushed into the corner at 45° has its front face 1.07 m up the diagonal, i.e. the **mouth is about 0.76 m from each wall and the soffit lip only about 0.34 m ahead of it** [S]. With that origin the soffit bounce reaches lying listeners only out to about 1.75 m (not 3.25 m) and the lying direct-to-ceiling ratio at 0° is 10.3 dB, not 7.8 dB [S].
   Also, a mirror-image point source is a rough tool for a surface 0.13 m above and 0.3–0.6 m in front of a 0.5 m mouth.
   Corrected statement: "Tilting 10° lowers the soffit/ceiling bounce by roughly 2–4.5 dB (lying and seated about 3.5–4 dB, standing about 2 dB). How far out the soffit bounce reaches (about 1.8 to 3.3 m) depends on exactly where the mouth sits under the soffit. Treat as indicative; measure (test 3)."
   "The clearest benefit of tilting" is therefore **[UNSUPPORTED]** as a ranking. The geometric gain for close lying/seated listeners is the better-supported benefit.

### Mechanics and practical

10. **[ERROR, small] Wedge heights assume a 2.00 m stack.** The parts add to 0.975 + 0.42 + 0.58 = **1.975 m**. A wedge under the box gives 2.04 / 2.09 / 2.14 m at 5 / 10 / 15° (report: 2.06 / 2.12 / 2.17) [S]. Conclusion unchanged: over the 2.00 m limit at every useful angle. But "touching the 2.13 m soffit" at 10° is overstated: it clears by 15–40 mm.

11. **[ERROR, practical] Prototype test 2 cannot be done as written.** It asks for the horn box propped at 0°, 10° and 15° with a temporary wedge in the room. At 15° the box top is at 2.14–2.17 m, above the 2.13 m soffit. At 10° it clears by 15–40 mm.
    Corrected: do the wedge test at 0°, 5° and 10° on the stack; for 15°, tilt the bare horn on an open frame at the same centre height, or test outside the soffit zone.

12. **[ERROR in our favour] Driver size.** The fit check assumed about 150 mm of driver behind the horn [E]. The DCX464 is **152 mm diameter × 78 mm deep, 3.64 kg** [D: https://www.bcspeakers.com/en/products/coaxial-driver/1-4/8/DCX464]. With that, the driver's top corner sits 168 / 213 / 255 mm above the horn centre line at 10 / 15 / 20°, against 272 mm available inside a 580 mm box with 18 mm panels [S]. So a tilted horn fits to about 20°, not 15°. Still check on the drawing: the baffle cutout is 538 × 470 mm [D, PDF] and the flange is 575 × 505 mm.

13. **[QUALIFIER MISSING] Fixing and handling.** The horn box (horn 4.8 kg + driver 3.6 kg + plywood, roughly 25–30 kg [E]) sits at 1.4–2.0 m with 130–155 mm of headroom under the soffit, and the raked mouth overhangs 88 mm at the top. It must be pinned or strapped to the low-mid box and the stack strapped to the wall (already required in Addendum 4). The good news: with the tilt built into the baffle, every box sits flat, which is safer than any wedge.

14. **[QUALIFIER MISSING] Safety at club level is a distance matter, not an aiming matter.** A standing ear at 1.0 m from the stack is on axis at any tilt and gets about **+9 dB** over the standing zone average (+5 dB at 1.5 m) [S, horn band only]. At a 103 dBA room average with 15 dB peaks that is about 112 dBA and 127 dB peaks at 1 m [S, from the stated targets]. Tilt changes this by 0.1 dB. The keep-out distance in Addendum 4 is what controls it. Tilt does **not** make close positions safer or less safe.

### Floor and crowd

15. **[UNSUPPORTED] "Soft mats/rugs are the cure" for the floor comb.** The first cancellation for a lying ear is at about 580–1730 Hz [S]. A thin rug absorbs little there; it works mostly above 2 kHz [E]. Also, the floor is hit only 0.17–0.45 m in front of the ear [S]. For someone lying feet-to-speaker that spot is their own chest or the neighbour; for head-to-speaker it is floor or mat.
    Corrected: "On a bare floor a lying listener gets a comb filter that tilt cannot change. Bodies, cushions and thick mats (several cm of foam or wool, extending at least 0.5 m from the head toward the speaker) break it up; a thin rug mainly tames it above 2 kHz. The quoted ripple (+5 / −11 to −17 dB) is a single-tone worst case on an empty bare floor; music through an occupied floor will show far less. Measure (test 4)."
    The statement that this "matters more than the aiming angle" is an opinion [E], not a computed result.

16. **[QUALIFIER MISSING] "Clearly worse behind a standing crowd" for the swapped order rests on a rule of thumb.** The Maekawa figures reproduce (8.5 / 12.8 dB vs 10.7 / 15.8 dB at 4 m) [S], but a head is not a wall: it is 0.15–0.2 m wide, about one wavelength at 2 kHz. The absolute losses are upper bounds and the 2–5 dB difference is not a computed crowd result. The direction is sound physics (a horn at 1.29 m fires into torsos). Corrected: "expected to be worse behind a crowd [E]; equal in an empty room [S]".

### Sources and data

17. **[UNSUPPORTED] "No polar files exist."** I confirm the PDF and the web page give no beamwidth table. The page does show polar-plot images and has a download button whose contents I could not inspect. Corrected: "no beamwidth table or polar data found on the public pages; ask B&C for the polar set before the baffle is cut".

18. **[QUALIFIER MISSING] One digitised column is skipped in the report's table.** At 1.25 kHz the −12 dB angle is ±62° (87° equivalent), between ±46° at 1 kHz and ±52° at 1.6 kHz. It is visible in the image (a bulge), so probably real. It does not change any conclusion.

19. **[Chart JSON, cosmetic]** `geometry.far_corner_stack_from_x_m` = 6.7 m. From the model's source point the opposite rear stack is 6.97 m away and the 45° axis meets the rear wall at about 7.4 m [S]. `front_to_back_dB` is a range, see item 1. Everything else in the JSON matches the text.

20. **[Consistency with Addendum 4]** The README says "horn axis aimed at 0.9 m height at the room centre". From 1.71 m that is **13.1° down** (centre is 3.49 m away) [S]. Report 26 says 10° (axis meets 0.9 m at 4.6 m). Both are inside the flat region. The lead should state one figure: "about 10° (8–13° is equivalent)".

## What I could not fault

- Tilt does not fix evenness of loudness; distance does. Robust in every variant (std dev 2.3–2.5 dB for 0–15° in all eight cases I ran).
- "Aim at the floor" (20–25°) is wrong for a room that also hosts a standing crowd: standing listeners lose 0.7–1.6 dB of level and floor bounce rises 6 dB.
- Wedge does not fit; raked baffle does.
- Standing listeners are on axis at any sensible tilt.
- The horn loses vertical control below about 900 Hz; tilt cannot steer 400–700 Hz.
- The cross beam does not matter for mirror reflections.

## Recommendation as it should be stated to the owner

The horn's own vertical spread nearly covers lying, seated and standing listeners. It does not need to point at the floor. Build in a fixed tilt of **about 10° down** (anything from 8° to 13° behaves the same within about 1 dB).

- Tilt does not make loudness more even. That is set by distance from the stack (2.3–2.5 dB standard deviation for any tilt from 0° to 15°) [S].
- What 10° buys, for people lying down: about +2.3 dB close to the stack (1.5 m), +1.5 dB averaged over the room, and about +2 dB more top-end close in (+1.3 dB averaged). Seated listeners gain about +1 dB. The model's off-axis uncertainty is about ±2 dB, so read these as "a small, real improvement", not exact figures. If the horn is as narrow as B&C's nominal figure, the gain is nearer +2 dB on average [S].
- It also sends less sound up into the soffit and ceiling (roughly 2–4.5 dB less). How much this matters depends on exactly where the horn mouth sits under the soffit; to be measured [S, indicative].
- Cost to a standing crowd: 0.1–0.3 dB. Not audible [S].
- Build it as a horn mounted tilted inside a square box (raked baffle). A wedge under the box makes the stack 2.09–2.12 m, over the 2.00 m limit. The tilted horn fits inside the 0.58 m box with room to spare (driver is 152 × 78 mm [D]). Pin or strap the horn box to the box below and the stack to the wall.
- Keep the horn box on top. Swapping the order is no better in an empty room [S] and is expected to be worse behind a standing crowd [E].
- For people lying on a bare floor, the floor reflection colours the sound and tilt cannot change that. Cushions, bodies and thick mats help; a thin rug helps only the top end [E]. Check on the prototype.
- Very close to the stack (inside about 1.5 m) a standing person is 5–9 dB louder than the room average at any tilt. Tilt is not a safety measure; the keep-out distance is.
- Before cutting the baffle: test 0° / 5° / 10° with a temporary wedge (15° does not fit under the soffit), and ask B&C for the horn's polar data.
