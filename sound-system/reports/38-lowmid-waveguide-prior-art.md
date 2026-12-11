# Report 38 — A "small waveguide" on each 12-inch, Altec Voice of the Theatre style: prior art and what such a horn does

Date: 2026-12-10. Author: Claude (Fable 5.2) agent, prior-art analyst of follow-up 6. Owner: shhhum.
Scripts and outputs: `scripts/followup6/priorart/` (`rules.py`, `rules_out.txt`, `rules_results.json`).

Tags: **[DS]** maker's datasheet or drawing. **[P]** published measurement or paper. **[F]** forum or blog statement, not verified.
**[C]** computed here. **[M]** textbook relation. **[E]** my estimate. **Nothing has been measured by us.**

Words used:
- *Front horn*: a flared duct in front of a cone. The cone sits at the small end (throat); the sound leaves at the big end (mouth).
- *Loading*: the horn makes the air push back harder on the cone, so the same cone movement radiates more sound.
- *Pattern control*: the horn walls decide how wide the sound spreads.
- *Flush*: the driver mounted on a flat front panel, as in the present design.
- *On-axis gain*: extra level straight in front. *Power gain*: extra sound summed over all directions. The difference is beam narrowing.

## 1. Verdict

**The idea does not pay at this size. The Altec horn works because it is big; what fits in a 0.70 × 0.42 m face is not a small Altec, it is a resonant front chamber.**

1. **The Altec 828 horn is a horn for about 200–800 Hz, not for 100–400 Hz.** Its mouth is 0.72 × 0.52 m for *one* 15-inch cone, 0.36 m deep [DS]. Below about 150–200 Hz the cabinet works as an ordinary vented box [F, C]. Altec crossed it at 500, 800 or 900 Hz [DS].
2. **We have less mouth for two cones than Altec used for one.** Ours: 0.26–0.27 m² for two 12-inch cones (2.5 × the cone area). Altec: 0.375 m² for one 15-inch (4.4 × the cone area, 5.9 × the throat). Our band is also one octave lower.
3. **No pattern control below about 400 Hz.** A 0.68 m mouth holds 90° only above about 400 Hz [M, C]. Keele's measured horn with a 0.61 m mouth was about 160° wide at 300 Hz and about 100° at 400 Hz [P]. Below 315 Hz nothing changes. At 400 Hz the best case is 109° → 99° [C].
4. **Sensitivity: a bump, not broadband gain.** A horn 0.10–0.30 m deep adds one resonance peak between 200 and 300 Hz: on-axis +2.7 dB (0.10 m deep) to +8.1 dB (0.30 m deep). These are upper bounds from a 1-D model [C]. At 100 Hz it adds +0.6 to +2.6 dB.
5. **At the 400 Hz hand-over, where the 12-inch pair is short of headroom, the horn adds no sound power.** Power gain at 400 Hz is −1.0 to +0.6 dB for every depth tried (0.05–0.30 m). The on-axis +1.0 to +2.5 dB at 400 Hz is beam narrowing only [C].
6. **Cone travel is hardly changed**: at most −1.6 dB at the resonance, +0.3 to +0.5 dB at 400 Hz [C].
7. **Two horns side by side or one shared mouth: the same thing** below about 500 Hz (within 0.2 dB) [C].
8. **The one shape that fits and has Altec proportions is worse.** One 12-inch at the throat of the full-width mouth (area ratio 5.1) is 4 dB quieter per volt at 100 Hz than the present flush pair, equal at 200–250 Hz and 1–2 dB quieter at 400 Hz [C].
9. **Prior art agrees.** Every working cone horn found for this band is much larger than our face (Section 4). The Altec itself has a known peak near 200 Hz [P] — the same resonance our model shows.

This confirms report 27 section 7 and report 31 item 4 ("no waveguide") with independent code and adds the historical evidence. It does not overturn anything.

**What is left of the idea [E]:** a shallow flare or bevel (50–100 mm) is harmless and gives +1 to +2.7 dB on-axis around 250–315 Hz at most. It can be kept as a look. It is not a way to buy headroom.

