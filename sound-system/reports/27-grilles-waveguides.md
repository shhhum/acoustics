# Report 27 — Grilles, gratings and "waveguides" on the sub, the low-mid box and the horn

Date: 2026-12-09. Author: grille specialist (Claude). Nothing here is measured.
Labels: **[S]** computed by `scripts/followup4/grille/grille_models.py`, **[D]** datasheet / web source, **[E]** estimate or rule of thumb.

## The answer in five lines

1. **A grating like NNNN's is safe on the sub and the low-mid box.** Their fronts are flat panels with large hexagonal cut-outs, about 58–70 % open, with black foam behind [D/E]. At that open area the sound loss below 400 Hz is under 0.1 dB [S].
2. **Never put bars or mesh across the sub's port.** A 58 % open grille there costs 1.1–1.7 dB at 28–34 Hz at full power, adds wind noise (about 23 m/s in the holes) and lets the cone travel 20 % further at 34 Hz [S]. Leave the slot open.
3. **Over the horn, large cells and deep bars cost treble.** NNNN-size cells (38 mm, 12 mm webs) lose about 1 dB at 8 kHz and 2 dB at 16 kHz and scatter sound off-axis above 4–7 kHz [S/E]. Use the same pattern at one-third to one-half scale in thin steel (0.1 dB at 4 kHz, 0.4–0.75 dB at 16 kHz) [S], or leave the horn mouth open.
4. **A "waveguide" on these boxes cannot steer the sound.** A 0.70 m wide mouth only controls a 90° pattern above about 400 Hz; the low-mid band is 100–400 Hz and the sub is below 120 Hz [S]. A recess or flare instead adds a resonance (up to +6 to +11 dB near 200–250 Hz) and takes 13–63 L from a 110 L box [S]. Do not build one.
5. **The real risk is rattle, not sound loss.** A 0.7 m sheet of 1.5 mm steel has its first resonance at 11–22 Hz and dozens more below 400 Hz [S]. Fix every 150–200 mm on a soft gasket, or use 12–18 mm plywood.

## 1. What NNNN's fronts look like

Read from public product renders on nnnn.no; pixel measurements in `nnnn_image_measure_output.txt`. All dimensions are [E], ±10 %.

