# 43 — Practical review of reports 38–41: a short Altec-style horn on the 12-inch low-mid pair; triangular sub base

Date: 2026-12-10. Author: Claude (Fable 5.2) agent, adversarial practical reviewer (builder / system tech) of
follow-up 6. Owner: shhhum. Reviews reports 38 (prior art), 39 (loading), 40 (coverage / crossover) and 41
(packaging, triangular base). **Nothing is measured.** This review overrides the studies where they differ.

Script and output: `scripts/followup6/review/practical_check.py`, `practical_check_out.txt`,
`practical_check_results.json` (python3, standard library only). Controls (six recorded figures: 173.6 L gross,
1.975 m stack, 323 mm cell, 1.422 m legs, area ratio 2.34, Keele 403 Hz) reproduced before any new number.

Web checks made today: B&C 12NW100-8 product page, B&C ME464 product page, B&C DCX464 sheet (via search), Altec
828B drawing 3D438-03 (M. Kay redraw, both sheets read as images), Martin Audio W8 datasheet page 1.
Labels: [W] read on the web today, [C] computed in the review script, [E] my estimate.

## 1. Corrections (numbered; the rest of the review refers to these)

1. **The mouth the three acoustic reports modelled does not fit.** Reports 38, 39 and 40 use 0.33 × 0.40 m per
   driver (0.132 m²) or 0.68 × 0.40 m shared. With 18 mm ply the inside face is 664 × 384 mm; the largest cell is
   323 × 384 mm (0.124 m²), as report 41 says. The modelled mouth is 6 % too large (+0.27 dB on the area bound)
   and 16 mm too tall [C]. Small, but always in the horn's favour. Use report 41's cell.
2. **A fixed horn with front-removable drivers has no horizontal flare at all.** The frame is 319 mm [W]; the
   cell is 323 mm. To get the driver out through the front the throat must be at least 319 mm wide, so the side
   walls are parallel (2 mm per side) and only the top and bottom open (32.5 mm each) [C]. That is a recess,
   which reports 27 and 39 both show is the peakier shape. Only a **bolt-on insert that covers the driver
   flange** can start at the 281 mm cut-out and flare 21 mm per side. Report 41 reaches the same conclusion
   (section 5); reports 38–40 never mention it.
3. **An 18 mm centre wall cannot stand between the two frames.** Two 319 mm frames in 664 mm leave 26 mm in total
   (report 41: 6.5 / 13 / 6.5 mm). The centre wall and both side walls of an insert must be rebated over the
   flanges and bolt heads, or made thinner. Buildable, but it is CNC work, and each rebate is a leak or a buzz.
4. **"As built, cones mounted high, 0.41 m below the horn centre" cannot be built.** The models put the horn
   centre at 1.71 m. The highest possible 12-inch centre is 1.2175 m (box top 1.395 m − 18 mm panel − 159.5 mm
   frame radius). Spacing is therefore **0.49 m** with the horn at 1.71 m, or **0.44–0.45 m** if the horn is
   mounted as low as its box allows (centre 1.662 m) [C]. 0.41 m would need the frame to pass through the top
   panel. Consequences:
   - The baseline crossover dip for a listener lying 1.5 m away is −2.3 to −2.9 dB at 400 Hz and −3.8 to −4.8 dB
     at 500 Hz, not −1.9 / −3.2 dB [C, same formula as reports 36/40; control −1.92 / −3.15 dB reproduced].
     This touches README Addendum 4 (finding 1, "−2 dB") and Addendum 6 item 2 — for the lead to amend.
   - Report 40's "one real cost the DSP cannot fix" is overstated. A mouth centred in the box sits only 32.5 mm
     below the highest possible cone centre. The true penalty is **−0.4 dB at 400 Hz** (0.4925 → 0.525 m), not
     −1.4 dB [C]. Report 40 itself flagged the 0.41 m figure as doubtful; it is confirmed wrong.
   - Action that costs nothing: mount the ME464 as low in its box as the rake allows (wins 45 mm, 0.5 dB).
5. **Cone spacing 0.35 m (report 40) does not fit.** Maximum centre spacing is 345 mm with both frames against
   the side walls; 332 mm with equal gaps. Report 36's 0.335 m is right, so the as-built width at 400 Hz is 109°
   (reports 36, 38), not 103°. The waveguide then narrows it by about 10°, not 6°. No change to the verdict.