## 2. Numbers

### 2.1 Altec 828 against what fits our box

| | Altec 828 (A7, later A5), one 15-inch | Ours, one horn per 12-inch | Ours, one shared mouth | Source |
|---|---|---|---|---|
| Mouth, W × H | 0.724 × 0.518 m (28½ × 20⅜ in) | 0.33 × 0.40 m each | 0.68 × 0.40 m | [DS] / constraint |
| Mouth area | 0.375 m² | 0.132 m² each, 0.264 m² total | 0.272 m² | [C] |
| Mouth area ÷ cone area | 4.4 (5.9 ÷ throat) | 2.5 | 2.6 | [C] |
| Depth | 0.36 m | 0.10–0.30 m | 0.10–0.30 m | [DS, C] / constraint |
| Throat | about 640 cm², an 8 in wide slot; cone area ÷ throat = 1.34 | cone area (531 cm²) | 2 × cone area | [DS, C] |
| Wall angle, horizontal / vertical | about 72° / 14° (sides curved, floor sloped 14°, top flat) | 13° / 26° at 0.30 m; 39° / 70° at 0.10 m | 16° / 26° at 0.30 m | [C] |
| Mouth "one wavelength round" frequency | 158 Hz | 266 Hz alone; 186 Hz as a pair | 186 Hz | [M, C] |
| Flare cut-off of the equivalent exponential horn | 134 Hz | 83 Hz (0.30 m) to 249 Hz (0.10 m) | 86 Hz | [M, C] |
| Quarter-wavelength depth frequency | 238 Hz | 286 Hz (0.30 m), 429 Hz (0.20 m), 858 Hz (0.10 m) | 286 Hz | [M, C] |
| Holds 90° horizontally above (Keele) | 384 Hz | 842 Hz alone | 408 Hz | [M, C] |
| Extra path, cone to mouth | 1.05 ms | 0.29–0.87 ms | 0.87 ms | [C] |
| Air volume inside the horn | 71 L | 9–27 L each | 55 L | [C] |

Reading: the wall angles show the problem in one line. With two 12-inch cones filling 0.60 m of a 0.68 m face, the "horn" walls are almost parallel (13–16°). It is a short pipe, not a flare. Altec got a real flare by squeezing the throat to 8 inches and opening to 28½ inches.

### 2.2 What each rule asks for at our band [M, C]

| To work from | Mouth area (speaker against one wall) | Mouth width for 90° / 60° | Depth at least |
|---|---|---|---|
| 100 Hz | 0.94 m² | 2.8 m / 4.2 m | 0.86 m |
| 200 Hz | 0.23 m² | 1.4 m / 2.1 m | 0.43 m |
| 400 Hz | 0.06 m² | 0.69 m / 1.04 m | 0.21 m |
| **We have** | **0.26–0.27 m² for both cones** | **0.68 m** | **0.10–0.30 m** |

- The 828 scaled down to a 0.33 m wide mouth is a ×0.46 copy: a horn for a 6.8-inch cone, with its working band moved up ×2.2 to about 440–1750 Hz [C]. That is the class of the Martin Audio 6.5-inch mid horn (Section 4), and that band already belongs to the ME464.
- The 828 scaled *up* to do for 100–400 Hz what it does for 200–800 Hz would be ×2: about 1.45 × 1.04 m mouth, 0.72 m deep [C].

### 2.3 Modelled gain over the same drivers flush (1-D model, 12NW100 pair, 110 L / 52 Hz box) [C]

On-axis, dB per volt. Upper bounds (see Section 6).

