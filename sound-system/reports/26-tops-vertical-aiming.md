# 26 — Tops: vertical aiming of the horn (tilt, postures, box order)

Date: 2026-12-09. Author: aiming specialist (Claude subagent), for the lead engineer.
Scripts and raw outputs: `scripts/followup4/aiming/`. Chart data: `scripts/followup4/aiming/chart_data.json`.

**Labels.** [S] = simulated/computed here. [D] = datasheet (URL given). [E] = estimate / rule of thumb. Nothing is measured.

## Answer in five lines

1. **The horn's own vertical angle nearly covers all three postures. A small downward tilt of about 10° is still worth having.** It does not have to point "at the floor".
2. Tilt hardly changes how even the *loudness* is (2.3–2.5 dB standard deviation for any tilt from 0° to 15° down) [S]. Loudness evenness is set by distance from the stack, which tilt cannot fix.
3. What 10° down does buy: people lying close get about 1.5 dB more level and about 2 dB more top-end, and the sound bouncing off the soffit and ceiling drops by 3–4.5 dB. The cost to a standing crowd is 0.2 dB of level and 0.3 dB of top-end [S].
4. Get the tilt by **mounting the horn tilted inside a square box** (raked baffle). A wedge under the whole box does not fit: at 10° the stack becomes 2.12 m, over the 2.0 m limit and touching the 2.13 m soffit [S].
5. **Keep the horn box on top.** Putting it under the low-mid box is no better in an empty room and clearly worse behind a standing crowd [S + E].

Recommended: **10° down, fixed.** The axis then meets seated-ear height (0.9 m) about 4.6 m from the stack along the room diagonal — roughly 1 m past the room centre. Anything from 7.5° to 12.5° gives the same result within 0.7 dB.

## 1. What the horn really does vertically