| Product | Front | Cell (across flats) | Web | Open area | Depth |
|---|---|---|---|---|---|
| Trent 25 sub (800 mm wide [D](https://nnnn.no/trent-25/)) | Flat panel of hexagonal holes over the driver, dark foam behind. The transmission-line mouth beside it is left fully open, with one thin brace. | 38 mm | 12 mm | 58 % | Thin sheet (countersunk screws); thickness not published |
| Devor 30 sub, centre plate ([D](https://nnnn.no/devor-30/)) | Hexagonal plate with fine honeycomb | 36 mm | 7 mm | 71 % | Thin |
| Devor 30, horn mouth | Coarse honeycomb, cell walls visible in depth | 64 mm | 13 mm | 68 % | Thick panel, about 15–20 mm |
| Gage 125 coaxial top ([D](https://nnnn.no/gage-125/)) | **No grille.** Open horn with a three-arm bracket | – | – | 100 % | – |

Two things to copy from them: the pattern is **more than half open**, and they **do not put it over mouths that move a lot of air or over the high-frequency horn**.

Not verified: sheet material and thickness, foam type, whether the Trent mouth has any mesh further inside.

## 2. How much sound a front takes away

Plane wave straight through the front, free air both sides [S]. Above the "valid to" frequency the cells are larger than the wavelength; there the figure is a geometric shadow estimate [E] and real fronts ripple by ±1–3 dB.

| Front | Open | Depth | 100 Hz | 400 Hz | 1 kHz | 4 kHz | 8 kHz | 16 kHz | Valid to |
|---|---|---|---|---|---|---|---|---|---|
| Perforated steel, 5 mm holes (standard pro grille) | 51 % | 1.5 mm | 0.01 | 0.02 | 0.03 | 0.11 | 0.28 | 0.80 | >20 kHz |
| NNNN-style hex sheet, 38 mm cells | 58 % | 3 mm | 0.01 | 0.02 | 0.04 | 0.33 | 1.2 | 2.4 | 6.9 kHz |
| Same hex pattern in plywood | 58 % | 18 mm | 0.01 | 0.05 | 0.23 | 1.3 | 0.9 | 2.4 | 6.9 kHz |
| FRP egg-crate grating 38 × 38 mm | 69 % | 38 mm | 0.01 | 0.07 | 0.30 | 0.09 | 0.19 | 1.4 | 9.0 kHz |
| Slats 20 mm bar / 20 mm gap | 50 % | 40 mm | 0.04 | 0.30 | 1.25 | 0.31 | 0.86 | 2.9 | 8.6 kHz |
| Dense slats 30 mm bar / 10 mm gap | 25 % | 40 mm | 0.18 | 1.55 | 4.9 | 1.7 | 4.4 | 6.1 | 8.6 kHz |
| Speaker cloth (30 Pa·s/m [E]) | – | – | 0.31 | 0.31 | 0.31 | 0.31 | 0.31 | 0.31 | – |

All values in dB of loss. Thin foam behind a grille adds about 0.5–1.5 dB above 8 kHz [E].

Reading it by band:

- **Sub (≤120 Hz):** every front with 50 % or more open area loses under 0.05 dB. Even the 25 % slats lose only 0.2 dB. Loss is not the issue here.
- **Low-mid (100–400 Hz):** under 0.1 dB for all fronts at 58 % or more. Slats at 50 % lose 0.3 dB at 400 Hz. Dense 25 % slats lose 1.5 dB at 400 Hz.
- **Horn (400 Hz–18 kHz):** only thin sheet with small holes stays under 1 dB. Deep bars act as short pipes. Their loss goes up and down with frequency (pipe resonance at 3.7–4.4 kHz for 40 mm depth) [S].

## 3. The trapped-air resonance behind a front

The air between baffle and front is a spring. The air in the holes is a mass. Together they resonate. Worst case: a sealed frame around the gap [S].

Resonance frequency in Hz:

| Front family | Open | 10 mm gap | 30 mm | 50 mm | 100 mm | 150 mm | 300 mm |
|---|---|---|---|---|---|---|---|
| Thin sheet 2 mm, 10 mm holes | 50 % | 7170 | 4140 | 3210 | 2270 | 1850 | 1310 |
| | 25 % | 4000 | 2310 | 1790 | 1270 | 1030 | 730 |
| | 10 % | 2120 | 1220 | 950 | 670 | 550 | **390** |
| | 5 % | 1390 | 800 | 620 | 440 | **360** | **250** |
| Deep bars 40 mm | 70 % | 2230 | 1290 | 1000 | 700 | 580 | 410 |
| | 50 % | 1830 | 1060 | 820 | 580 | 470 | **330** |
| | 25 % | 1270 | 730 | 570 | 400 | **330** | **230** |
| | 10 % | 820 | 470 | **370** | **260** | **210** | **150** |

Bold = inside the low-mid band (100–400 Hz).

- **Thin sheet, 50 % or more open:** the resonance stays above 1.3 kHz at any gap up to 300 mm. It cannot reach the low-mid or sub band.
- **Deep bars:** the resonance enters 100–400 Hz when the open area is 25 % or less and the gap is 100 mm or more, or at 10 % with any gap over 50 mm.
- **Sub band (≤120 Hz):** not reached by any case in the table. It would need under 5 % open area and a 300 mm gap.
- Rule [S]: trouble at or below 400 Hz when (open fraction) ÷ (gap × effective hole depth, in metres) is under 54.

### What it does to the low-mid box (2 × 12NW100) [S]

1-D model: cone as a stiff piston, air in front as a short duct, then the front, then radiation. Grille cases are compared with the same frame without the grille.

| Front on the low-mid box | Change inside 100–400 Hz | First resonance | Verdict |
|---|---|---|---|
| Hex sheet 3 mm, 58 %, 30 mm gap | +0.3 to +1.9 dB (broad) | +1.9 dB at 357 Hz | Harmless; one broad EQ cut |
| Perforated steel 51 %, 30 mm gap | +0.3 to +1.8 dB | +1.8 dB at 353 Hz | Harmless |
| Hex in 18 mm ply, 58 %, 30 mm gap | +0.4 to +2.7 dB | +2.7 dB at 361 Hz | Small cost |
| FRP grating 38 mm, 69 %, 30 mm gap | +0.6 to +3.5 dB | +3.5 dB at 339 Hz | Small cost |
| Slats 50 %, 40 mm deep, 30 mm gap | +0.6 to +4.1 dB | +4.1 dB at 369 Hz | Cost; needs EQ |
| Dense slats 25 %, 30 mm gap | +0.6 to +6.6 dB | +6.7 dB at 419 Hz | Coloured |
| Dense slats 25 %, 100 mm gap | −0.4 to +10.2 dB | +10.2 dB at 243 Hz, then −4 dB at 500 Hz | Harmful |
| "Almost solid" slats 10 %, 100 mm gap | −7.0 to +14.0 dB | +14 dB at 194 Hz, −7 dB at 400 Hz | Harmful (it is a band-pass box) |

The 1-D model overstates the effect of a wide, shallow gap: the bare 30 mm frame alone already shows +0.2 to +0.8 dB in it. Treat the first four rows as upper bounds.

### What it does to the sub (21SW152) [S]

| Front on the sub | Change inside 25–120 Hz | Verdict |
|---|---|---|
| Hex sheet 58 %, 50 mm gap | 0.0 to +0.05 dB | Harmless |
| FRP grating 69 %, 50 mm gap | 0.0 to +0.5 dB | Harmless |
| Slats 50 %, 50 mm gap | 0.0 to +0.5 dB | Harmless |
| Dense slats 25 %, 50 mm gap | 0.0 to +0.7 dB | Harmless to the response; see air speed below |
| "Almost solid" 10 %, 100 mm gap | +0.1 to +3.0 dB, +7.5 dB peak at 180 Hz | Harmful |

## 4. Air speed, wind noise and compression

### In front of the 21" cone [S]

Cone speed = 2π × frequency × travel. Through a grille it speeds up by 1 ÷ open area.

| Case | Cone speed | Holes, 70 % open | 58 % | 50 % | 25 % |
|---|---|---|---|---|---|
| 30 Hz, 15 mm (Xmax [D]) | 2.8 m/s | 4.0 | 4.9 | 5.7 | 11.3 |
| 40 Hz, 15 mm | 3.8 m/s | 5.4 | 6.5 | 7.5 | 15.1 |
| 50 Hz, 15 mm | 4.7 m/s | 6.7 | 8.1 | 9.4 | 18.8 |
| 50 Hz, 11.5 mm (what 90 V actually gives [S]) | 3.6 m/s | 5.2 | 6.2 | 7.2 | 14.5 |

These are for a grille tight against the cone. With the grille 50 mm off the baffle and spanning the whole front, the air spreads and speeds drop by up to 2.7× [S].

- Threshold [E]: sharp-edged holes start to hiss or "chuff" at about 10 m/s peak. Under 5 m/s is silent. So 58 % open or more is safe; 25 % is not.
- **Compression of the cone's output is negligible** [S]: −0.01 dB at 58 % open, −0.14 to −0.23 dB at 25 %, −0.9 to −1.5 dB at 10 %. The motor is far stronger than the grille's drag.

### Across the port mouth [S]

Control first: my box model gives 17.1 m/s port peak at 32 Hz and 124.6 / 128.7 / 128.5 / 127.4 dB at 30 / 35 / 40 / 50 Hz. The README has 16.6–17.3 m/s and 123.6 / 128.6 / 128.3 / 126.6 dB. It reproduces within 1 dB.

Then a grille over the 604 × 177 mm slot, at 90 V:

| Grille open area over the port | Speed in the holes | Level change 28 / 30 / 34 / 40 Hz | Cone travel at 34 Hz |
|---|---|---|---|
| none | 17 m/s (port itself) | 0 | 8.2 mm |
| 90 % | 17.4 m/s | −0.1 / −0.1 / −0.2 / 0.0 dB | 8.4 mm |
| 80 % | 19.0 m/s | −0.3 / −0.4 / −0.5 / −0.1 | 8.7 mm |
| 70 % | 20.8 m/s | −0.5 / −0.8 / −0.9 / −0.3 | 9.1 mm |
| 58 % (NNNN-style) | 23.1 m/s | −1.1 / −1.5 / −1.7 / −0.6 | 9.9 mm |
| 50 % | 24.6 m/s | −1.6 / −2.2 / −2.5 / −0.9 | 10.5 mm |
| 25 % | 28.7 m/s | −4.6 / −5.8 / −6.6 / −3.9 | 13.4 mm |

- The port is where the sub makes its bass around 28–40 Hz. Any restriction there turns bass into heat and noise.
- At moderate level (30 V, −9.5 dB) the 58 % grille still costs 0.4–0.7 dB and runs 8.6 m/s in the holes [S].
- A bar in fast air also whistles. Tone ≈ 0.2 × speed ÷ bar thickness: a 12 mm bar in 17 m/s air sits near 280 Hz [S]. It comes and goes with each bass cycle and sounds like fluttering.
- NNNN leave the Trent's mouth open. Do the same.

## 5. Bar depth, shadowing and reflections at the horn

### Deep cells shadow the edges of the horn's coverage [S, geometric]

Sound leaves the ME464 at up to ±35° horizontally and ±27.5° vertically. Deep cells block the slanted rays once the wavelength is shorter than the opening.

| Front | Depth ÷ opening | Applies above | Loss at 15° | at 27.5° | at 35° |
|---|---|---|---|---|---|
| Hex sheet 3 mm, 38 mm cells | 0.08 | 9 kHz | 0.1 dB | 0.2 | 0.2 |
| Hex in 18 mm ply | 0.47 | 9 kHz | 0.6 | 1.2 | 1.8 |
| FRP grating 38 mm deep | 1.1 | 10 kHz | 1.5 | 3.8 | 6.6 |
| Slats 20 mm gap, 40 mm deep | 2.0 | 17 kHz | 3.3 | blocked | blocked |

Rule [S]: depth under 0.3 × opening keeps the edge loss under 1 dB.

### Reflection back into the horn [S, with an [E] assumption]

Bars send part of the wave back down the horn. It returns from the throat and adds ripple, spaced about 373 Hz apart (horn 0.46 m long). Ripple size assumes the throat reflects half of it [E]; treat as an upper bound.

| Front across the horn mouth | Reflected at 4 kHz | at 8 kHz | Ripple peak-to-peak 4 / 8 kHz | Off-axis scatter starts (on axis / 45°) |
|---|---|---|---|---|
| Perforated steel 5 mm holes | 11 % | 21 % | 1.0 / 1.8 dB | >20 kHz |
| Hex 12 mm cells, 3 mm webs, 1.5 mm steel | 8 % | 15 % | 0.7 / 1.3 dB | 22.9 / 13.4 kHz |
| Hex 19 mm cells, 5 mm webs, 2 mm steel | 12 % | 22 % | 1.0 / 1.9 dB | 14.3 / 8.4 kHz |
| NNNN-size hex 38 mm cells, 3 mm | 25 % | 44 % | 2.2 / 3.9 dB | 6.9 / 4.0 kHz |
| Hex in 18 mm ply | 50 % | – | 4.5 dB at 4 kHz | 6.9 / 4.0 kHz |
| Slats 50 %, 40 mm deep | 49 % at 1 kHz, 60 % at 2 kHz | – | 4.3–5.4 dB at 1–2 kHz | 8.6 / 5.0 kHz |

Loss through the two small-hex options [S]: 0.06–0.10 dB at 4 kHz, 0.15–0.27 dB at 8 kHz, 0.41–0.75 dB at 16 kHz.

## 6. Rattle, clearance, cooling

### Panel resonances [S]

Simply supported plate, 58 % open. Stiffness knock-down for the holes is an estimate [E].

| Grille material | Weight | First resonance, sub front 0.70 × 0.75 m | Low-mid 0.70 × 0.42 m | Horn 0.70 × 0.58 m | Resonances below 400 Hz (sub front) | First resonance with fixings every 200 mm / 150 mm |
|---|---|---|---|---|---|---|
| Steel 1.5 mm | 4.9 kg/m² | 11 Hz | 22 Hz | 15 Hz | 49 | 145 / 258 Hz |
| Steel 3 mm | 9.9 kg/m² | 22 Hz | 45 Hz | 29 Hz | 23 | 290 / 515 Hz |
| Aluminium 3 mm | 3.4 kg/m² | 23 Hz | 46 Hz | 30 Hz | 23 | 295 / 525 Hz |
| Birch ply 12 mm | 3.4 kg/m² | 64 Hz | 129 Hz | 84 Hz | 6 | 835 / 1485 Hz |
| Birch ply 18 mm | 5.1 kg/m² | 96 Hz | 193 Hz | 126 Hz | 4 | 1250 / 2230 Hz |

- A thin metal sheet held only at its edges will ring right in the bass band. It needs fixings in the middle of the panel too, not just the rim.
- The air does not push the grille hard: 22 Pa (4 N) across a tight 58 % grille at full sub travel; 262 Pa (44 N) at 25 % [S]. The cabinet walls shake it far more. So the cure is mechanical: gasket and close fixings.
- At 125 dB in the room the sound pressure is 36 Pa; at the baffle about 200 Pa [S]. It acts on both faces of an open grille, so the net force is small.

### Clearance for cone travel

| Driver | Xmax / Xvar [D] | Surround above flange [E] | Overshoot allowance [E] | Minimum gap, baffle face to back of grille |
|---|---|---|---|---|
| 21SW152-4 ([D](https://bcspeakers.com/en/products/lf_driver/21/4/21SW152-4)) | 15 / 16 mm | 15 mm | 30 mm peak | **50 mm** |
| 12NW100 ([D](https://bcspeakers.com/en/products/lf_driver/12/8/12NW100)) | 9 / 10 mm | 10 mm | 18 mm peak | **30 mm** |

Foam backing must sit on the grille, not within this gap. B&C does not publish a damage limit for either driver on the product page; the allowances are mine.

### Cooling

- Both woofers cool their voice coils through the magnet at the back, inside the box [D: "ventilated voice coil gap"]. A front grille does not change that [E].
- The port is the box's only air exchange. Blocking or foaming it traps heat. One more reason to leave it open.
- The compression driver cools through its rear cover. A mouth grille has no effect [E].

## 7. "Waveguide" on the 12" pair or the 21"

### It cannot steer these wavelengths [S]

−6 dB beamwidth of the best possible 0.70 m wide mouth, against the plain pair of 12" side by side:

| Frequency | Wavelength | Mouth ÷ wavelength | Ideal 0.70 m mouth | Plain two 12" on a flat baffle |
|---|---|---|---|---|
| 60 Hz | 5.7 m | 0.12 | all round | all round |
| 100 Hz | 3.4 m | 0.20 | all round | all round |
| 200 Hz | 1.7 m | 0.41 | all round | all round |
| 315 Hz | 1.1 m | 0.64 | 140° | all round |
| 400 Hz | 0.86 m | 0.82 | 95° | 112° |
| 500 Hz | 0.69 m | 1.0 | 73° | 83° |
| 800 Hz | 0.43 m | 1.6 | 43° | 49° |

- Rule of thumb (Keele) [E]: a 0.70 m mouth holds 90° only above 403 Hz, 70° only above 518 Hz. To hold 90° down to 100 Hz the mouth must be 2.8 m wide; down to 40 Hz, 7.1 m.
- Below 315 Hz nothing that fits the box changes the pattern. At 400 Hz the best case narrows 112° to 95°. That is the whole benefit.
- For the sub the room corner already is the waveguide.

### What a recess, flare or front chamber does instead [S]

Compared with the driver flush in a flat baffle.

| Shape in front of the two 12" | 100 Hz | 200 Hz | 250 Hz | 315 Hz | 400 Hz | 500 Hz | Box volume lost (of 110 L) | Verdict |
|---|---|---|---|---|---|---|---|---|
| Recess 60 mm, open (picture frame) | +0.4 | +1.5 | +2.0 | +2.1 | +1.3 | −0.1 | 13 L | Cosmetic with a cost |
| Shallow flare 100 mm | +0.6 | +2.2 | +3.1 | +3.4 | +2.3 | +0.9 | ~21 L | Cosmetic with a cost |
| Recess 150 mm, open | +1.3 | +5.2 | +6.1 | +3.3 | −0.5 | −2.4 | 32 L | Harmful |
| Recess 150 mm, mouth half closed | +2.2 | +10.2 | +5.7 | −1.0 | −5.8 | −8.4 | 32 L | Harmful |
| Recess 150 mm, mouth 25 % | +3.2 | +9.8 | +0.6 | −5.6 | −10.2 | −13.1 | 32 L | Harmful |
| Flare 300 mm deep | +2.9 | +10.8 | +5.8 | +1.4 | −0.2 | +1.2 | 63 L | Harmful |

- These are resonances, not free gain. The peak rings, and above it the level falls away right where the box must meet the horn at 400 Hz.
- A front chamber 0.62 m wide also has its own side-to-side resonances at 277 Hz and 553 Hz [S].
- The stack footprint is fixed, so every litre of recess comes out of the box. Losing 32 L of 110 L raises the tuning and costs low-end output.
- On the sub: a 150 mm recess changes the band by +0.1 to +2.3 dB and takes 69 L of 300 L. A 300 mm flare gives +0.2 to +4.5 dB with a +7.3 dB peak at 171 Hz and takes 139 L [S]. Not worth it.

### Three classes

| Class | What |
|---|---|
| **Cosmetic and harmless** | Thin perforated or hex sheet, 58 % or more open, on 30–50 mm spacers, over the sub cone and the low-mid drivers. Thin cloth. Rounded-over cabinet edges. A 20–30 mm lip or shadow gap around the baffle. |
| **Cosmetic with a cost** | Thick ply honeycomb or FRP grating over the low-mid (+2.7 to +3.5 dB bump near 350 Hz, needs EQ). 50 % slats (+4 dB). Hex sheet with 38 mm cells over the horn (1–2 dB of treble, ripple, off-axis scatter). Foam over the horn (0.5–1.5 dB). Recess up to 60 mm. |
| **Harmful** | Anything across the port. Open area under 25–30 %. Deep bars or FRP grating across the horn. Recess or flare deeper than about 100 mm. Any front with a narrowed mouth. Thin metal sheet fixed only at the rim. |

## 8. Design rules

| Item | Sub | Low-mid | Horn |
|---|---|---|---|
| Minimum open area | 60 % over the cone | 50 % (58 % or more preferred) | 60 %, thin sheet |
| Maximum depth of bars or sheet | Any, if 60 % open; edges rounded | 40 mm | 3 mm, and under 0.3 × the opening |
| Cell or slat pitch | Any | Any | 25 mm or less |
| Gap, baffle face to grille | 50 mm or more | 30 mm or more | 5–10 mm off the mouth flange |
| Port | **No bars, no mesh, no foam** | Open, or 80 % open at least | – |
| Fixing | Screws every 150–200 mm, including mid-panel posts, on continuous 3 mm EPDM foam | Same | Same |
| Backing | None, or 5–10 mm open-cell foam on the grille; never over the port | Thin foam or cloth | Thin acoustic cloth only |
| Waveguide / flare | No | No | Already has one |

## 9. If you want this look, do it like this

**Sub (0.70 × 0.98 m front).**
- Hex or honeycomb panel over the cone area only. Cells 35–65 mm, webs 8–13 mm, 60 % open or more.
- Best material: 12–18 mm birch ply, CNC cut, edges rounded 3 mm, painted. Or 3 mm steel or aluminium with mid-panel standoffs.
- Stand it 50 mm off the baffle on a frame. Vent the frame sides if you can.
- Stop the panel above the slot port. Leave the port fully open, as NNNN do on the Trent. If fingers must be kept out, one or two round 12 mm bars set at least 100 mm inside the mouth, nothing more.
- Continuous EPDM gasket, screws every 150–200 mm, no magnets alone.

**Low-mid box (0.70 × 0.42 m front).**
- Same pattern, same family. Thin steel (2–3 mm) or 12 mm ply, 58 % open or more, 30 mm off the baffle.
- Expect a broad lift of up to 2 dB (thin sheet) or 3 dB (thick ply) around 350 Hz. One EQ band fixes it.
- Keep the box's port mouth(s) clear of webs, or cut the pattern away in front of them.
- No recess beyond the 30 mm grille frame. No flare.

**Horn box (0.70 × 0.58 m front, ME464 mouth 575 × 505 mm).**
- First choice: leave the horn mouth open and run the pattern only on the baffle around it. This is what NNNN do on the Gage.
- If it must be covered: the same hex pattern at reduced scale. Cells 12–19 mm, webs 3–5 mm, 1.5–2 mm steel, 63 % open. Cost about 0.1 dB at 4 kHz and 0.4–0.75 dB at 16 kHz, ripple up to 1–2 dB.
- Mount it 5–10 mm off the mouth flange on a gasket. Thin black acoustic cloth behind it if the driver should not be seen. No foam.
- Do not use 38 mm cells, plywood honeycomb, FRP grating or slats here.

## 10. Negative results

- **Grille drag does not compress the cone's output.** I expected a few tenths of a dB; it is 0.01 dB at 58 % open. The concern on the cone side is noise only, and only under about 30 % open.
- **The cavity resonance cannot reach the sub band** with any realistic front. The worry is confined to 100–400 Hz and to fronts under 25 % open with deep gaps.
- **Insertion loss is not the deciding factor below 400 Hz.** Every front at 50 % open or more is under 0.3 dB there.
- **Waveguide on the low-mid:** no pattern control below 315 Hz for any shape that fits; at most 112° → 95° at 400 Hz.
- **The 1-D front-chamber model is not trustworthy for shallow, wide gaps.** It gives +0.8 dB for a bare 30 mm frame, which is probably an artefact. I report the thin-grille bumps as upper bounds.
- **00 Simulator not used.** The front-chamber questions were answered with my own duct model. An independent check of the 150 mm recess case in the simulator has not been done.
- **NNNN panel thickness, material and foam could not be verified** from their site. Sizes are read from renders.

## 11. Caveats

- Nothing is measured. All acoustics are 1-D plane-wave or lumped models. Above the "valid to" frequency of each front the loss figures are estimates.
- The turbulence thresholds (5 and 10 m/s) and the grille pressure-loss coefficients are handbook values for steady flow through sharp-edged plates [E]. Real oscillating flow may differ by ±30 %.
- The port-grille result assumes box leakage Q of 7 [E] and reproduces the earlier sub figures within 1 dB, not exactly.
- Horn ripple assumes half the reflected wave returns from the throat [E]. The real figure is unknown and probably lower.
- Panel resonances assume simple edge support and an estimated stiffness loss from the holes. Real frequencies can be 30–50 % off. The conclusion (thin sheet needs close fixings) does not depend on that.
- Surround height and overshoot allowances are estimates. Check the 50 mm and 30 mm gaps against the real drivers.

## 12. What to measure on the prototype

1. **With and without each front**, same microphone position, same level: on axis at 1 m, and at 30° and 45° for the horn. Look for change above 0.5 dB. Expect: none on the sub; a broad bump near 350 Hz on the low-mid; a tilt and ripple above 4 kHz on the horn.
2. **Sine sweep 20–400 Hz at full level** with the fronts on. Listen and record for buzzes. Press a hand on the panel; if the buzz stops, add a fixing there.
3. **Port noise**: 28, 32 and 36 Hz sine at 90 V, with and without anything near the port mouth. Listen at 1 m to the side.
4. **Cone clearance**: 25–30 Hz sine, raise the level until the cone reaches full travel. Check the gap by eye with a strobe or a feeler.
5. **Impedance sweep of the sub with and without the front.** If the two impedance peaks move or shrink, the front is loading the port or the cone.
6. **Horn polar check at 8, 12 and 16 kHz**, with and without the grille, at 0°, 20° and 35°.

## Files

- `scripts/followup4/grille/grille_models.py` — all models. Output in `grille_models_output.txt`, numbers in `results.json`.
- `scripts/followup4/grille/hex_small_for_horn.py` — scaled-down hex for the horn; output `.txt` and `.json`.
- `scripts/followup4/grille/nnnn_image_measure.py` and `_output.txt` — pixel measurements of the NNNN renders.
- `scripts/followup4/grille/chart_data.json` — chart data (insertion loss curves, cavity resonance vs gap, rules table).
