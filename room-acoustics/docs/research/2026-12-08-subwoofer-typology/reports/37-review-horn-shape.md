# 37 — Review: is the ME464 the right horn shape, and how was it arrived at?

Date: 2026-12-10. Author: adversarial reviewer (Claude subagent, Fable 5.2), for the lead engineer. Owner: shhhum.
Reviews reports 34 (market survey), 35 (coverage angles) and 36 (loading and crossover).
**Where this review and those reports differ, this review should be used.**

Scripts, raw outputs and chart data: `scripts/followup5/review/`
(`loading_check.py`, `eq_below_crossover.py`, `small_horns_frozen_eq.py`, `steeper_filter.py`, `handover_check.py`,
`coverage_check.py`, `make_chart_data.py`, `add_chart_series.py`, their `*_out.txt` and `*.json`, `chart_data.json`).

**Labels.** [DS] datasheet or maker page, fetched today, URL given. [C] computed by the scripts above.
[M] from memory, unverified. [E] estimate. **Nothing is measured.** No existing file was edited; no git was run.

---

## 1. Verdict in six lines

1. **Keep the ME464.** All three reports reach that, and it survives the checks below.
2. **The earlier study had not analysed the shape.** Report 20 picked the horn because B&C sells it for this driver
   and labels it "300 Hz", and screened others with one rule of thumb. The analysis exists now.
3. **The real reason for the ME464 is narrower than the reports say.** It is the only horn on sale, with maker's
   data for this driver, that lets the horn take over at about 400–450 Hz. That keeps as much midrange as possible
   off the two 12-inch cones, which are the weakest part of the top (+1.4 dB club margin, realistically 0 ± 3 dB).
4. **Its coverage angle is not a reason for or against it.** In this room 70–100° horizontal by 50–60° vertical
   are a tie. The ME464 sits inside that band whichever of B&C's two figures (70 × 55 or 80 × 60) is right.
5. **Report 36's recommendation to raise the crossover to 450–500 Hz is withdrawn.** It came from a calculation
   that boosts the horn by 7–14 dB *below* the crossover. Done the way a DSP would be set up, the margin at 400 Hz
   is about +13 dB, not +1.6 dB [C]. Keep 400 Hz as the design value; it is a DSP setting and can be tried at
   400, 450 and 500 Hz on the prototype at no cost.
6. **A custom horn is not justified now.** Its coverage gain is inside the tie band and its loading gain is not
   needed. No earlier finding in README or reports 20–33 is overturned; three statements need amending (section 8).

---

## 2. What was checked