6. **Port sizes disagree, and the ports hardly fit even on today's flat baffle.** Report 19 specified 2 × 100 mm
   round ports; report 39 says "the two 140 mm ports"; report 41 uses a 664 × 45 mm slot as "today's layout".
   With the drivers hard against the top the largest round port that fits in a bottom corner is exactly 100 mm,
   with no flange and no ply left around it; with the drivers centred, 78 mm [C]. 140 mm never fits on the
   front. So "the horn pushes the ports off the front" is half true: **the port layout was never drawn.** The
   only front layout that works today is the full-width slot (45 mm + 18 mm shelf in the 65 mm strip). This must
   be settled for the plain box whatever happens to the horn.
7. **Report 39's "0.33 × 0.28 m mouth leaves a 0.10 m strip for the ports and loses no gain" does not work.** The
   inside height leaves 104 mm in total, and at most 84.5 mm in one strip if the mouth is concentric with the
   driver [C]. 140 mm ports do not fit. A 280 mm opening is smaller than the 281 mm cut-out (no vertical flare)
   and the 319 mm frame cannot pass it.
8. **Altec dimensions: use report 38's; reports 39, 40 and 41 are from memory and partly wrong.** From the drawing
   [W]: cabinet 30 × 42 × 24 in (762 × 1067 × 610 mm); mouth 28½ × 20⅜ in (724 × 518 mm, 0.375 m²); horn floor
   14⅝ in at 14° = **0.36 m deep**; baffle 18 × 17 in with a 13¼ in hole cut to 8 in wide (640 cm² [C]). Mouth ÷
   cone 4.4, mouth ÷ throat 5.9. Report 39's "roughly 0.4–0.6 m deep" is wrong: its 0.45–0.60 m "Altec-sized"
   rows are deeper than any 828 and should be read as "a horn bigger than the Altec". Report 41's 0.36 m² / 4.2
   is within its stated tolerance. Report 40's "exact dimensions not found" is superseded.
9. **Report 38's headline "at 400 Hz, where the pair is short of headroom, the horn adds no sound power" is wrong
   twice.** (a) The pair is not short at 400 Hz: report 39 shows the voltage is spent at 100–177 Hz (117 of
   149 V) and the cones move 0.2 mm at 400 Hz; Addendum 6 item 4 gives +13.7 dB travel margin there. (b) The
   three analysts disagree on the power gain at 400 Hz for the same 0.15 m horn: +0.6 dB (report 38), +2.5 dB
   (report 39), and report 40's directivity change (+1.0 dB) implies +1.5 to +2.2 dB. Report 38 is the outlier.
   The conclusion survives for a better reason: the horn helps least at 100–177 Hz, where the limit is.
10. **Report 38 used assumed driver data where the datasheet has figures.** Qms 7 assumed, Bl 29.1 T·m derived;
    B&C lists Qms 3.6 and Bl 28 T·m [W]. Effect a few tenths of a dB near the box resonance, none on the verdict.
11. **Slack volume is quoted four ways**: 42 L (report 39), 48 L (report 41), "about 50 L" (report 24), 64 L
    (reports 38 and 40, citing report 31). My figure with report 41's overheads: 48 L [C]. Use 42–48 L; 64 L is
    unsupported. A bolt-on insert takes the whole slab: 25 / 38 / 51 L at 100 / 150 / 200 mm. So the deepest
    insert that keeps 110 L net is 150–190 mm; report 41's "about 170 mm" is fair, **200 mm does not fit**.
12. **"One 15-inch in the present face reaches ratio 3.0" (report 41, section 2.5): a 15-inch does not fit the
    face.** Typical 15-inch frames are 387–393 mm [E, not looked up today]; the inside height is 384 mm.
13. **The sideways horn (report 41, section 7) omits its worst resonance.** A mouth 2.0 m wide has side-to-side
    standing waves at 85 Hz and 171 Hz [C]. Two centred drivers moving together skip the 85 Hz one but drive
    the 171 Hz one, in the middle of the band. Report 41 quotes only the 447 Hz floor-to-roof figure. It stays
    an unreviewed idea; it should not be called "the only shape that reaches an Altec-like ratio" without that.
14. **Cost table omits real items.** Not counted: the mouth guard (0.25 m² of hex sheet plus frame per top),
    gaskets, T-nuts, paint, and a measurement microphone — without which the insert cannot be equalised
    (correction 16). Hours (5–8 for a 100 mm horn) are right for a CNC-cut kit, low for hand-cut compound bevels
    (8–16 h [E]). The arithmetic itself reproduces (EUR 214–512 and 366–826 against 220–520 and 380–860).