| Shape | 100 Hz | 160 | 200 | 250 | 315 | 400 | 500 | First peak | Power gain at 400 Hz | Cone travel at peak / at 400 Hz |
|---|---|---|---|---|---|---|---|---|---|---|
| Flare 0.05 m | +0.2 | +0.6 | +0.8 | +1.1 | +1.2 | +1.0 | +0.4 | +1.2 dB, 313 Hz | −1.0 | 0 / +0.4 |
| Flare 0.10 m | +0.6 | +1.3 | +1.9 | +2.5 | +2.7 | +2.1 | +1.2 | +2.7 dB, 305 Hz | +0.1 | −0.1 / +0.3 |
| Flare 0.15 m | +1.0 | +2.3 | +3.2 | +4.1 | +4.0 | +2.5 | +1.6 | +4.2 dB, 277 Hz | +0.6 | −0.5 / +0.4 |
| Flare 0.20 m | +1.4 | +3.5 | +4.8 | +5.6 | +4.4 | +2.2 | +1.8 | +5.6 dB, 248 Hz | +0.3 | −0.7 / +0.5 |
| Flare 0.30 m (two horns) | +2.6 | +6.5 | +8.1 | +6.0 | +2.9 | +1.6 | +2.8 | +8.1 dB, 200 Hz | −0.3 | −1.6 / +0.4 |
| Flare 0.30 m (shared mouth) | +2.6 | +6.5 | +8.0 | +6.0 | +2.9 | +1.7 | +2.9 | +8.0 dB, 200 Hz | −0.2 | −1.5 / +0.4 |
| 0.30 m, throat squeezed ÷1.34 (Altec-style) | +2.4 | +5.9 | +7.7 | +6.7 | +4.0 | +2.8 | +4.0 | +7.8 dB, 211 Hz | +0.8 | −1.7 / +0.2 |
| *Not buildable here:* 828-size horn on the pair | +3.4 | +7.7 | +7.5 | +4.8 | +3.1 | +3.9 | +4.7 | +8.1 dB, 178 Hz | +0.7 | −1.1 / +0.2 |
| One 12-inch in the full-width horn, vs the flush **pair** | −4.0 | −0.7 | +1.5 | +1.7 | −0.6 | −1.9 | −0.5 | — | −3.9 | −0.6 / +0.2 |

- Spread across 100–400 Hz that the DSP would have to flatten: 2 dB (0.10 m), 3 dB (0.15 m), 4 dB (0.20 m), 6.5 dB (0.30 m).
- Cutting the box from 110 L to 90 L to make room changes these 100–800 Hz figures by less than 0.1 dB. The cost of lost volume is below 100 Hz and is not in this report's scope.

### 2.4 Horizontal −6 dB beamwidth [C]

| Frequency | Plain pair of 12-inch (present design) | Best possible 0.68 m mouth | One 0.33 m mouth alone |
|---|---|---|---|
| 200–250 Hz | all round | all round | all round |
| 315 Hz | all round | 150° | all round |
| 400 Hz | 109° | 99° | all round |
| 500 Hz | 82° | 75° | all round |

The pair of cones side by side is already a 0.60 m wide source. A mouth 0.68 m wide can only be 13 % wider.

## 3. The Altec Voice of the Theatre family: what it is

### Geometry and models

- **828 cabinet** (A7; A5 from the 1970s; successor of the 825). Outside 30 × 42 × 24 in (762 × 1067 × 610 mm). Upper part: a straight front horn, mouth 28½ × 20⅜ in, about 14 in (0.36 m) deep. Side walls are ¼ in plywood bent to a 31 in radius. The floor of the horn slopes 14°. The top is flat. The woofer sits on an 18 × 17 in baffle behind a 13¼ in round hole cut down to about 8 in wide [DS: Altec drawing 3D438-03 of 1972, redrawn by M. Kay 2004; throat width is my reading of the drawing, ±½ in]. Lower part: the vent of a bass-reflex box, about 7¾ × 23 in [F], tuned near 55 Hz [F].
- **A7** (1954/1966 on): one 15-inch (416, 803 or 515) in the 825/828, with an 811 horn crossed at 800 Hz (A7, A7-8) or a 511 horn crossed at 500 Hz (A7-500) [F, source 6]. The 2003–2019 reissue: 515-8G, 511B horn (90° × 40°), 902-8T driver, 900 Hz crossover; rated 97 dB at 1 W / 1 m, −3 dB at 54 Hz, 35 Hz to 22 kHz within ±10 dB, 30 × 24 × 54 in, 170 lb [DS].
- **A5**: one 15-inch 515 with a 288 driver on a multicell horn, 500 Hz [F].
- **A4**: the 210 cabinet, two 15-inch behind a short straight horn with wing panels and a large rear box; about 9 × 7 × 4 ft with its HF horn, 800 lb. **A2**: two 210s, about 10 × 9 × 4 ft, 1300 lb [F, source 6].
- The reason for the *short straight* horn in 1945: the earlier Shearer system used a folded bass horn, so the woofer sound arrived late. The Voice of the Theatre horn is short and direct so that woofer and compression driver sit in about the same plane; a trade magazine says the design "allowed the high- and low-frequency drivers to be mounted on the same plane" (Halliday, LSI 2017) [P, source 5].