| Check | Result |
|---|---|
| `followup4/aiming/control.py` re-run | 0.0000 dB, "CONTROL OK" [C] |
| Report 35 baseline re-run through its own model (`hmodel.py`): 70 × 55 / 80 × 60 / 90 × 60, toe-in 45°, best tilt | sd 2.14 / 1.98 / 1.87 dB; report says 2.14 / 1.99 / 1.87. Reproduced [C] |
| Report 35's main result with **my own code** (direct sound only, no reflections, no bands) | 90 × 60 minus 70 × 55: sd −0.25 dB, quiet tenth +1.3 dB. Report: −0.27 dB, +1.3 dB. Reproduced independently [C] |
| Report 36 excursion margins re-run from its driver fit | +1.6 / +5.3 / +8.6 / +15.5 dB at 400 / 450 / 500 / 630 Hz, reference 0.576 mm. Reproduced exactly [C] — and then found to rest on a wrong assumption (section 4, error 1) |
| Report 36 crossover lobe with my own code | −1.9 / −2.5 / −3.2 / −5.5 / −10.9 / −29.9 dB at 400–1,000 Hz. Reproduced [C] |
| Reports 34 and 36 beamwidth of the 12-inch pair with my own code | 120 / 88 / 71 / 59 / 51 / 41° (point sources) and 109 / 82 / 62 / 48 / 38° (pistons). Both reproduced [C] |
| B&C ME464 page [DS] https://www.bcspeakers.com/en/products/horn/1-4/0/ME464 | 80° × 60°, "revised 20/10/20", cutoff 0.3 kHz, 575 × 505 × 460 mm, 4.75 kg, polyurethane. Quote confirmed: "the ME464 is the only horn which can support the full frequency response of our DCX464 coaxial driver." Also: "The 22" (575mm) wide mouth loads an attached driver to 300Hz." |
| B&C ME464 PDF [DS] https://marketing.bcspeakers.com/ME464.pdf | 70° × 55°, file created 2020-10-07, i.e. **before** the revision. The 70 × 55 figure is the superseded one |
| B&C ME464 + DCX464 sheet [DS] https://marketing.bcspeakers.com/ME464-464-8.pdf | 80 × 60; mid section 109.4 dB, high section 105.8 dB at 2.83 V / 1 m; mid minimum impedance 6.3 Ω; power "AES Standard"; "12 dB/oct. or higher slope high-pass filter"; 575 × 505 × 539 mm, 8.5 kg |
| B&C DCX464 page [DS] https://www.bcspeakers.com/en/products/coaxial-driver/1-4/8/dcx464 | 111.1 / 111.4 dB, 110 / 80 W, 0.3–5.5 kHz, crossover 0.3 kHz. No test conditions, no force factor, no mass, no excursion limit — as report 36 says |
| RCF HF950 [DS] https://www.lautsprechershop.de/pdf/rcf/rcf_hf950.pdf | 90° × 50°, 300 × 300 × 208 mm, cut-off 400 Hz. As report 34 says |
| 18 Sound XT1464 [DS] https://www.eighteensound.it/en/products/horn/1-4/0/XT1464 | 60° × 50°, 380 × 304 × 257 mm, cutoff 0.5 kHz, even response "from 800Hz" horizontally and "from 1,5kHz" vertically, 1.4 kg (report 34 says 1.3 kg) |
| audioXpress test [PRESS] https://audioxpress.com/article/test-bench-b-c-speakers-dcx464-high-power-coaxial-compression-driver-and-horn | Prototype horn, 80 × 60, flange 23.5 × 17.5 inch; mid −3 dB at "exactly 300 Hz"; horizontal off-axis only; distortion measured at 104 dB / 1 m only. As report 34 says |

Not checked: forum content (cannot be opened), retailer prices, the horns already ruled out for size.

---

## 3. What is established, what is only plausible, what is not known

**Established** (reproduced by independent calculation, or read directly from a maker's sheet):

- The ME464 is 575 × 505 × 460 mm and fits the 0.70 × 0.58 × 0.72 m box [DS].
- On B&C's own curve the mid section gives 108.0 dB at 400 Hz, 109.6 dB at 500 Hz and 96.8 dB at 300 Hz [DS,
  digitised by report 36]. Against the 500–800 Hz level it is **−3 dB at about 390 Hz** and falls at 27 dB per
  octave below that [C]. **So the horn's working limit with this driver is about 400 Hz, not 300 Hz.** "300 Hz" is
  B&C's label for the flare. (The press test found −3 dB at 300 Hz on the prototype horn. The two disagree by
  about 80 Hz. Unresolved; plan on 400 Hz.)
- No other horn on sale that fits the box has a maker's figure below 400 Hz, and the two nearest (HF950 "400 Hz",
  XT1464 "500 Hz") are 300–380 mm horns [DS].
- Wider horizontal coverage gives more even level in this room, by a small amount: 0.25–0.27 dB in spread and
  1.3 dB at the quietest tenth of positions from 70° to 90° [C, two independent models].
- The crossover lobe for a person lying 1.5 m from the stack is about −2 dB at 400 Hz, −3 dB at 500 Hz, −5.5 dB at
  630 Hz with the 0.41 m spacing [C, three independent calculations including report 24].