15. **Stack clearance is 25 mm for everything between three boxes.** 0.975 + 0.42 + 0.58 = 1.975 m [C]. Rubber
    pads, feet or locating blocks at two joints must total under 25 mm. No report says so. Not a horn issue, but
    any "the box can grow a little" suggestion fails on it.
16. **Every positive recommendation in reports 39 and 41 needs gear the owner does not have.** See section 4.

## 2. Datasheet dimensions

| Item | Used in the reports | Checked today | Verdict |
|---|---|---|---|
| 12NW100 overall / bolt circle / cut-out | 319 / 299 / 281 mm | 319 / 299 / 281 mm [W] | CONFIRMED |
| 12NW100 depth / flange / weight / volume | 137 mm / 13 mm / 8.2 kg / 2.7 L | same [W] | CONFIRMED |
| 12NW100 Sd, Xmax, Re, Le, Mms, Fs, Qts, Vas | 531 cm², 9 mm, 5.1 Ω, 1.9 mH, 119 g, 42 Hz, 0.20, 44 L | same [W] | CONFIRMED |
| 12NW100 Bl, Qms | 28 (report 39); 29.1 and 7 (report 38) | 28 T·m, 3.6 [W] | report 39 CONFIRMED; report 38 CORRECTED (item 10) |
| 12NW100 sensitivity, power | 96 dB, 1000 W | 96 dB, 1000 W nominal [W] | CONFIRMED |
| "Earlier reports used 315 mm" | 319 mm now | 319 mm [W] | CONFIRMED (the 315 was wrong) |
| ME464 size, weight | 575 × 505 × 460 mm | 575 × 505 × 460 mm, 4.75 kg [W] | CONFIRMED |
| ME464 coverage, flare label | 80° × 60°, 300 Hz | 80° × 60°, 0.3 kHz [W] | CONFIRMED |
| DCX464 | driver 0.46–0.60 m behind the mouth | 152 mm diameter, 78 mm deep, 3.64 kg [W] | CONFIRMED (460 + 78 = 538 mm; fits the 681 mm inside depth) |
| ME464 raked 10° in the 0.58 m box | mouth 497 mm, "about 30 mm" to give | 497 mm; 47 mm spare, about 30 after the flange [C] | CONFIRMED |
| Altec 828 (report 38) | 724 × 518 mm mouth, 0.36 m deep, 640 cm² throat, 762 × 1067 × 610 mm | same, from the drawing [W, C] | CONFIRMED |
| Altec 828 (reports 39, 40, 41) | from memory | — | CORRECTED (item 8) |
| Martin Audio W8 | 2 × 12-inch horn, 80–750 Hz | page 1 of the datasheet [W] | CONFIRMED; box size and 106 dB not re-read |
| A7 reissue figures, Funktion-One, JBL PD6212, Keele's Fig. 6 readings | report 38 | not re-checked | UNSUPPORTED by this review (not contradicted) |

## 3. Do the geometries fit? (my arithmetic)