### Where the horn adds output, and how much

- **No measured horn-versus-flush curve for an 828 was found.** What was found:
  - Altec owners put the horn's cut-off at about 150 Hz; one builder reports no horn effect left at 100 Hz and the lift starting above 200 Hz; one estimates about 5 dB of gain in the mid band and none in the low bass [F, search summaries of diyAudio posts; the pages themselves could not be opened].
  - A measured A7 cabinet with a 416-8B (outdoors, half space): a peak near 200 Hz, otherwise ±4 dB below 500 Hz, bass to about 60 Hz. The author blames the peak on the horn/driver combination [P, source 4].
- **Hindcast with this report's model [C]:** the 828 geometry gives +3 dB at 100 Hz, a peak of +9 dB at 191–203 Hz, a dip to +4.5 dB at 315 Hz, then +5.5 to +7 dB from 400 to 800 Hz. So: the peak sits where the measurement found it (200 Hz), and the mid-band figure (5–7 dB, upper bound) is in line with the owner's estimate of about 5 dB. Stiff-source model only; no trustworthy 416/515 parameters were retrieved.
- Why the 828 keeps 5–7 dB above 400 Hz and our shapes do not: above the first resonance the on-axis gain tends to the mouth-to-cone area ratio (as beam narrowing). 828: 4.4 × with a 1.34 squeeze. Ours: 2.5 ×, which is +4 dB at most, reached only near 800 Hz [C].

### Coverage

- The 828's own bass horn is not a pattern-control horn below about 400 Hz (0.72 m mouth) [M, C]. Its vertical wall angle is 14°.
- Rated system coverage 90° × 40° is the 511B's, from about 1 kHz. The 511B measured roughly 90° from 1 to 6 kHz, poor control below 1 kHz, beaming above 8 kHz [P, source 4].

### Known faults

| Fault | Evidence | Relevance to us |
|---|---|---|
| Peak near 200 Hz ("honk", lower-mid tip-up) | Measured [P, source 4]; owners' reports [F]; our model [C] | **Direct.** Our shapes put the same kind of peak at 200–300 Hz, inside our band. |
| Response ripple; maker's own tolerance ±10 dB | [DS, source 3] | Direct: 2–6.5 dB of ripple to equalise. |
| Thin horn panels and the cast HF horn ring | the 511B rang for a long time when tapped; owners add fibreglass, braces, damping [P, F: sources 4, 7] | A built-in flare needs stiff, damped walls. |
| Path-length offset between woofer and HF horn | The design aimed at "same plane"; result depends on where the HF horn is placed. The reissue ships with the horn inside the vent and tells the owner to move it on top [DS, source 3]. One owner delays the woofer by 0.5 ms on a related Altec [F]. | A 0.30 m horn adds 0.87 ms to the 12-inch path. The ME464's driver sits about 0.46 m behind its mouth, so a horn would bring the two closer. The DSP delay already does this for free. |
| The 1970s "time-alignment" fixes | **Not sourced in this pass.** From memory [E]: E. Long's Time-Align and the UREI 811/813 monitors (mid-1970s) corrected the offset with crossover delay; Altec's later Mantaray versions changed the HF horn. Treat as unverified. | None: we use DSP. |
| Sensitivity quoted at 4 ft, not 1 m, in the 1970s (+1.7 dB) | [F] | Old Altec figures cannot be compared directly. |