- The two side-by-side cones are about 110° wide at 400 Hz, 82–88° at 500 Hz, and narrower than the horn above
  that, with a dead angle appearing from 520 Hz [C].

**Plausible** (one model, no independent data):

- Horn depth, more than mouth area, decides how low the driver can be used (report 36). The direction holds when
  I change the profile family; the exact frequencies move by one step (50–100 Hz) with one modelling choice [C].
- The ME464's large mouth buys tonal consistency across the floor (1.4 dB spread against 3.6 dB for a 270 mm horn)
  and 2.6 dB more direct sound relative to reflections at 500 Hz–1 kHz (report 35). Mechanism is sound; sizes are
  at the edge of the model's ±2 dB uncertainty.
- Club peaks at a 400 Hz crossover move the mid diaphragm about a quarter as far as B&C's own power-rating test
  does (+13 dB margin, range +10 to +15 dB) [C]. Plausible because it follows from simple voltages too: club peaks
  need about 16 V peak at the driver; the rating test applies about 53 V peak with a lower high-pass.

**Not known** (and not knowable without measurement):

- The ME464's true −6 dB width. B&C's map only starts at −12 dB. The same map fits "70 × 55 with a pointed lobe"
  and "80 × 60 with a rounder lobe" almost equally (1.2 against 1.6 dB rms at the −12 dB contour) [C].
- Distortion of the DCX464 at 400–500 Hz at club level. The only published distortion plots are at 104 dB at 1 m,
  20 dB below club peaks.
- The top octave of any custom horn.
- The diaphragm's real excursion limit. B&C publishes none.

---

## 4. Errors found in the three reports, with corrected numbers

