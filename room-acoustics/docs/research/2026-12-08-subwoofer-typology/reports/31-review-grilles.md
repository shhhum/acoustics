# Report 31 — Adversarial review of Report 27 (grilles, gratings, "waveguides")

Date: 2026-12-09. Author: review specialist (Claude). Nothing here is measured.
Labels: **[S]** computed (`scripts/followup4/grille/review/review_checks.py`, output `review_checks_output.txt`, numbers `review_checks.json`), **[D]** source fetched today, **[E]** estimate.
Problem tags: **[ERROR]** wrong number or claim, **[UNSUPPORTED]**, **[QUALIFIER MISSING]**.

## Verdict

**The recommendation stands, with corrections.** The three main decisions survive every check:
grating over the sub cone and the low-mid drivers is harmless; nothing dense across the sub port; no deep recess or flare.
Six things in Report 27 are wrong or overstated and must be fixed before the owner reads it. The most visible: NNNN's coaxial top **does** have a grille over its horn, and the "+2 to +3 dB bump near 350 Hz" from a thin grille on the low-mid box is a bookkeeping error, not a grille effect.

## What I re-ran

| Check | Result |
|---|---|
| `grille_models.py` and `hex_small_for_horn.py` re-run in a scratch copy | Output, `results.json` and `chart_data.json` are byte-identical to the saved files. The specialist's files were not touched. |
| Sub-box control (own independent code) | 124.6 / 128.7 / 128.5 / 127.4 dB at 30 / 35 / 40 / 50 Hz, port 17.1 m/s [S]. README: 123.6 / 128.6 / 128.3 / 126.6 dB, 16.6–17.3 m/s. Reproduces within 1.0 dB (worst at 30 Hz). Same as the specialist's control. |
| Datasheets | 21SW152-4: Fs 32 Hz, Re 3.3 Ω, Bl 32.5, Mms 460 g, Qms 7, Sd 1680 cm², Xmax 15, Xvar 16 mm, flange + gasket 16 mm, "Ventilated voice coil gap", no damage limit listed [D](https://bcspeakers.com/en/products/lf_driver/21/4/21SW152-4). 12NW100: Sd 531 cm², Xmax 9, Xvar 10 mm [D](https://bcspeakers.com/en/products/lf_driver/12/8/12NW100). All as used. |
| NNNN pages and renders | Trent 25: 800 mm wide, transmission line, 18" [D](https://nnnn.no/trent-25/). Devor 30: 800 mm wide, horn-loaded 2 × 12" [D](https://nnnn.no/devor-30/). Gage 125: 412 mm wide, 8" + 1" coaxial [D](https://nnnn.no/gage-125/). Renders viewed: see error 1. |

## Numbers I reproduced independently [S]

| Claim in Report 27 | My figure | Status |
|---|---|---|
| Hex 38 mm cells / 12 mm webs = 58 % open | (38/50)² = 57.8 %. A ±1 pixel reading error gives 54–62 %. | Confirmed |
| Loss of that sheet below 400 Hz under 0.1 dB | 0.005–0.007 dB at 400 Hz (own lumped formula) | Confirmed |
| Loss at 4 kHz 0.33 dB | 0.46–0.62 dB lumped, depending on end-correction convention | Confirmed within 0.3 dB |
| Port grille 58 % at 90 V: −1.1 / −1.5 / −1.7 / −0.6 dB at 28 / 30 / 34 / 40 Hz, 23 m/s in holes, cone 8.2 → 9.9 mm | −1.08 / −1.46 / −1.71 / −0.57 dB, 23.1 m/s, 8.2 → 9.9 mm | Confirmed (see qualifier 8 for the spread) |
| Port grille at 30 V: 0.4–0.7 dB | −0.41 / −0.58 / −0.69 dB | Confirmed |
| Cone air speed 3.8 m/s at 40 Hz / 15 mm; 5.4 / 6.5 / 15.1 m/s through 70 / 58 / 25 % | 3.77; 5.4 / 6.5 / 15.1 m/s; spread factor 2.75 | Confirmed |
| Cavity resonance 402 Hz for 25 % deep bars on 100 mm gap; NNNN hex stays above 1 kHz | 402 Hz; 3.3 kHz at 30 mm gap, 1.05 kHz at 300 mm | Confirmed |
| 0.70 m mouth: 95° at 400 Hz, 140° at 315 Hz; Keele 403 Hz; 2.8 m mouth for 90° at 100 Hz | 95°, 140°, 403 Hz, 2.82 m | Confirmed |
| 150 mm recess: +6.1 dB at 240 Hz | +6.1 dB (own 1-D duct) | Confirmed as a model output; see qualifier 9 |
| First resonance of a 1.5 mm steel sheet over the sub front: 11 Hz | 11.1 Hz | Confirmed |

## Errors and gaps

### 1. [ERROR] "NNNN's Gage 125 top has no grille over the horn"

- The specialist measured the render whose file name ends in `_ng` ("no grille"): `Gage125_front_flat_ng2`.
- The standard product renders (`Gage125_front_pair.png`, `Gage125_3-4_mix2-1.png`) show a **full-face perforated sheet with small hexagonal holes over the whole front, horn included**.
- My pixel reading [E, ±15 %]: pitch about 14 mm, holes 10–11 mm, webs 3–4 mm, 51–62 % open, with thinner webs over the driver centre.
- **Corrected:** NNNN cover their coaxial horn with a fine hex sheet. This is almost exactly the "scaled-down hex" the report recommends (12 mm cells, 3 mm webs). It supports the covered option. It removes the support for "leave the mouth open, as NNNN do".

### 2. [ERROR] Low-mid table: thin-grille "bump" of +1.8 to +4.1 dB near 350 Hz

- The report says grille cases are "compared with the same frame without the grille". The code does not do that for the low-mid cases: `summarize("LM1 …")` to `("LM8 …")` are called without `ref=`. The variables `FR12` and `FR12b` are defined and never used. The sub cases (`SB1`–`SB5`) do pass the reference.
- So the low-mid figures include the cone cavity, the radiation load and the 30 mm frame artefact. None of that is the grille.
- Re-referenced with the specialist's own functions [S]:

| Front on the low-mid box, 30 mm gap | Report 27 | Correct (vs same frame, no grille) |
|---|---|---|
| Hex sheet 3 mm, 58 % | +0.3 to +1.9 dB | **0.0 to +0.2 dB** |
| Perforated steel 51 % | +0.3 to +1.8 dB | 0.0 to +0.1 dB |
| Hex in 18 mm ply | +0.4 to +2.7 dB | +0.1 to +0.9 dB |
| FRP grating 38 mm | +0.6 to +3.5 dB | +0.3 to +1.7 dB |
| Slats 50 %, 40 mm deep | +0.6 to +4.1 dB | +0.3 to +2.4 dB |
| Dense slats 25 % | +0.6 to +6.6 dB | +0.3 to +5.0 dB |
| Dense slats 25 %, 100 mm gap | −0.4 to +10.2 dB | −2.8 to +5.9 dB |
| Slats 10 %, 100 mm gap | −7.0 to +14.0 dB | −9.4 to +10.8 dB |

- **Corrected:** a thin 58 % sheet on the low-mid box changes the response by 0.2 dB or less. No EQ is needed for it. Thick ply honeycomb: under 1 dB. FRP grating or 50 % slats: about 2 dB. The "harmful" rows stay harmful.
- Knock-on: §9 ("expect a broad lift of up to 2 dB … or 3 dB") and §12 item 1 ("a broad bump near 350 Hz on the low-mid") are wrong for the recommended front. The "cost" class in §7 should read +1 dB (ply) and about +2 dB (FRP, slats).

### 3. [ERROR] "Fixings every 200 / 150 mm push the first resonance to 145 / 258 Hz (1.5 mm steel), 290 / 515 Hz (3 mm)"

- These figures treat each 200 mm square between screws as held along all four edges. Screws hold points, not lines.
- A sheet on a grid of point fixings has lower modes. Frequency factor 9.87 (bending between rows of screws) or 7.12 (square held at its corners) instead of 19.74 [S, plate theory].

| Sheet, 58 % open | Report 27 (200 / 150 mm) | Correct for point fixings (200 / 150 mm) |
|---|---|---|
| Steel 1.5 mm | 145 / 258 Hz | 52–72 / 93–129 Hz |
| Steel 3 mm or aluminium 3 mm | 290 / 515 Hz | 105–145 / 186–258 Hz |
| Birch ply 12 mm | 835 / 1485 Hz | 300–420 / 535–740 Hz |
| Birch ply 18 mm | 1250 / 2230 Hz | 450–625 / 800–1115 Hz |

- **Corrected:** screws every 150–200 mm do **not** take thin steel out of the bass band. 1.5 mm steel stays resonant at 50–130 Hz. Only ply (12 mm or more), or metal folded or welded onto a stiff frame, gets clear. The advice (ply first; metal only on a continuous gasket with close fixings) is right, but the reason is damping by the gasket, not a shifted resonance. The chart rule "short spans push it above 400 Hz" is wrong for metal.

### 4. [ERROR] Report contradicts itself on the minimum open area

- Headline: NNNN's 58 % pattern is safe. §8 and `chart_data.json`: "minimum 60 % over the cone" and "60 %" for the horn. The pattern recommended fails the rule printed two pages later.
- Nothing in the model changes between 58 % and 60 % (0.01 dB). **Corrected rule:** about 55 % or more. The render reading is itself 54–62 %.

### 5. [ERROR] "One or two round 12 mm bars set inside the port" contradicts §4

- §4 says a 12 mm bar in 17 m/s air whistles near 280 Hz and "sounds like fluttering". §9 then recommends exactly that bar, inside the port, where the air is just as fast.
- By the report's own table a 93 % open obstruction costs 0.1–0.2 dB. So the level cost is nil; the noise risk is the open question.
- **Corrected:** if the port needs a guard, say so as a trade-off, and test it (see practical point A).

### 6. [QUALIFIER MISSING] "They do not put it over mouths that move a lot of air"

- True for the Trent 25: the render shows the transmission-line mouth open, with a shelf brace.
- Not true for the Devor 30: the report's own table lists a coarse honeycomb across its horn mouth. That mouth is large, so air speed is low. **Corrected:** NNNN keep small, fast mouths open and put coarse, very open (about 68 %) grating over large, slow ones.

### 7. [QUALIFIER MISSING] Treble loss of large cells over the horn is probably understated

- Above about 7 kHz the report uses 10·log(open area) = 2.4 dB. That is the total energy getting through. On the horn's own axis the part that keeps its direction falls by up to 20·log(open area) = 4.8 dB; the rest is sprayed sideways [S, geometric limit].
- **Corrected:** NNNN-size 38 mm cells over the horn cost 1 dB at 8 kHz rising to roughly 2.4–4.8 dB at 16 kHz. This strengthens "do not use big cells there".
- For the small hex, prefer the 12 mm cell. The 19 mm cell on a 24 mm pitch starts to scatter at 14.3 kHz on axis and about 9 kHz at the 35° edge of the horn; the 12 mm cell stays clean past 14 kHz at the edge [S].
- In `chart_data.json` the curves above "valid to" are a straight blend toward 2.4 dB. The dip of the 18 mm ply curve (1.30 dB at 4 kHz, 0.86 dB at 8 kHz) and of the FRP curve (0.09 dB at 4 kHz) are model artefacts and should not be drawn as real.

### 8. [QUALIFIER MISSING] Port-grille loss "1.1–1.7 dB" has a spread, and the extra cone travel is harmless

- Loss coefficient ±30 % [E]: 0.8–1.3 dB to 1.3–2.1 dB. Tighter box (leak Q 15 instead of 7): up to −2.4 dB at 34 Hz. If the open port's own exit loss is counted: 0.9–1.4 dB [S].
- **Corrected:** "about 1 to 2.5 dB at 28–34 Hz at full power, 0.4–0.7 dB at moderate level". The differences are larger than the model spread; the conclusion holds.
- "Cone travels 20 % further at 34 Hz" is true (8.2 → 9.9 mm) but it stays far below the 15 mm limit [D]. It is not a safety point. Drop it from the headline or say so.

### 9. [QUALIFIER MISSING] Recess and flare figures are upper bounds, and the volume loss is not certain

- "+6 to +11 dB" comes from the same 1-D duct model the report calls untrustworthy for a 30 mm frame. A 150 mm recess 620 mm wide has depth ÷ width 0.24. It is not a duct; the model's end correction (0.22 m) is longer than the recess. Direction right, size uncertain.
- "Takes 13–63 L from the 110 L box" assumes no spare room. The low-mid box envelope (0.70 × 0.72 × 0.42 m, README) holds about 174 L inside [S] against 110 L net. A 60 mm recess (13 L) may cost no bass volume at all. Deeper ones (32–63 L) still do. For the sub (408 L gross for 300 L net) there is no spare room and the claim holds.
- **Corrected:** a shallow frame or bevel up to about 60 mm is a look with little or no acoustic cost (broad lift of 2 dB at most, likely less). Deeper than 100 mm: avoid.

### 10. [QUALIFIER MISSING] Clearance: 50 mm from the baffle face is thin if the driver is front-mounted

- The 21SW152's flange and gasket stand 16 mm proud of the baffle [D]. Reach of the surround from the baffle face = 16 + about 10 (roll [E]) + 16 to 30 (travel) = 42–56 mm [S].
- **Corrected:** 50 mm clear measured from the driver's **flange face** (about 65 mm from the baffle), or rebate the driver. Same logic for the 12NW100: 30 mm from the flange face.

### 11. [UNSUPPORTED] Smaller items

- "Dark foam behind every cell" on the Trent: the render shows dark behind the holes. Foam is a guess. NNNN publish nothing on it.
- Wind-noise thresholds (5 and 10 m/s), the Idelchik loss formula, the Fok end correction and the Keele rule carry no source link. They are standard, but label them [E] with a named reference.
- "Sub band not reached by any case": `chart_data.json` contains deep bars at 5 % open on a 300 mm gap at 107 Hz, inside the sub band. Not a realistic front, but the text and chart disagree.
- "Run the pattern only on the baffle around the horn": the horn mouth is 575 × 505 mm in a 700 × 580 mm front. That leaves strips 62 mm and 37 mm wide. One 50 mm cell does not fit. The option is empty; the real choice is open mouth or fine sheet.

## Practical points Report 27 misses

- **A. An open 604 × 177 mm slot at floor level in a room where people lie on the floor.** Hands, feet, bottles and cables fit in it. "Leave it fully open" needs a deliberate decision. Option: a guard of 5–6 mm round rods at 50–60 mm spacing, about 90 % open, set back inside the mouth. Level cost 0.1–0.2 dB [S]. Noise unknown; at ambient-session level port air is under 2 m/s [E] so it is silent there, and at club level it is likely masked. Test it on the prototype (their test 3).
- **B. Footprint.** A grille on 50 mm stand-offs plus its own thickness adds 65–85 mm to the sub's 717 mm depth. The owner is saving floor space. Either accept it or recess the sub baffle by that amount inside the same outer box (the sub has no spare volume, so this costs about 30–35 L unless the box grows). The low-mid box has spare volume and can take its 30 mm inside the envelope.
- **C. Plywood honeycomb at floor height.** 12 mm webs in 12 mm ply are short-grained and will break if kicked. On the sub use 18 mm ply with webs of 15 mm or more, or 3 mm steel on a frame. Stiffness of a 58 % open ply panel is likely about half the report's estimate (first resonance 30–40 % lower) [E].
- **D. Buying the horn sheet.** Stock hexagonal perforated steel usually has thinner webs and 65–80 % open area. That is better acoustically. A 3–5 mm web version is a laser-cut job. Either works.
- **E. Safe at 125 dB?** Yes on forces: 22 Pa (4 N) on a tight 58 % grille [S, confirmed]. The risk is a loose panel buzzing, not breaking. No change.

## Chart JSON against the report text

Curves and tables match the script output exactly (byte-identical re-run). Mismatches are in the wording and in what the data means:

| Item in `chart_data.json` | Problem |
|---|---|
| Rule "Open area: 60 % or more" (sub, horn) | Contradicts the 58 % NNNN pattern called safe. Use "about 55 % or more". |
| Rule "Fixing … first resonance at 10–70 Hz; short spans push it above 400 Hz" | Report table says 11–96 Hz. "Above 400 Hz" is false for metal even in the report (145–258 Hz), and lower still with point fixings (error 3). |
| Rule "Bar depth, sub: bars 12 mm or thicker" | Not in the report. |
| Cavity series "deep bars, 5 % open": 107 Hz at 300 mm gap | Report says the sub band is not reached. |
| Insertion-loss curves above `model_valid_to_hz` | Blend to 2.4 dB; on-axis loss may be up to 4.8 dB; dips in the ply and FRP curves are artefacts (qualifier 7). |
| `results.json` → `lowmid_front_cases` LM1–LM8 | Wrong reference (error 2). Do not chart these. Use the corrected table above. |
| Horn row in the report's NNNN table (not in the chart) | Gage 125 "no grille" is wrong (error 1). |

## Final recommendation, as it should be stated

1. **Sub cone and low-mid drivers: a NNNN-style grating is fine.** Flat panel of hexagonal cells, about 55–70 % open. Loss below 400 Hz is under 0.1 dB. A thin sheet changes the low-mid response by 0.2 dB or less; 18 mm ply honeycomb by under 1 dB. No EQ needed. [S]
2. **Sub port: nothing dense across it.** A 58 % grille there costs about 1–2.5 dB at 28–34 Hz at full power and adds wind noise (23 m/s in the holes). NNNN leave the Trent's mouth open too. If the open slot is a hazard at floor level, fit a very open rod guard (about 90 % open, 0.1–0.2 dB) and listen for noise on the prototype. [S/E]
3. **Horn: cover it with a fine hex sheet, or leave it open.** NNNN's own coaxial top uses a fine hex sheet (about 10 mm holes on a 14 mm pitch) over its horn. Use 10–12 mm cells, 3 mm webs, 1.5–2 mm steel, 60 % open or more: about 0.1 dB at 4 kHz, 0.4 dB at 16 kHz, ripple up to about 1 dB. Not 38 mm cells (1 dB at 8 kHz, 2.4–4.8 dB at 16 kHz, sound sprayed sideways), not plywood honeycomb, FRP grating or slats. [S/E]
4. **No "waveguide".** A 0.70 m mouth only controls a 90° pattern above about 400 Hz, which is where the horn takes over. A shallow frame or bevel up to about 60 mm is harmless as a look. A recess or flare deeper than about 100 mm adds a resonance near 200–250 Hz (several dB; the +6 to +11 dB figures are upper bounds) and, on the sub, takes box volume. [S]
5. **Build for silence, not for acoustics.** Rattle is the real risk. Use 18 mm ply on the sub, 12 mm ply or 3 mm steel on a stiff frame for the low-mid, all on a continuous soft gasket with fixings every 150 mm including mid-panel. Thin steel on screws alone stays resonant at 50–130 Hz however many screws are used. Keep 50 mm clear of the sub driver's flange face and 30 mm of the low-mid's. Allow 65–85 mm of extra depth for the sub grille. [S/E]
6. **Nothing is measured.** Measure the prototype with and without each front. Expect: no change on the sub or low-mid; a small tilt above 8 kHz on the horn; buzzes to chase with a sine sweep.

## Files

- `scripts/followup4/grille/review/review_checks.py` — independent checks. Output `review_checks_output.txt`, numbers `review_checks.json`.
- NNNN renders were viewed in a browser, not stored: `nnnn.no/wp-content/uploads/2023/07/Gage125_front_pair.png`, `…/Gage125_3-4_mix2-1.png`, `…/2023/09/Trent25_front_mix2.png`, `…/Trent25_3-4_mix.png`, `…/2023/07/Devor30_front_mix.png`.