## 4. Modern horn-loaded cone sections

| System | Cone section | Band | Rated sensitivity | Coverage | Box size | Source |
|---|---|---|---|---|---|---|
| Martin Audio W8 | 2 × 12-inch on a horn with moulded waveguide | 80–750 Hz | 106 dB (1 W, half space) | 55° × 30° | 556 × 1066 × 780 mm, 90 kg | [DS, 8] |
| Martin Audio W8 / W8C | 6.5-inch cone, toroidal phase plug and horn | 750 Hz–3.5 kHz | 108 dB | 55° | same family | [DS, 8] |
| Martin Audio W8CS | 15-inch, folded horn plus port | 45–200 Hz | 105 dB; maker claims about 5 dB more than a direct radiator | — | 556 × 799 × 780 mm | [DS, 9] |
| Funktion-One Evo 7EH | 10-inch (loading not stated on the page) | 200 Hz–4 kHz | 112 dB at 4.9 V, 1 m | 40° × 20° | not given; 41 kg | [DS, 10] |
| JBL PD6212 | horn-loaded 12-inch two-way | crossed at 850 Hz | 109 dB (1 W, 1 m) | 40° × 30° to 90° × 50° | 991 × 673 × 897 mm | [DS, 11] |
| Keele's test horn (EV, 1975) | radial horn, 0.61 × 0.20 m mouth, 0.51 m long | — | — | measured H: about 160° at 300 Hz, 100° at 400 Hz, 63° at 630 Hz, 42° at 1.25 kHz (read from Fig. 6, ±10°) | — | [P, 1] |

Reading [E]:
- Horn-loaded 12-inch low-mids exist and gain roughly 4–6 dB over a plain pair (106 dB against about 100–102 dB for two flush PA 12-inch at 1 W). They do it in boxes 0.8–0.9 m deep with the horn using the whole front, and they give up the octave below 100–120 Hz or cross to subs there.
- The very high figures (109–112 dB) belong to narrow patterns (40° × 20–30°). Much of that is beam narrowing, which we do not want: this room needs 80–90° (README, Addendum 6).
- Not found, so not used: dimensions and gain of JBL 4560, Turbosound TMS-3, Void, Danley and hobby mid-bass horns; any measured gain curve of a horn shorter than 0.3 m on a 10–15-inch cone.

## 5. Rule set

For a horn with mouth W × H, area S = W·H, depth D, throat area St, on a cone of area Sd. c = 343 m/s.

**(a) Sensitivity**

1. **Mouth size [M].** A horn loads fully only above the frequency where the mouth circumference is about one wavelength: f ≈ c / (2π·√(S/π)). Keele's computer study found the best match at "ka" 0.93–1 for a horn against a wall; smaller mouths reflect the wave back and the horn then behaves as a resonant tube (Keele 1973) [P, 2]. A second boundary next to the mouth halves the area needed [P, 2].
2. **Flare [M].** An exponential horn passes sound only above fc = m·c / 4π, with m = ln(S/St) / D [P, 2]. A straight-sided (conical) horn has no sharp cut-off but is weak for the first two octaves: Keele shows it roughly 3–18 dB below the exponential between one and five times cut-off [P, 1, Fig. 13].
3. **Depth [M, rule of thumb].** Below about c / (4·D) the horn is shorter than a quarter wavelength and the cone does not "see" it. Around that frequency it gives one resonance peak.
4. **Ceiling [C].** Well above the first resonance the on-axis gain tends to 10·log(S/Sd) (+ 20·log(Sd/St) if the throat is squeezed), and most of it is beam narrowing, not extra power.
5. **Cone drivers [E].** A heavy PA cone is close to a fixed-velocity source, so the horn changes cone travel little (≤ 1.7 dB here). The gain is in sound per volt, not in excursion headroom.