| Claim | Report | My result | Verdict |
|---|---|---|---|
| Inside face 664 × 384 mm; two frames take 638 mm; 26 mm and 65 mm spare | 41 | same | CONFIRMED |
| Cell 323 × 384 mm; mouth ÷ cone 2.34; bound +3.7 dB | 41 | 2.336; +3.7 dB | CONFIRMED |
| Mouth 0.33 × 0.40 m per driver "fits" | 38, 39, 40 | 16 mm too tall, 7 mm too wide | CORRECTED (item 1) |
| Fixed horn: 4 mm clearance to pull the driver | 41 | 4 mm; and therefore zero horizontal flare | CONFIRMED, sharpened (item 2) |
| Stack 1.975 m, unchanged by a short horn | 41 | 1.975 m | CONFIRMED (25 mm for all pads, item 15) |
| Box gross 173.6 L; slack about 48 L | 41 | 173.6 L; 48.2 L | CONFIRMED (±10 L; item 11) |
| Fixed horn to 200 mm keeps 110 L net | 41 | 5 L left at 200 mm with 12 mm walls | CONFIRMED, no margin |
| Bolt-on insert to about 170 mm keeps 110 L net | 41 | 150–190 mm depending on slack | CONFIRMED |
| 300 mm horn needs +67 to +129 mm of depth | 41 | slack short by 17–28 L = 65–110 mm | CONFIRMED within the overhead guess |
| Ratio 4 needs a 0.68 m box, stack 2.23 m | 41 | 664 × 640 mm mouth → 2.231 m | CONFIRMED |
| Horn box can give about 30 mm | 41 | 47 mm less flange | CONFIRMED |
| Ports no longer fit on the front | 39, 41 | true, but barely fit today either | CORRECTED (item 6) |
| 0.33 × 0.28 m mouth with a port strip | 39 | does not work | CORRECTED (item 7) |
| Cones "mounted high", 0.41 m spacing | 40 (from 23/24) | 0.44–0.49 m | CORRECTED (item 4) |
| Mouth centre drops to 0.525 m: −1.9 → −3.3 dB | 40 | −2.9 → −3.3 dB | CORRECTED (item 4) |
| Cone centres 0.35 m | 40 | 0.332–0.345 m | CORRECTED (item 5) |
| Delay re-set: −0.6 / −2.6 / −6.9 dB at 400 Hz if left | 40 | not re-derived; plausible (0.1 m = 42° at 400 Hz → −0.6 dB) | CONFIRMED for 0.1 m; others not checked |
| Triangle: legs 1.422 m, face 2.011 m, depth 1.006 m, same area | 41 | 1.422 / 2.011 / 1.005 m | CONFIRMED |
| Low-mid box overhangs the triangle face by 62 mm | 41 | 62 mm | CONFIRMED |
| Undivided triangle 128 Hz; half 185 Hz | 41 | 128 / 185 Hz (formula only) | CONFIRMED |
| Triangle saves 0.50 m² and 0.42 m per corner | 41 | not re-derived beyond the footprint | plausible; UNSUPPORTED if the prism must stand 100 mm off the lining (report 41 says so itself) |
| Sideways horn, ratio 7.3 | 41 | 7.3; but cross modes 85 / 171 Hz | CORRECTED (item 13) |

## 4. What cannot be verified without measurement gear

The README records that the owner has no measurement gear (Addendum 6, items 3 and 7).

- **The loading gain itself.** Report 39's case rests on +1.4 dB of voltage headroom for a 100 mm horn, with ±1 dB
  model error, added to a margin that is 0 ± 3 dB. Report 31 already ruled that this kind of model gives upper
  bounds for shapes wider than deep (real 50–100 %). So the real figure is +0.7 to +1.4 dB [E]. A with/without
  comparison must resolve under 1 dB at 100–180 Hz. Indoors in a 6 m room that band cannot be time-windowed;
  only a same-position A/B with a calibrated microphone, or an outdoor ground-plane measurement, will do it.
- **The equalisation.** Every horn depth adds a 2–8 dB resonance between 200 and 315 Hz and raises ripple from
  4.1 to 6.7–8.9 dB (report 39). That cannot be set by ear. Without a microphone the insert makes the top worse.
- **The delay.** Report 40: the low-mid delay must be re-set (0.3–0.9 ms). That needs an impulse measurement.
- **Cone travel and heating** cannot be checked at all with a microphone; the "headroom" is a model quantity.
- **Report 38's "keep a 50–100 mm bevel as a look"** is the only suggestion that needs no gear — provided it is
  50 mm or less (report 39: +0.7 dB, inside the error; first resonance 332 Hz at +1.7 dB).