| # | Report | What it says | What is wrong | Corrected |
|---|---|---|---|---|
| 1 | 36 (summary lines 1–2, §3, §7) | Excursion margin at club peaks is +1.6 dB at 400 Hz, +5.3 at 450, +8.6 at 500; "raise the crossover to 450–500 Hz"; "400 Hz is on the edge" | The calculation equalises the horn flat at *every* frequency, including far below the crossover: +7 dB of boost at 300 Hz and +14 dB at 250 Hz. 98 % of the computed diaphragm movement comes from below the crossover [C]. The report's own §7 says "do not add boost below the crossover" | With the equaliser held constant below the crossover: **+13.7 dB at 400 Hz, +16.7 at 450, +18.6 at 500, +9.0 at 350 Hz** (model sensitivity); +12.7 / +15.3 / +17.3 / +5.7 dB using B&C's curve as the sensitivity [C, `eq_below_crossover_out.txt`]. Uncertainty about ±2 dB. The excursion argument for raising the crossover falls away |
| 2 | 36 (§3 table, summary 7) | Lowest safe crossover: ME464 500 Hz, XT1464-size 630 Hz, ME90-size 710 Hz, 0.60 m custom 400 Hz | Same cause | **350 / 450 / 560 / 300 Hz** [C, `small_horns_frozen_eq_out.txt`]. The ranking is unchanged; the gap between the ME464 and an XT1464-size horn is about 100 Hz, not 130 |
| 3 | 36 (§8) | "The model is 4.5 dB low at 400 Hz, so the ME464's real margin is probably a little better than stated" | True of the validation run, not of the margin tables. The margin tables use a different directivity rule and are 0.9 dB *above* B&C's curve at 400 Hz, 3.5 dB above at 350 Hz and 5.0 dB above at 300 Hz [C] | In report 36's own method the margin against B&C's curve is −2.0 / +1.7 / +5.0 dB at 400 / 450 / 500 Hz, i.e. 3.6 dB *worse* than printed, not better. Superseded by error 1 in any case |
| 4 | 36 (§3 vs §4) | Uses one ME464 directivity index in the margin tables and another in the hand-over table | 5.4 dB at 400 Hz and 7.0 dB at 500 Hz in the margin tables; 3.0 dB and 5.3 dB in the hand-over table [C] | Use the hand-over values (from B&C's map) |
| 5 | 36 (§3) | "Safe" means ≥ 6 dB margin; 0 dB is the "lowest crossover" | These thresholds are the author's choice [E]. B&C itself rates the mid section at 110 W with a 300 Hz high-pass [DS]. Club level needs about 1 W average | 0 dB margin is not a damage limit. The open question at 400 Hz is distortion, not survival |
| 6 | 36 (§4, §6) | ME464 beam is 124° × 129° at 500 Hz and 86–97° wide at 1–1.25 kHz; "the ME464 is already close to 90°" | Derived from the −12 dB contour with a bell-shaped lobe, the shape report 35 shows fits worst | With report 35's lobe: 95° × 101° at 500 Hz, 72° × 62° at 1 kHz. Honest statement: the −6 dB width is somewhere between 66° and 80° and cannot be read from the datasheet. The "directivity matches from 530 to 950 Hz" range is equally soft |
| 7 | 36 (summary 3, §4) | A smaller horn means an 800–1,200 Hz crossover and a "5–19 dB hole" | The 800–1,200 Hz figure is asserted, not computed. For the one small horn with real evidence (XT1464: maker cutoff 500 Hz [DS], forum builders 500–650 Hz) the crossover is 500–650 Hz. At 630 Hz with the closer spacing of a small horn the lobe is −2.8 dB [C], no worse than the ME464 at 450–500 Hz | The real cost of an XT1464 at about 600–650 Hz is: cone-pair margin +1.4 → about −0.2 dB, cone pair 60–66° wide with a dead angle at 56–60°, 60° horn coverage (quiet tenth about 1.6 dB lower, using report 35's 60 × 40 figure as the nearest case), no pattern control below about 1.1 kHz. Worse, but not a broken design |
| 8 | 35 (§1, §3) | Treats "70 × 55" as the ME464; "p = 1.3 is the only shape that agrees with both B&C's stated 70° × 55° and the −12 dB contour" | 70 × 55 is B&C's superseded figure; the current one is 80 × 60 (revised 20/10/2020) [DS]. 80 × 60 with a slightly rounder lobe (exponent 1.5) fits the −12 dB contour at 1.58 dB rms against 1.18 dB [C] — inside the ±3° digitising error | It does not matter for the room: "70 × 55, exponent 1.3" gives sd 2.14 dB and "80 × 60, exponent 1.5" gives 2.12 dB [C]. What the map pins down is the −12 dB contour, and that is what sets the result. The gap from the ME464 to a hypothetical 90 × 60 horn of the same lobe shape is 0.1–0.3 dB sd and 0.5–1.3 dB at the quiet tenth: a tie either way |
| 9 | 34 (§8, §10) vs 35 | 34: ME464 evenness 1.87 dB (as 80 × 60) or 1.97 dB (as 70 × 55). 35: 1.98 and 2.14 dB | Different model generations (old room size, old lobe shape, different floor). 34's "1.87" for the ME464 is, by coincidence, 35's figure for a 90 × 60 horn | Quote only report 35's figures. Differences between horns agree across both (0.10–0.16 dB from 70 to 80°) |
| 10 | 34, 35, 36 | "Pattern control down to" 543 Hz (34), 621 Hz (35), 590 Hz (36) for the same horn | Same rule of thumb, three sets of inputs (80° or 70°; flange or opening width) | Say "about 550–620 Hz horizontally, 800–900 Hz vertically" |
| 11 | 34 (§4, §8) vs 36 (§4) | 34: the crossover cancellation is "at 71°" with the ME464. 36: "no cancellation angle" | 0.45 m spacing in one, 0.41 m in the other | Same physics; with the cones mounted high (0.41 m) there is no cancellation angle at 400 Hz [C] |
| 12 | 36 (summary 4) vs 35 (§5) and B&C | 36: "depth, not mouth, sets the lowest crossover"; lowest crossover is identical for every mouth size. 35: "mouth size and low cut-off come together". B&C: "the 22" wide mouth loads an attached driver to 300 Hz" | The exact independence from mouth size comes from one modelling term. With that term fixed, a bigger mouth at the same depth is one step *worse* and every figure is one step lower [C, `loading_check_out.txt` (e)] | Depth dominates loading in the model; mouth size sets pattern control. A real low-crossover horn needs both, and only the ME464 has both among horns on sale |
| 13 | 36 (§1) | Mid response "108.3 dB at 400 Hz" | Its own table and data file say 108.0 dB | 108.0 dB |
| 14 | 36 (§3) | Rating test taken as pink noise 300 Hz–3 kHz, voltage from 6.4 Ω [M] | B&C's sheet says only "AES Standard"; minimum impedance 6.3 Ω on the horn [DS] | Other readings (band to 5.5 or 20 kHz; voltage from 8 Ω) shift every margin by −1.1 to +1.0 dB [C]. Small |

Smaller points: report 34 gives the XT1464 as 1.3 kg (maker: 1.4 kg). Report 34's process note about one read-only
`git status` stands as written.

**What survives in report 36:** the model controls, the profile comparison (conical and oblate-spheroid shapes give
5–6 dB less output at 400 Hz than exponential ones in the same size), the lobe table, the cone-pair demand table,
the description of the ME464 as a classic slot-type constant-directivity horn, and the verdict on a custom horn.

---

## 5. How the ME464 was arrived at, stated correctly

1. **Before today:** by association. Report 20 chose it because it is B&C's horn for the DCX464 and is labelled
   300 Hz. The two reviewers accepted "70° instead of 90°" as a +0.2 dB penalty. No angle sweep, no loading
   analysis, no market survey.
2. **After reports 34–36 and this review**, the chain of reasons is:
   - The two 12-inch cones are the top's weakest part. Every 100 Hz the crossover moves up costs them about
     0.5–0.9 dB of club headroom (+1.4 dB at 400 Hz, +0.5 at 500, −0.2 at 630) [C, report 36, method not affected
     by error 1], narrows their horizontal beam (109° → 82° → 62°) and deepens the lobe for people lying close
     (−1.9 → −3.2 → −5.5 dB).
   - So the horn should take over as low as it can. With this driver that needs a horn that is both deep and large.
   - The ME464 is the only such horn on sale, and the only one with maker's curves for this driver. Its curve shows
     it working down to about 390 Hz [DS].
   - Its coverage angle is inside the band where this room cannot tell horns apart.
   - Its mouth is large enough to hold the pattern down to about 550–620 Hz, which keeps the tone consistent across
     the floor.
3. **What it is not:** it is not an optimum found by search. If money and measurement gear were no object, a
   custom 90° × 50–60° horn about 0.55–0.60 m deep would be marginally better on paper. The gains are 0.04–0.3 dB
   in evenness and a crossover perhaps 50 Hz lower, in a study whose uncertainty is ±2 dB.

---

## 6. Alternatives nobody considered

| Alternative | Result | Why |
|---|---|---|
| **Leave the crossover decision to the prototype.** | Recommended | The low-mid/horn crossover is a DSP number. 400, 450 and 500 Hz can all be tried in an afternoon. Nothing in the build depends on it. None of the three reports says this plainly |
| **Steeper filter on the horn** (48 dB per octave instead of 24) | Small gain: +2.5 dB excursion margin at 400 Hz, +0.8 dB at 500 Hz once the equaliser is set sensibly [C, `eq_below_crossover_out.txt`] | Not needed. Worth trying only if distortion at 400 Hz is audible |
| **ME464 turned on its side** (60 × 80) | Worse: sd 2.75 against 2.26 dB, quiet tenth 0.8 dB lower [C]. The stack would also be 2.07 m (limit 2.00 m) | This room wants width, not height |
| **Only one of the two cones playing above about 250 Hz**, so the pair does not narrow | Not worth it | A single cone stays wide to 800 Hz [C], but it would carry the 250–400 Hz band alone: about 2.7 dB more drive on that cone [E], more than the +1.4 dB there is. And at 400–500 Hz the pair is already as wide as the horn (82–109°) |
| **Cheaper small horn for rear tops only**, if rear tops are ever built | Open; plausible | With four tops each needs about 4 dB less (Addendum 4), so the cone pair could afford a 600–650 Hz crossover. An XT1464 costs about €420 less per top [RT, report 34]. Report 35 did not test small rear horns with large front ones. Decide when rear tops are decided |
| **Horns not surveyed** | Gap | Beyma TD-series, Limmer's larger horns, P.Audio, PRV, Fane, Radian, and small makers that print or mill horns to order (e.g. Audiohorn) [M]. None is known to me to be both ≥ 0.45 m deep and ≤ 0.66 m wide with a 1.4 inch throat, but this was not checked |

---

## 7. What would change the answer

- **Measured distortion of the DCX464 at 400–500 Hz at club level is bad.** Then the crossover goes to 500–550 Hz,
  the cone pair's margin falls to about 0 to +0.5 dB, and the pressure moves to the low-mid section (four tops,
  or more cone area), not to the horn.
- **B&C's polar data, or a measurement, shows the −6 dB width is under about 65°.** Then try toe-in 40° first
  (report 35). Still not a reason to change horn.
- **The ME464 cannot be bought.** One search result suggested Parts Express had it on back-order (unverified).
  The fallback is the XT1464 at about 600–650 Hz with the costs in error 7, not a redesign.
- **Rear tops are built.** A cheaper horn becomes defensible for the rear pair (section 6).
- **Measurement gear is bought.** Only then is a custom horn worth a prototype, with the ME464 as the reference.
- **The walls turn out more reflective than assumed.** That favours the narrower, large-mouth horn, i.e. the ME464.

---

## 8. Earlier statements: what must be retracted or amended

**Nothing in README or reports 20–33 is overturned.** Reproduced and standing: the Keele figures of report 20, the
−2.0 dB lobe of report 24 (−1.9 dB here), the rejection of 60° × 40°, the "+0.2 dB" evenness penalty of Addendum 4
(now 0.10–0.27 dB), and the 10° tilt of reports 26/30 (report 35 finds evenness flat from 10° to 20°).

Three statements should be amended:

| Where | Statement | Amendment |
|---|---|---|
| Addendum 4, finding 4; reports 23 and 25 | "ME464 is 70° × 55°: … +0.9 dB mid/high demand" | **Withdraw the "+0.9 dB demand" clause.** It compares horns at equal on-axis level. A wider horn of the same size is less sensitive on axis by about 1.4 dB, so per unit of sound on the floor the ME464 needs about 0.5 dB *less* drive than a 90 × 60 horn [C, report 35]. Also give the angle as "80° × 60° nominal (B&C, revised 20/10/2020; older sheet 70° × 55°); true −6 dB width not known, 66–80°" |
| Addendum 4, recommendation table; report 23 | Mid band "400 Hz–4 kHz … horn, 300 Hz cutoff … 111.1 dB (datasheet)", max peak 137.5 dB; high 111.4 dB, 133.4 dB | Add: on the ME464, B&C's curve gives **108.0 dB at 400 Hz** and 109.6 dB at 500 Hz, with the −3 dB point near 390 Hz [DS]. This closes report 24's open item 11; its +8.8 dB mid margin absorbs it. B&C's sheet for the horn-plus-driver lists **109.4 dB (mid) and 105.8 dB (high)**, lower than the bare-driver 111.1 / 111.4 dB the earlier reports used [DS]. B&C's own high-section curve reads 110–114 dB at 4–16 kHz, so the 105.8 dB figure is unexplained. If it is right, the high section has 5.6 dB less headroom (still about +8 dB: 133.4 − 5.6 = 127.8 dB against the 119.9 dB that report 23 asks for in the 4 kHz octave) and 5.6 dB less hiss, and the 12 dB pad on the high section in Addendum 5 item 5 is larger than needed. Ask B&C; re-check reports 28/32 when answered |
| Addendum 4, crossovers | "LR4 at … 400 Hz" | Keep 400 Hz as the design value. Add: "adjustable 400–500 Hz in DSP; set on the prototype by measured response and distortion; no equaliser boost below the crossover" |

Within this follow-up, do **not** carry these into README or the HTML report: report 36's "+1.6 dB at 400 Hz",
"raise the crossover to 450–500 Hz", "lowest safe crossover 500 / 630 / 710 Hz" and "5–19 dB hole with a smaller
horn"; report 34's absolute evenness figures (1.87 / 1.97 dB).

---

## 9. Wording I would allow in an owner-facing section

> **Is the ME464 the right horn?**
>
> Yes. The ME464 is the right horn for this top, but the first study chose it without analysing its shape, so we
> have now done that analysis.
> We modelled 35 combinations of coverage angle in the room.
> Wider horns give slightly more even level, but from 70° to 90° the spread across the floor improves by only
> about a quarter of a decibel.
> Anything from 70° to 100° wide and 50° to 60° tall is a tie; the ME464 (80° × 60° on B&C's current sheet) is
> inside that band, and only horns of 60° or narrower are clearly worse.
>
> The horn's size matters more than its angle.
> A large, deep horn can take over from the two 12-inch drivers at about 400 Hz; a small horn has to hand over at
> 600 Hz or higher.
> The 12-inch drivers are the part of the top with the least headroom, and each 100 Hz of extra range costs them
> between half a decibel and one decibel.
> The large mouth also keeps the tone the same as you move around the room.
>
> We surveyed more than 30 horns, and no other horn on sale fits the box, takes this driver and works down to
> 400 Hz.
> The nearest alternative is a smaller horn that costs about €420 less per top and would leave the 12-inch drivers
> with no spare headroom at club level.
> A custom horn could be slightly better on paper, but the gain is smaller than the uncertainty of our models, it
> would cost about the same, and we could not confirm the result without measurement equipment.
>
> B&C labels the horn "300 Hz", but its own response curve shows it working down to about 400 Hz.
> We will set the hand-over between 400 and 500 Hz when the first top is built and measured; nothing in the build
> depends on that choice.
> None of this has been measured: all figures are calculations or come from makers' datasheets.

(15 sentences. "More than 30 horns" is the row count of report 34's three tables; "€420" is €965 − €541 from
report 34; "35 combinations" is report 35's grid.)

### The one table

| Option | Size, mm | Maker's coverage | Workable crossover | 12-inch pair's club headroom left | Cost per top, horn + driver | Data with this driver |
|---|---|---|---|---|---|---|
| **B&C ME464** | 575 × 505 × 460 | 80° × 60° (older sheet 70° × 55°) [DS] | 400–450 Hz [DS curve + C] | +1.4 to +0.9 dB [C] | €965 [RT] | B&C response, impedance, both directivity maps; two press tests |
| 18 Sound XT1464 | 380 × 304 × 257 | 60° × 50° [DS] | 500–650 Hz [DS, FORUM] | +0.5 to −0.3 dB [C] | €541 [RT] | maker's polars; forum measurements |
| RCF HF950 | 300 × 300 × 208 | 90° × 50° [DS] | about 600–700 Hz [E] | about −0.1 to −0.5 dB [C] | about €529 [M] | none |
| Custom horn filling the box | up to 660 × 540 × 600 | 90° × 50° | 350–400 Hz [C] | +1.4 dB | about the same or more [E] | none until built and measured |

(Also in `scripts/followup5/review/chart_data.json`, series `horn_options_table`.)

### The charts

1. **"Angle hardly matters."** Evenness against horizontal angle, with the tie band shaded.
   Series `grid_front_pair_ME464_mouth_toe45` (metric `sd`, and `p10` for the quiet tenth) in
   `scripts/followup5/coverage/chart_data.json`. Mark 80° as the ME464 and shade ±0.5 dB sd around it.
   Optional overlay: `horizontal_angle_independent` in `scripts/followup5/review/chart_data.json` (the independent
   re-derivation).
2. **"Why a low crossover, and what each step up costs."** Against crossover frequency (400–800 Hz): the
   12-inch pair's remaining headroom (`cone_margin_left`), the level for a person lying 1.5 m away
   (`lobe_lying_1p5m`) and the width of the 12-inch pair's beam (`pair_width`), all in series
   `crossover_tradeoff_me464` of `scripts/followup5/review/chart_data.json`. Mark the workable range of each horn
   from the table above. Do **not** plot the `excursion_margin_*` lines of that series or
   `excursion_margin_vs_crossover` / `lowest_crossover` from `scripts/followup5/loading/chart_data.json`; they carry
   error 1. If an excursion chart is wanted, use `excursion_margin_corrected` from the review folder.

Useful third, for the technical appendix only: `bc_mid_response` (review folder) — B&C's curve with the knee at
about 390 Hz, which shows at a glance why "300 Hz" should not be quoted as the working limit.

---

## 10. Negative results of this review (recorded so they are not repeated)

- I expected the coverage result to depend on reflections and band weighting. It does not: a direct-sound-only
  model gives the same 70° → 90° difference to 0.02 dB.
- I expected B&C's 80 × 60 revision to move the ME464 toward the model's optimum. It does not, because the map's
  −12 dB contour, not the label, sets the model's result.
- Replacing the model's sensitivity with B&C's curve made report 36's margins *worse* (−2.0 dB at 400 Hz), the
  opposite of what that report expected. The real fault was elsewhere (boost below the crossover).
- A crude hand estimate of diaphragm travel (fully loaded throat, 90 cm² diaphragm [E]) gives 0.34–0.75 mm for the
  500 Hz octave's club peak placed at one frequency, about 10 dB more than the fitted model. Absolute millimetres
  from either are not trustworthy; only ratios against the rating test in the same model are used.

## 11. Limits of this review

- Nothing is measured. My excursion correction uses report 36's fitted driver, which is not unique.
- The independent coverage model shares report 35's geometry assumptions (stack positions, floor definition).
- I did not re-check prices, forum content, or the horns ruled out for size.
- The 105.8 dB high-section figure is reported as found; I could not resolve it against B&C's curve.

## 12. Files

All in `scripts/followup5/review/`:

| File | What it is |
|---|---|
| `loading_check.py`, `_out.txt`, `.json` | Reproduces report 36's margins; B&C curve as sensitivity; readings of the rating test; depth against mouth |
| `eq_below_crossover.py`, `_out.txt`, `.json` | Error 1: share of excursion from below the crossover; corrected margins |
| `small_horns_frozen_eq.py`, `_out.txt`, `.json` | Error 2: lowest crossover by horn size, corrected; volts and watts |
| `steeper_filter.py`, `_out.txt` | 48 dB per octave option |
| `handover_check.py`, `_out.txt`, `.json` | Own-code beamwidths, lobe, rule-of-thumb inputs, directivity-index inconsistency |
| `coverage_check.py`, `_out.txt`, `.json` | Controls, 70 × 55 against 80 × 60 fit, independent model, horn on its side |
| `make_chart_data.py`, `add_chart_series.py`, `make_chart_data_out.txt`, `chart_data.json` | B&C curve knee, trade-off table, ten chart-ready series with units and notes |

Run order: `loading_check.py`, `handover_check.py`, `coverage_check.py` (about 1 min), `eq_below_crossover.py`,
`small_horns_frozen_eq.py`, `steeper_filter.py`, `make_chart_data.py`, `add_chart_series.py` (python3 + numpy).
The `*_out.txt` of scripts that import `loading_check.py` begin with that script's own printout.