**(b) Directivity**

6. **Keele's relation [P, 1, eq. 1].** A mouth of width X holds a coverage angle θ down to f = K / (θ·X), K = 25,000 m·deg·Hz (the paper also gives 10⁶ in·deg·Hz = 25,400). Below that frequency the beam roughly doubles in width per octave until the horn is omnidirectional.
7. **Just above that frequency the beam narrows** ("midrange narrowing") before settling [P, 1]. Keele's 60° test horn fell to 42° at 1.25 kHz.
8. **The walls must actually flare.** Wall angle = 2·atan((W − throat width) / 2D). If the cone nearly fills the mouth, the angle is small and the device is a pipe.
9. **Two mouths side by side act as one** of the combined width while they are less than about half a wavelength apart centre to centre (0.33 m → up to about 500 Hz) [M, C].

## 6. Scaling to our box: what the prior art predicts for 100–400 Hz

Constraint: per driver at most 0.33 × 0.40 m, or one shared 0.68 × 0.40 m; depth 0.10–0.30 m.

| Question | Prediction | Confidence |
|---|---|---|
| Does it control the pattern in 100–400 Hz? | No. All round below 315 Hz; 109° → 99° at 400 Hz at best. | High: rule 6, Keele's measured horn, own calculation, report 27 agree. |
| Does it raise sensitivity at 100 Hz? | +0.6 dB (0.10 m) to +2.6 dB (0.30 m). | Medium. |
| At 160–250 Hz? | A resonance: up to +2.5 dB (0.10 m), +5.6 dB (0.20 m), +8 dB (0.30 m). Real size probably about half to all of this. | Medium-low on size, medium on frequency (±15 %). |
| At 315–400 Hz, where headroom is short? | On-axis +1.0 to +2.7 dB at 400 Hz (up to +4.4 dB at 315 Hz); sound power at 400 Hz −1.0 to +0.8 dB. | Medium. |
| Does it lower cone travel? | No (within ±1.7 dB). | Medium. |
| One horn each, or one shared? | No difference below about 500 Hz. | High within the 1-D model. |
| What does it cost? | 2–6.5 dB of ripple to equalise; a resonance that rings in the band; 18–55 L of the roughly 64 L spare in the box envelope (report 31); nowhere on the 0.42 m face for the vent (Altec put it under the horn in a 1.07 m tall box); 0.3–0.9 ms more delay (harmless with DSP); more box depth or less box. | — |

Mechanism in one sentence: two 12-inch cones already cover 39 % of the largest mouth that fits, so the largest mouth that fits is only 2.5 times the cone area and less than a quarter wavelength deep over most of the band — too small to transform anything, large enough to resonate.

## 7. Method

1. Web search and page fetches for the Altec family, modern horn-loaded cone sections and the two Keele papers. The Keele papers and the Altec drawing and manual were read as page images.
2. `rules.py`, numpy only:
   - Part 0, controls (below).
   - Part 1, the textbook relations of Section 5 applied to the Altec 828 and to our shapes.
   - Part 2, a 1-D model. The horn is cut into 150 thin slices; each is a short tube of the local area; the mouth ends in the radiation load of a flat piston in a large wall. Output: volume flow at the mouth ÷ volume flow at the cone, compared with the same cone flush. For a flat mouth this ratio is the on-axis level change at any frequency. Two versions: (a) cone velocity fixed; (b) the 12NW100 pair with its mass, motor, voice-coil inductance and the 110 L / 52 Hz box. Driver data: Fs 42 Hz, Qts 0.20, Vas 44 L, Sd 531 cm², Mms 119 g, Re 5.1 Ω, Le 1.9 mH [DS via the catalogue used in report 19]; Bl 29.1 T·m derived [C]; Qms 7 assumed [E].
   - Straight walls are modelled as linear growth of √area. Two side-by-side horns are modelled as one horn of the total area (exact in 1-D for in-phase drivers).