A USB measurement microphone and free software cost about EUR 100–150 [E]. The Addendum 4 list ("to measure on
the first top") already needs one. **Buy it before any horn insert; it is the cheapest item in the project and
every open question waits on it.**

## 5. What a competent builder would object to

1. **Service.** The stack is in a corner with 35–37 kg on top. A fixed horn means pulling an 8.2 kg driver
   through a 323 mm tunnel with 2 mm each side. Report 41 is right: bolt-on insert or nothing.
2. **The insert is not a simple part.** Eight trapezoids with compound bevels, rebated over two flanges and
   sixteen bolt heads, gasketed to the baffle, with a centre wall that has 13 mm to stand on (item 3). Unbraced
   12 mm panels up to 384 mm wide in a 100–400 Hz sound field will buzz; each needs a rib.
3. **A shelf at 1.0–1.4 m in a public room.** The horn floor is a ledge. Report 41's mouth guard is mandatory,
   costs money (item 14), and is one more large panel on point fixings — the rattle risk Addendum 5 item 4
   already names as "the real risk".
4. **The ports.** Not drawn for the plain box (item 6). With a horn they go to the side panels, 0.46–0.51 m from
   a lined wall, where nobody has simulated them. Or the box goes sealed (−0.7 dB, −2.3 dB travel margin).
5. **Depth of the box.** Nothing may make the low-mid box deeper: it already overhangs a square-on sub by 0.30 m
   (Addendum 4) and the triangular base by 62 mm.
6. **What it buys.** 220–860 EUR and 3–14 kg per top for at most +1.4 dB in a model, in exchange for a resonance
   in the middle of the vocal range that must be equalised with gear not yet owned.
7. **Triangular base** (not a horn matter): each half is about 100 kg and wedge-shaped; the 45° tips are weak
   and useless; it covers 2 × 1.4 m of corner wall lining. Check the lining question (report 41, section 6.5)
   before drawing it. The split wall is required — agreed.

## 6. Cost and weight

| Figure | Report 41 | Check | Verdict |
|---|---|---|---|
| Extra cost per top, 100 / 300 mm | EUR 220–520 / 380–860 | arithmetic 214–512 / 366–826 | CONFIRMED as arithmetic; UNSUPPORTED as prices (guessed rates, European, no Taiwan check; items omitted, item 14) |
| Extra weight | 2.6–13.8 kg | 12 mm birch at 680 kg/m³: 2.6 kg (100 mm), 8.4 kg (300 mm, wedges kept) | CONFIRMED |
| Low-mid box 46 kg | 46 kg | 47 kg | CONFIRMED |
| Horn box 35 kg | 35 kg | 37 kg | CONFIRMED |
| "12–47 % of the EUR 1.84k per top" | — | 12–47 % | CONFIRMED |
| Triangle +17 % ply, 72 vs 61 kg of panels | — | not re-derived | plausible, not checked |

## 7. The pipeline finding in report 39 (2.26 V, not 2.83 V)

**CONFIRMED by an independent route.** B&C's efficiency (1.7 %) gives 94.4 dB for 1 W in half space. One watt
into the 5.1 Ω coil resistance is 2.258 V. At a true 2.83 V the figure is 96.4 dB; B&C states 96 dB [W, C]. The
recorded single-driver curve peaks at 94.6 dB. So the curves labelled "per 2.83 V" are 1.96 dB low, and the
voltage-limited club margin of the 12-inch pair is about **+3.4 dB, not +1.4 dB**, if the demand side stands.
I did not re-derive the demand side or check whether the amplifier figures of reports 28/32 ("no margin on the
Unica") inherit the same 2 dB. The lead should, because it matters more than the horn: it removes most of the
reason for wanting more low-mid output.

## 8. Claims list

**Report 38**
- CONFIRMED: Altec 828 dimensions and ratios (drawing). Altec is a 200–800 Hz horn on one 15-inch. Our face has
  less mouth for two cones than Altec used for one. No pattern control below about 400 Hz. Two horns or one
  shared mouth are the same. On-axis gains agree with report 39 within 0.7 dB (two independent codes).
- CORRECTED: verdict 5, both halves (item 9). Driver Qms and Bl (item 10). Mouth size (item 1). "64 L spare"
  (item 11).
- UNSUPPORTED: Altec horn gain "about 5 dB" (forum summaries; report says so). "Real peaks 50–100 % of the model"
  (estimate). 1970s time-alignment history (report says so). One-12-inch-in-a-full-width-horn row (single model
  run, no cross-check).

**Report 39**
- CONFIRMED: the limit is voltage/heat at 100–177 Hz, not travel and not 400 Hz (consistent with reports 24, 37).
  Datasheet parameters. Flare law and throat squeeze do not matter. The 2.26 V finding (section 7).
- CORRECTED: Altec depth (item 8). Port size and the 0.33 × 0.28 m mouth (items 6, 7). Mouth size (item 1).
- UNSUPPORTED: "+1.4 dB from 0.10 m" as a real gain (on-axis, upper-bound model, oversized mouth, ±1 dB; not
  re-run by me). "42 L spare" (guess; 48 L by report 41). "Decide on the prototype by measuring" (no gear).

**Report 40**
- CONFIRMED: no pattern effect below 400 Hz; depth irrelevant to pattern; hand-over cannot move; room effect nil.
  Controls as stated. Its own doubt about the 0.41 m spacing.
- CORRECTED: 0.41 m baseline and the size of the "real cost" (item 4). 0.35 m cone spacing (item 5). "Altec
  dimensions not found" (item 8). Mouth size (item 1).
- UNSUPPORTED: ±10° / ±0.5 dB error estimate (infinite-baffle model of a 0.70 m box in a corner).

**Report 41**
- CONFIRMED: every face, volume, stack and triangle figure I recomputed (section 3). Bolt-on insert as the only
  serviceable form. Mouth guard required. Split the triangle.
- CORRECTED: 15-inch in the present face (item 12). Sideways-horn resonances (item 13). Altec ratio (item 8,
  within its tolerance). Cost omissions (item 14). "Today's" port layout was never fixed (item 6).
- UNSUPPORTED: all prices and hours (guesses, stated as such). Triangle saving if a wall stand-off is required.
  Sideways horn as a whole (unsimulated, stated as such).

## 9. Overall judgement

**Not worth doing. Not worth prototyping now. Possibly worth a half-day experiment later, after a microphone
exists and the rest of the first-top measurement list is done.**

Reasons, in order of weight:

1. The pair's limit is at 100–177 Hz. A horn that fits is under a tenth of a wavelength deep there and adds
   +0.5 to +1.3 dB at 100–125 Hz in an upper-bound model. That is inside the model's own ±1 dB.
2. The +1.4 dB margin it was meant to protect is probably +3.4 dB already (section 7).
3. It adds a 2–8 dB resonance at 200–315 Hz, which needs measurement gear to tame.
4. It costs the ports, front service, a guard, EUR 220–860 and 3–14 kg per top.
5. Every "real Altec" version breaks the 2.00 m stack. Four analysts and both earlier reports (27, 31) agree.

**Cheaper ways to the same benefit (more clean output from the low-mid at 100–180 Hz):**

| Route | Gain | Cost | Fits? |
|---|---|---|---|
| Confirm the 2.83 V correction | +2.0 dB on paper | none | — |
| Sub crossover 100 → 120 Hz (report 25) | +1.2 dB | none; subs have +5.7 to +9 dB spare | yes |
| Rear tops later (4-point) | about 4 dB less demand per top | already pre-wired in the plan | yes |
| Third 12-inch | +3.5 dB | — | **no**: 957 mm in 664 mm; a second row puts the stack at 2.25 m |
| One 15-inch instead | −2 to −3 dB (report 19) | — | **no**: frame taller than the 384 mm inside height |
| Lower hand-over to the horn | none: the limit is at the bottom of the band, and the ME464 stops at about 400 Hz | — | — |
| Baffle bevel or round-over, 50 mm or less | nil below 400 Hz (+0.7 dB, inside the error) | small | yes — as a look only |
| Mount the ME464 low in its box | 0.5 dB less crossover dip for close lying listeners | none | yes |

**If the owner wants the Altec look:** a bevelled surround 50 mm deep or less around each driver, outside the
319 mm frame so the drivers still lift out. It is cosmetic and should be described as cosmetic.

**If the owner wants the experiment anyway:** after the microphone is bought, a loose 100 mm MDF insert held with
four screws, one top, same position, same day, with and without, 80–600 Hz. Material under EUR 40. Adopt it only
if it shows 1.5 dB or more at 100–180 Hz and the 200–315 Hz peak equalises flat. I expect it will not.

## 10. Limits of this review

- I did not re-run the acoustic models of reports 38–40 (re-running would overwrite their recorded outputs). The
  cross-check is that reports 38 and 39 are independent codes and agree on axis within 0.7 dB.
- 15-inch frame size, hand-build hours and microphone price are my estimates.
- The crossover-dip figures use the reports' own ideal-filter formula; only the spacing was changed.
- The W8 box size, A7 reissue data, Funktion-One and JBL figures in report 38 were not re-read.
- The 2.83 V check covers the driver sensitivity only, not how reports 23, 28 and 32 used it.

## 11. Sources read today

- B&C 12NW100-8: https://www.bcspeakers.com/en/products/lf-driver/12-0/8/12nw100-8
- B&C ME464: https://www.bcspeakers.com/en/products/horn/1-4/0/ME464
- B&C DCX464 sheet (via search result): https://bcspeakers.com/en/print/coaxial_hf/1.4/8/DCX464
- Altec 828B drawing 3D438-03, redrawn by M. Kay: https://www.mfk-projects.com/Resources/Altec%20828B%20drawing.pdf
- Martin Audio W8 datasheet: https://martin-audio.com/downloads/datasheets/W8datasheet.pdf
- In-repo: README Addenda 4–6; reports 19, 23, 24, 25, 27, 31, 36, 37, 38–41; `scripts/followup6/*`.