B&C does not publish beamwidth numbers or polar files for the ME464. The datasheet PDF does contain a small vertical directivity map (colour contours every 6 dB from −12 dB), measured with the DCX464 [D: https://marketing.bcspeakers.com/ME464.pdf]. I digitised it (`digitise.py`; accuracy about ±3°).

| Frequency | Angle off axis where level is −12 dB [D, digitised] | Equivalent −6 dB beamwidth [S] | Simple mouth-size (Keele) model, 505 mm mouth [S] |
|---|---|---|---|
| 400 Hz | none found (no control) | > 180° | 125° |
| 500 Hz | ±91° | 129° | 100° |
| 630 Hz | ±68° | 96° | 80° |
| 800 Hz | ±55° | 77° | 63° |
| 1 kHz | ±46° | 66° | 55° |
| 1.6–2.5 kHz | ±48–52° | 67–73° | 55° |
| 3–8 kHz | ±46–51° | 64–72° | 55° |
| 10 kHz | ±42° | 59° | 55° |
| 12.5 kHz | ±37° | 53° | 55° |
| 16–19 kHz | ±32–33° | 46–47° | 55° |

- The map only shows contours from −12 dB down. The "−6 dB beamwidth" column assumes a smooth bell-shaped lobe between the axis and the −12 dB contour [E]. A flatter-topped lobe was run as a sensitivity case.
- **Loss of vertical control:** the mouth-size rule gives 911 Hz for a 505 mm mouth holding 55° [S]. The map agrees: the pattern is 77° at 800 Hz, 96° at 630 Hz, 129° at 500 Hz and gone at 400 Hz. Tilting the horn therefore does nothing below about 700 Hz. At 500 Hz, 44–50 % of the power goes upward at any tilt [S].
- **The pattern narrows at the very top:** about 70° at 2–8 kHz but 46° at 16 kHz. Anyone far off axis loses "air" first. This is what tilt mainly corrects.
- **Source conflict to record:** the B&C PDF says 70° × 55° nominal [D]; B&C's current product page says 80° × 60° [D: https://www.bcspeakers.com/en/products/horn/1-4/0/ME464]. The digitised map sits between or wider (horizontal −12 dB at ±56–66° for 1–8 kHz, i.e. about 80–90° equivalent). The earlier reports used 70° × 55°. The wider figure is good news for the horizontal coverage wanted in Addendum 4.

## 2. The model

- Side section through the horn axis (the stack is toed in 45°, so the section runs along the room diagonal). Horn centre 1.71 m. Ear heights 0.3 m lying, 0.9 m seated, 1.6 m standing — the same as `scripts/tops/coverage/model.py`. Distances 1.0–6.5 m; the "listening zone" for statistics is 1.5–6.0 m.
- Sound paths, added as energy per octave band (500 Hz–16 kHz): direct, floor bounce (90 % reflected [E]), soffit-underside bounce (80 % [E], only where the mirror point is under the soffit), slab bounce through the grating (50 % [E], as model.py).
- "Broadband" = A-weighted pink noise over 500 Hz–16 kHz, the horn's band. Levels are dB relative to on-axis at 1 m.
- **Control:** with the old parametric directivity switched in, my code reproduces `model.py` direct-sound levels to 0.0000 dB over 3 tilts × 3 heights × 5 distances × 5 bands (`control.py`). Geometry and tilt sign therefore match the earlier coverage study.
- Angles the horn must reach, measured down from horizontal [S]:

| Posture | at 1.0 m | 1.5 m | 2 m | 3 m | 4 m | 6 m |
|---|---|---|---|---|---|---|
| Lying (0.3 m) | 55° | 43° | 35° | 25° | 19° | 13° |
| Seated (0.9 m) | 39° | 28° | 22° | 15° | 11° | 8° |
| Standing (1.6 m) | 6° | 4° | 3° | 2° | 2° | 1° |

Standing listeners are always on axis. Lying listeners closer than about 2 m are outside the horn's main lobe at 0° tilt.

## 3. Results by tilt [S]

Listening zone 1.5–6.0 m, all reflections included.

| Tilt | Evenness, all postures (std dev) | Biggest posture-to-posture gap at one distance | Mean level lying / seated / standing | Treble balance lying / seated / standing (zone mean) | Worst treble spot (lying, 1.5 m) | Direct sound over ceiling+soffit bounces, lying / standing |
|---|---|---|---|---|---|---|
| 0° | 2.37 dB | 8.4 dB | −12.0 / −10.5 / −8.9 | −2.9 / −1.6 / −0.7 dB | −6.5 dB | 7.8 / 10.3 dB |
| 5° down | 2.34 | 7.4 | −11.3 / −9.9 / −8.9 | −2.2 / −1.2 / −0.8 | −5.5 | 10.0 / 11.5 |
| **10° down** | **2.36** | **6.1** | **−10.5 / −9.4 / −9.1** | **−1.7 / −0.9 / −1.0** | **−4.3** | **11.9 / 12.5** |
| 15° down | 2.45 | 4.5 | −9.9 / −9.1 / −9.4 | −1.3 / −0.9 / −1.3 | −3.2 | 13.4 / 13.1 |
| 20° down | 2.58 | 2.8 | −9.4 / −8.9 / −9.8 | −1.1 / −1.0 / −1.9 | −2.3 | 14.4 / 13.5 |
| 25° down | 2.75 | 2.4 | −9.1 / −8.9 / −10.3 | −1.1 / −1.3 / −2.6 | −1.7 | 15.2 / 13.5 |

"Treble balance" = level of the 8 and 16 kHz bands relative to the 1 and 2 kHz bands, direct sound. 0 dB = same balance as on axis.

Front-to-back change in level (1.5 m to 6.0 m) [S]:

| Tilt | Lying | Seated | Standing |
|---|---|---|---|
| 0° | 3.3 dB | 6.4 dB | 10.3 dB |
| 10° down | 4.3 | 7.6 | 10.2 |
| 15° down | 5.1 | 8.3 | 10.0 |
| 20° down | 6.2 | 9.0 | 9.7 |

Level versus distance at 10° down, broadband, dB re on-axis 1 m [S]:

| Posture | 1.0 m | 1.5 m | 2 m | 3 m | 4 m | 5 m | 6 m |
|---|---|---|---|---|---|---|---|
| Lying | −11.3 | −9.7 | −9.1 | −9.4 | −10.8 | −12.1 | −13.3 |
| Seated | −5.7 | −5.9 | −6.8 | −9.2 | −10.9 | −12.3 | −13.5 |
| Standing | 0.0 | −3.7 | −6.1 | −9.4 | −11.3 | −12.7 | −13.9 |

How to read this:

- **Standing crowd (club).** They are on axis at every distance, so level simply falls with distance: 10 dB from 1.5 m to 6 m, whatever the tilt. Tilting down only costs them: −0.2 dB and −0.3 dB treble at 10°, −0.5 / −0.6 dB at 15°, −0.9 / −1.2 dB at 20°. At 20° the 16 kHz band at 6 m is 3.6 dB lower than at 0°.
- **Lying and seated (ambient).** The horn's falling level off axis cancels the gain from being close, so lying listeners get nearly the same level from 1.5 m to 4 m. That is a good thing and needs no tilt. Tilt raises their level (lying +1.5 dB at 10°, +2.1 dB at 15°) and restores top-end close to the stack.
- **Posture gap.** At 1.5 m a lying person is 8.4 dB quieter than a standing person at 0° tilt, 6.1 dB at 10°, 4.5 dB at 15°. Beyond 3 m the three postures are within 1.5 dB at any tilt.
- **No sharp optimum.** Evenness is flat from 0° to 12.5° (2.34–2.40 dB). Ambient-only use would accept 15–20°; club-only use prefers 0–5°. 10° sits inside both.

## 4. Floor, soffit, beam, grating, ceiling

**Floor and the lying listener [S].** A head on the floor is not "in" the boundary at these frequencies. The floor bounce arrives only 2–3 dB below the direct sound and 0.2–0.45 m later. On a bare hard floor that produces comb filtering:

| Ear height | Distance | First cancellation | Repeats every | Ripple (single tone, bare floor) |
|---|---|---|---|---|
| 0.1 m | 3 m | 1.7 kHz | 3.5 kHz | +5 / −17 dB |
| 0.2 m | 3 m | 870 Hz | 1.7 kHz | +5 / −14 dB |
| 0.3 m | 3 m | 580 Hz | 1.2 kHz | +5 / −11 dB |
| 0.9 m (seated) | 3 m | 200 Hz | 400 Hz | +3 / −5 dB |
| 1.6 m (standing) | 3 m | 120 Hz | 230 Hz | +2 / −3 dB |

- Below the first cancellation the floor adds up to +5 dB (that is the "boundary gain"). Above it the response is a comb whose notches move as the head moves.
- **Tilt does not change this** (floor bounce is −2.9 dB re direct at 0°, −2.4 dB at 10°). The cure is a soft surface where heads lie: thick mats, rugs, cushions [E]. This matters more for lying listeners than the aiming angle does.
- For standing listeners the floor bounce gets stronger with tilt (11 dB below direct at 0°, 8 dB at 10°, 5 dB at 20°). A crowd absorbs most of it; in an empty room it is another reason not to exceed about 15°.

**Soffit [S].** The stack stands under the 1.0 m side soffit. The soffit lip is only about 0.64 m in front of the horn and 0.42 m above its centre, i.e. 33° above the axis. Its underside mirrors sound down to lying listeners out to 3.25 m and seated listeners out to 2.5 m.

| Tilt | Soffit bounce re direct, lying | Slab bounce re direct, standing | Share of 2 kHz power going above horizontal | Level sent toward soffit lip (2 kHz) |
|---|---|---|---|---|
| 0° | −5.8 dB | −10.3 dB | 50 % | −5.3 dB |
| 5° down | −8.2 | −11.5 | 41 % | −7.0 |
| 10° down | −10.3 | −12.5 | 33 % | −8.9 |
| 15° down | −12.1 | −13.1 | 26 % | −11.0 |
| 20° down | −13.5 | −13.5 | 19 % | −12.9 |

At 0° the soffit bounce reaching a lying listener is only 6 dB under the direct sound. 10° down pushes it to 10 dB under. This is the clearest benefit of tilting. The soffit underside material is unknown; I assumed it reflects 80 % [E]. If it is absorbent, the benefit shrinks but the recommendation does not change (checked: case 7e).

**Cross beam [S].** No mirror bounce off the beam underside can reach anyone: a listener would have to be 8.8 m or more from the stack, and the diagonal ends at about 6.7 m. The beam does not block line of sight (sight line passes at 1.64 m, beam at 2.28 m). Its front face sits 8–16° above the axis and sends some sound back toward the front; not modelled.

**Grating and LED bars.** Treated as open (the slab bounce passes through twice, 50 % energy total [E]). The grating will scatter treble; that makes the real ceiling bounce more diffuse and weaker than modelled, which is harmless.

## 5. How to get the tilt [S, with driver size E]

Horn box 0.58 m tall × 0.72 m deep; horn 505 mm tall × 460 mm deep.

| Method | 5° | 10° | 15° | Verdict |
|---|---|---|---|---|
| Wedge under the whole horn box | stack top 2.06 m | 2.12 m | 2.17 m | **Does not fit** (limit 2.00 m, soffit 2.13 m) |
| Horn tilted inside a square box (raked baffle) | driver end rises 53 mm | 106 mm | 158 mm | **Fits up to about 15°** inside 0.58 m; top of mouth sits 88 mm forward of the bottom at 10° |
| No tilt | — | — | — | Works, but worst case for close lying listeners and soffit bounce |

- With the raked baffle, let the top of the mouth overhang forward rather than recessing the bottom. A recessed bottom would leave the low-mid box top as a shelf right under the mouth.
- A fixed tilt is enough. An adjustable tilt would gain at most about 1 dB in either mode.

## 6. Swapping the box order (horn box below, centre 1.29 m) [S + E]

| | Horn on top (1.71 m), 10° down | Horn below (1.29 m), 0–2.5° down |
|---|---|---|
| Evenness, all postures (std dev) | 2.36 dB | 2.43 dB |
| Biggest posture gap | 6.1 dB | 4.0–4.6 dB |
| Treble balance, lying (mean) | −1.7 dB | −1.7 to −1.9 dB |
| Direct over ceiling/soffit bounces, lying | 11.9 dB | 12.8–13.8 dB |
| Tilt needed | 10° | none |
| Sight line to a 1.6 m ear over a 1.75 m head one row ahead | misses by 12–14 cm (centre), 3–11 cm (top lip) | misses by 18–24 cm |
| Loss over one row of heads, 2 kHz / 8 kHz [E] | 8 / 13 dB | 11–13 / 15–18 dB |

- In an empty room the two are equivalent. The lower horn needs no tilt; that is its only advantage.
- **Crowd shadowing is not modelled.** The last two rows are geometry plus a single-barrier rule of thumb (Maekawa) for one row of heads. It overstates the loss because sound also passes between heads. It still shows the direction: a horn at chest height fires into torsos; a horn at 1.71 m fires into heads; neither clears a crowd. The 2.0 m height limit is the real constraint.
- Verdict: **keep the horn on top.** The lighter horn box is also the safer one to have at 1.4–2.0 m.

## 7. Sensitivity [S]

| Change (one at a time) | Effect on the conclusion |
|---|---|
| Flatter-topped lobe (55° at −6 dB) | Evenness best at 10° (2.35 dB). Posture gap 9.2 dB at 0°, 7.4 dB at 10°. Tilt matters slightly more. Same answer. |
| Simple Keele model, 55°, no datasheet map | Posture gap 12.9 dB at 0°, 9.1 dB at 10°. Evenness best at 10°. Overstates the off-axis loss; shows no treble narrowing. Same answer. |
| Ear heights 0.2 / 0.85 / 1.65 m | Within 0.3 dB of baseline. Same answer. |
| Direct sound only | Std dev 2.96–3.00 dB for 0–10°, rising to 3.3 dB at 20°. Same answer. |
| Absorbent soffit | Lying level at 0° drops 0.3 dB; rest unchanged. Same answer. |
| Tilt ± 2.5° around 10° | Every number in section 3 moves by less than 0.7 dB. |

## 8. Negative results

- **Tilt does not fix front-to-back unevenness.** Standing front-to-back stays at 10 dB for any tilt from 0° to 20°. That is distance, not aiming. Only keep-out distance or rear tops change it (Addendum 4).
- **"Aim at the floor" is wrong.** 20–25° down gains lying listeners 1 dB over 10° but costs the standing far field 1–2.5 dB of treble and doubles the floor bounce for standing listeners.
- **Wedge under the box does not fit** under the 2.0 m limit at any useful angle.
- **Swapped box order** gives no measurable gain in the empty-room model and is worse behind a crowd.
- **The cross beam is acoustically irrelevant** for mirror reflections from this stack position.
- **Tilt cannot steer 400–700 Hz.** The mouth is too small. The bottom octave of the horn's band goes everywhere regardless.
- **No published beamwidth data exist** for the ME464 beyond the small colour map; no polar files (CLF/GLL) found on B&C's pages.

## 9. Caveats

- Directivity comes from a 400 × 209 pixel datasheet image. Angles are ±3°. The shape inside the −12 dB contour is assumed. I assumed the map is normalised to on-axis at each frequency; the nominal coverage figures are consistent with that, but B&C does not state it.
- The model is a 2-D section along the horn axis. Listeners off to the side see a smaller vertical angle and a horizontal off-axis loss as well. Under the side soffit itself (within 1 m of the side walls) the soffit is overhead all the way and its bounce is stronger than shown.
- Energy sums hide comb filtering. Section 4 gives the comb for the floor separately.
- Reflectances of floor (90 %), soffit (80 %) and slab-through-grating (50 %) are assumptions.
- Horn "centre" at 1.71 m treats the mouth as a point. Closer than about 1.5 m the 0.5 m tall mouth is not a point source.
- The low-mid box (100–400 Hz) is not in this model. It is omnidirectional in the vertical plane at those frequencies; aiming does not apply.
- Crowd shadowing is an estimate only.
- Fit of the tilted horn in the 0.58 m box uses an assumed driver length (about 150 mm behind the horn) [E]. Check on the drawing.

## 10. What to measure on the prototype

1. **Vertical polar of the real horn + driver** outdoors or gated: 0°, ±10°, ±20°, ±30°, ±45°, ±60° at 2 m. Confirms the digitised map, especially 10–16 kHz.
2. **Tilt comparison in the room** with the horn box propped at 0°, 10° and 15° (temporary wedge, before the baffle is cut): response at 1.5 m, 3 m and 5 m along the diagonal, at ear heights 0.2, 0.9 and 1.6 m. Compare 8–16 kHz against 1–2 kHz, and broadband level.
3. **Soffit bounce:** impulse response at the lying position, 2 m and 3 m. Look for a reflection about 1.3–2 ms after the direct sound; compare 0° and 10°. If it is more than 10 dB down at 10°, no soffit treatment is needed.
4. **Floor comb at the lying position:** bare floor versus mat/rug, at 2 m and 4 m.
5. **Crowd test:** treble at 4–6 m standing, empty versus full room. This decides rear tops, not tilt.

## Files

| File | What |
|---|---|
| `scripts/followup4/aiming/digitise.py`, `digitise_out.txt`, `me464_directivity_digitised.json` | Digitised datasheet maps (vertical and horizontal) |
| `scripts/followup4/aiming/source/*.png` | The two map images extracted from the B&C PDF |
| `scripts/followup4/aiming/aim_model.py` | Side-section model |
| `scripts/followup4/aiming/control.py`, `control_out.txt` | Control against `tops/coverage/model.py` |
| `scripts/followup4/aiming/run_aiming.py`, `run_aiming_out.txt`, `results.json` | Tilt sweep, sensitivities, swapped order, mechanics |
| `scripts/followup4/aiming/make_chart_and_extras.py`, `chart_and_extras_out.txt` | Chart JSON, crowd estimate, beam check |
| `scripts/followup4/aiming/chart_data.json` | Chart data (61 KB) |