3. One variable at a time: depth ladder (0.05–0.30 m) at fixed mouth; then mouth (two horns vs shared) at 0.30 m; then throat squeeze at 0.30 m; then box volume at 0.30 m; then the unbuildable 828-size mouth; then one driver instead of two.

## 8. Control check

Run before any new result. Recorded number → number from `rules.py`.

| Control | Recorded | This script |
|---|---|---|
| Keele limit of the ME464, H / V (report 20) | 0.62 / 0.90 kHz | 621 / 900 Hz |
| 0.70 m mouth holds 90° / 70° above (report 27; uses K = 25,400) | 403 / 518 Hz | 403 / 518 Hz (397 / 510 with K = 25,000) |
| Beamwidth of the 12-inch pair at 400 / 500 / 630 / 800 / 1000 Hz (reports 36, 37) | 109 / 82 / 62 / 48 / 38° | 109 / 82 / 62 / 48 / 38° |
| Ideal 0.70 m mouth at 315 / 400 / 500 / 800 Hz (report 27) | 140 / 95 / 73 / 43° | 140 / 95 / 72 / 43° |
| Report 27 "flare 300 mm" at 100 / 160 / 200 / 250 / 315 / 400 / 500 Hz | +2.9 / +8.3 / +10.8 / +5.8 / +1.4 / −0.2 / +1.2 dB; peak +11.0 dB at 194 Hz | identical to 0.1 dB; peak +11.0 dB at 193 Hz |
| Report 27 "recess 150 mm" peak | +6.1 dB at 240 Hz | +6.1 dB at 240 Hz |
| Textbook: exponential horn with matched end, throat resistance at 1.5 / 2 / 4 × cut-off | 0.745 / 0.866 / 0.968 | 0.745 / 0.866 / 0.968 |

Notes:
- All controls reproduce. Reports 20 and 27 use slightly different Keele constants (25,000 and 25,400); both are in Keele's paper; the difference is 1.6 %.
- My first version of the last control failed (1.54 against 0.745). Cause: I ended the horn in a huge flat piston, which reflects — exactly the effect Keele's 1973 paper describes. With a matched end the chain is exact. The pipeline was wrong, not the physics.
- External check, weaker: the 828 hindcast puts the peak at 191–203 Hz; the one published measurement shows a peak near 200 Hz.
- No withdrawn number of report 36 is used.

## 9. Limits and uncertainty

- **Nothing is measured.** The gain figures are 1-D model outputs. Report 31 (qualifier 9) already ruled that this kind of model gives upper bounds for shapes wider than deep. Expect real peaks at 50–100 % of the dB values [E] and within ±15 % in frequency [E].
- The model has no directivity, no cross modes, no wall losses and no panel vibration. A 0.68 m wide shared mouth has a side-to-side mode near 500 Hz [C]; with a centre divider each cell's is near 520 Hz. Both are above the crossover but inside its slope.
- "Power gain" assumes the mouth and the flush cone both radiate as flat pistons in a large wall. The real face is 0.70 × 0.42 m on a stack in a corner. The comparison between shapes is firmer than the absolute values.
- The Altec hindcast uses a fixed-velocity cone. The throat width (8 in) is read from a redrawn drawing; ±½ in moves the gain above 400 Hz by about ±0.5 dB [E]. Cone area of the Altec 15-inch (855 cm²) is a typical value [E].
- The Altec gain figures (about 5 dB; 150 Hz; nothing at 100 Hz) are forum statements seen only through search summaries. One hobby measurement with non-original parts is the only measured Altec data.
- The modern-system comparison uses makers' sensitivities measured in different ways (1 W, 2.83 V, 4.9 V into 24 Ω; pink noise; half space). Treat differences under 3 dB as nothing.
- Bl and Rms of the 12NW100 are derived, not read from B&C's sheet. They affect the coupled results by a few tenths of a dB at the peak.
- Not answered here: bass lost below 100 Hz if the horn takes box volume; where the vent would go; distortion; the level the 12-inch pair is actually asked for per band (which decides whether a 200–300 Hz bump has any value).

**What would change the answer:** a face about twice as large (for example a 0.70 × 0.85 m low-mid box with one horn over both cones, 0.45 m deep), or accepting one 15-inch per top with a full-face horn *and* 4-point layout. Neither fits the 2.00 m stack.

## 10. Sources

1. D. B. Keele Jr., "What's So Sacred About Exponential Horns?", AES preprint 1038, 1975. https://audioroundtable.com/misc/Keele_Horn_Design_AES_1038.pdf (AES record: https://aes2.org/publications/elibrary-page/?id=2394)
2. D. B. Keele Jr., "Optimum Horn Mouth Size", AES preprint 933, 1973. https://audioroundtable.com/misc/Optimum_Horn_Mouth_Size.pdf (AES record: https://aes2.org/publications/elibrary-page/?id=1693)
3. Altec Lansing, "A7 The Voice of the Theatre Limited Edition — Owner's Manual" (030519). https://www.derekspratt.com/PDFs/Personal/Audio/Altec%20Voice%20of%20the%20Theatre%20Manual.pdf
4. P. Spencer, "Altec A7 Voice of the Theatre horns measured", Red Spade Audio, 2013. https://redspade-audio.blogspot.com/2013/07/altec-a7-voice-of-theatre-horns-measured.html
5. R. Halliday, "Classic gear: Altec-Lansing's Voice of the Theatre loudspeakers", Light & Sound International, Feb 2017. https://www.theatrecrafts.com/archive/documents/lsi_2017feb_classicgear_voice.pdf
6. "Yet Another Altec Page" (model list, sizes, crossover frequencies). https://www.ominous-valve.com/altec.html
7. "Gary Fischer's A5 'Voice of the Theatre' restoration, part 2: the bass horn cabinets". https://jeffsplace.positive-feedback.com/gary-fischers-a5-voice-of-the-theatre-restoration-part-2-the-bass-horn-cabinets/
8. Martin Audio W8 datasheet. https://martin-audio.com/downloads/datasheets/W8datasheet.pdf
9. Martin Audio W8CS datasheet. https://martin-audio.com/downloads/datasheets/W8CSdatasheet.pdf
10. Funktion-One Evo 7EH product page. https://funktion-one.com/product/evo-7eh1
11. JBL PD6212 product pages. https://jblpro.com/en/products/pd6212-43 and https://jblpro.com/en/products/pd6212-95
12. Altec 828B L.F. horn kit, drawing 3D438-03 (17 Mar 1972), redrawn by M. Kay, 2004. https://www.mfk-projects.com/Resources/Altec%20828B%20drawing.pdf
13. Forum statements on the 825/828 (cut-off, gain, vent, tuning), seen as search summaries only: https://www.diyaudio.com/community/threads/what-is-the-cut-off-frequency-for-the-altec-a7-and-a4-horns.26251 ; https://www.diyaudio.com/community/threads/altec-a7-416-verses-515-plots.282128/page-5 ; https://www.diyaudio.com/community/threads/altec-lansing.91372/page-4 ; https://www.hostboard.com/forums/f700/16917-828%20cabinet%20port%20dimension.html
14. TNT-Audio, "DIY Altec A7 'Voice of the Theater' clone" (A5/A6/A7 share the 828). https://tnt-audio.com/casse/altec_a7_clones_e.html
15. M. Gander and J. Eargle, "Direct radiators versus horn loading", Proc. IOA 18 (8), 1996 — located but the file returned "not found"; not used. https://www.ioa.org.uk/system/files/proceedings/m_gander_j_eargle_direct_radiators_versus_horn_loading_design_principles_and_historical_perspective_in_sou.pdf

Earlier reports relied on: 19 (driver data), 20 (Keele screen), 27 section 7 and 31 item 9 (flare and recess model and its qualifier), 36/37 (pair beamwidth; withdrawn numbers not used).
