# Corner-plinth vented sub: cabinet design report

**Workspace:** "Sound room subs - corner plinth vented", https://simulator.00aud.io/app/workspaces/cmxeffuuz000ljp06aifd1m8b. It is a draft and expires in 7 days unless kept. Final revision is 20.
**Run IDs:**
- cmxefg7xs000xjp06mlraiqyg: rev 2, format test
- cmxefihxr001hjp06arntp9p1: rev 16, nine 1x boxes plus the sealed box
- cmxefijm5001jjp06nqf8qlf2: rev 16, 2x boxes
- cmxefokvk0021jp06fqpl4mt5: rev 20, final variants

**Drive check:** drive is 90 Vrms per driver. I confirmed this from current × |Z| ÷ the HPF gain. The simulator also adds 0.1 Ω of lead resistance. Excursion and port speed are peak values. The table uses a 24 Hz BW4 HPF, half-space at 1 m, slot width 0.60 m (0.80 m for 2x).

## 1–2. Simulated results at 90 Vrms

| Box | Slot A m² / L m / pipe res. Hz | F3/F10 | SPL 25/30/35/40/50/60/80 | x mm at the same frequencies | GD ms 30/40/60 |
|---|---|---|---|---|---|
| 250/29 | .079/.89/192 | 30.4/24.7 | 118.7/124.9/125.4/125.1/124.9/125.2/126.0 | 11.6/5.8/10.8/11.8/10.6/9.0/6.6 | 43/15/5.9 |
| 250/32 | .090/.80/214 | 30.7/26.1 | 115.7/124.4/127.0/126.6/125.9/125.8/126.3 | 14.6/7.8/7.9/10.9/10.4/9.0/6.6 | 45/19/6.2 |
| 250/34 | .094/.72/238 | 31.6/27.1 | 113.9/123.0/127.6/127.8/126.6/126.3/126.5 | 15.4/11.2/5.7/9.8/10.3/8.9/6.6 | 40/22/6.4 |
| 300/29 | .090/.82/210 | 28.6/24.4 | 119.3/125.9/125.9/125.3/125.0/125.2/126.0 | 12.4/6.5/11.5/12.1/10.7/9.0/6.6 | 46/15/5.8 |
| 300/32 | .098/.70/246 | 29.8/25.9 | 116.0/125.3/127.9/127.0/125.9/125.8/126.3 | 15.0/8.7/8.7/11.3/10.6/9.0/6.6 | 48/18/6.0 |
| 300/34 | .107/.65/264 | 31.0/26.9 | 114.0/123.6/128.6/128.3/126.6/126.2/126.5 | 15.6/12.1/6.4/10.4/10.5/9.0/6.6 | 41/22/6.2 |
| 350/29 | .098/.74/232 | 27.8/24.3 | 119.7/126.7/126.3/125.4/125.0/125.2/125.9 | 13.0/7.1/12.0/12.4/10.7/9.0/6.6 | 49/15/5.7 |
| 350/32 | .111/.65/264 | 29.4/25.8 | 116.2/126.0/128.5/127.2/125.9/125.8/126.2 | 15.3/9.4/9.3/11.7/10.6/9.0/6.6 | 50/18/5.9 |
| 350/34 | .115/.57/302 | 30.6/26.8 | 114.1/124.1/129.4/128.6/126.7/126.2/126.4 | 15.8/12.7/6.9/10.8/10.5/9.0/6.6 | 42/22/6.1 |
| 350 sealed | – | –/34.1 | 112.4/116.1/118.1/119.5/121.5/122.9/124.7 | 14.7/15.6/14.6/13.2/10.8/9.0/6.5 | 20/11/5.3 |
| 2x 700/29 | .197/.63/271 | 27.8/24.2 | 125.7/132.6/132.2/131.4/131.0/131.2/131.9 | 12.9/7.0/11.9/12.4/10.7/9.0/6.5 | 48/15/5.8 |
| 2x 700/32 | .218/.52/328 | 29.3/25.7 | 122.2/131.9/134.4/133.2/131.9/131.8/132.2 | 15.2/9.3/9.2/11.6/10.6/9.0/6.5 | 50/18/6.0 |
| 2x 600/32 | .197/.59/290 | 29.8/25.8 | 122.0/131.2/133.7/132.9/131.9/131.8/132.2 | 14.9/8.5/8.6/11.3/10.5/9.0/6.5 | 48/18/6.1 |
| 2x 600/34 | .210/.53/326 | 30.9/26.9 | 120.0/129.5/134.5/134.2/132.6/132.2/132.4 | 15.6/11.9/6.3/10.3/10.4/8.9/6.5 | 41/22/6.3 |

- **Port speed:** every port peaks at 16.6–17.3 m/s just below its Fb.
- **Port area:** the simulator needed about 18 % less area than my lumped pre-sizing.
- **Minimum impedance:** 3.45 Ω for 1x and 1.78 Ω for 2x, both at 195 Hz. Between 25 and 100 Hz it stays at or above 5.0 Ω (1x) and 2.6 Ω (2x).

**What the numbers show**
- **Tuning (open question 1):** Fb 34 Hz gives +3 dB at 35–40 Hz over Fb 29 Hz and loses 2.6 dB at 30 Hz and 5.6 dB at 25 Hz.
- **Room context (computed):** the first-pass modal model, rerun with the real source position and 2.84 m height, gives corner room gain G = +11/+13/+10/+2/−1/−1.7/−0.1 dB at 25/28/30/35/40/45/50 Hz. So the room already covers 25–30 Hz and Fb 34 Hz is the right tuning.
- **Volume:** going from 300 L to 350 L buys only 0.3–0.8 dB. This is a negative result for size.
- **Protection HPF:** at 90 V, any tuning of 32 Hz or more hits Xmax below Fb even with the 24 Hz HPF. Raise the protection HPF to 27 Hz BW4. The final 300/34 box then peaks at 12.7 mm.

**Seat level, two corner boxes (computed: simulated output + 6 dB for two boxes − 9.5 + G):**
- **1x per corner:** 119 dB seat average needs 53, 64 and 57 V at 40, 45 and 50 Hz. That is x = 6.0, 7.8 and 6.6 mm, or 40–52 % of Xmax. "Well below the limit" is only marginally met.
- **2x per corner:** the same target needs 27–32 V and at most 3.9 mm (26 % of Xmax).
- **Worst seats:** at 90 V the worst-10 % seats reach only 108–113 dB (1x) or 114–119 dB (2x) at 40–50 Hz. That is a placement limit, not a cabinet limit.

## 3. Real cabinets

All in 18 mm birch ply, with a 2×18 mm top and baffle. Driver displacement 17 L and density 680 kg/m³ are estimates.

| Box | Sub height (feet incl.) | External W×D×H mm | Gross internal | Slot | Mass (est.) |
|---|---|---|---|---|---|
| 1x 300/34 | 1.2 m | 640×656×1175 | 408 L | 604×177, L-slot, centre-line 651 mm | 88 kg |
| 1x 300/34 | 1.0 m | 705×717×975 | 408 L | 669×160 | 87 kg |
| 2x 600/34 | 1.2 m | 870×884×1175 | 776 L | 834×251, straight, 525 mm | 135 kg |
| 2x 600/34 | 1.0 m | 955×971×975 | 776 L | 919×228 | 136 kg |

The panel lists are printed by cabinet.py (path at the end of this report).

**Driver layouts judged**
- **Front-firing single:** fine for 1x.
- **Two drivers on adjacent faces (front + room-side face):** recommended for 2x. Stagger the two driver heights by at least 250 mm so the magnets clear. The 0.45 m path difference costs about −0.5 dB at 80 Hz and −0.1 dB at 40 Hz. Both drivers are serviceable from the front.
- **Opposed push-push** (computed, radial-slot mass):
  - **Gap loading:**

    | Gap to wall | Added moving mass | SPL change |
    |---|---|---|
    | 50 mm | +64 g | −1.1 dB |
    | 100 mm | +18 g | −0.3 dB |
    | 150 mm | +3 g | negligible |

    The gap channel resonates at about 140–150 Hz, above the low-pass.
  - **Wall pressure:** the rockwool facing the wall-side driver sees 126–132 dB at 45 Hz.
  - **Verdict:** viable with at least 150 mm clearance, and it cancels the cone reaction force. Second choice, because servicing means pulling a 135 kg box, rockwool fibres get drawn into the gap, and the wall fabric may buzz.
- **Push-pull, magnet-out, front-firing:** rejected. Two 553 mm frames do not fit side by side on a baffle of 0.87 m or less, nor stacked within 1.12 m with the slot. Magnet-out protrusion would be about 0.27 m with guard (estimate).

**Inserts and plug**
- **1x tuning liner:** a 55 mm liner over the full 651 mm length simulates to Fb 29.0 Hz, with port speed 20.4 m/s at 90 V. In the L-slot only the 440 mm horizontal leg can be lined. That needs a 78 mm liner (computed), with about 25 m/s at 90 V (estimate).
- **2x tuning liner:** 82×834×525 mm (computed).
- **Verdict on the 29 Hz mode:** low value. In this room 28–30 Hz needs only 15–20 V.
- **Port plug:** a gasketed ply bung of about 604×177 mm held by four cam latches, rated for about 110 N peak. With the plug at the mouth the box is 370 L sealed. Simulated in-room level at 90 V is 120/125/122/117/115 dB at 25/28/30/35/40 Hz, with group delay 20/11/5 ms. This is the right ambient / deep-listening mode, better than the 29 Hz insert.

## 4. Structural (computed)

- **Reaction forces:**
  - 1x at 90 V: cone 300–590 N at 40–60 Hz, and port air 390 N at 33 Hz.
  - At the 119 dB operating point the upper bound is about 430 N, for both 1x and 2x.
  - Peak box pressure is 3.7 kPa at Fb, so use two window braces plus one vertical brace with spans of 300 mm or less.
- **Feet:**
  - Do not use 5 mm rubber pads: the box would bounce at 29–37 Hz, inside the band.
  - Use four M10 steel cone feet in steel cups (resonance about 230–290 Hz).
  - Fix the cups to the filled floor areas. Steel on floor (μ ≈ 0.35) gives only 405 N of slip margin for 1x plus a 30 kg top, which is marginal, so the cups must be fixed.
  - Keep feet at least 50 mm off the cable-channel covers.
  - Put the Speakon low on the room-side face, and run the cable through the channel to an exit beside the box.
- **Top decoupling:**
  - Elastomer pad tuned to f_n 8–10 Hz (2.5–4 mm static deflection), giving transmissibility 0.04–0.12 at 30–40 Hz.
  - The pad is 15–20 mm thick and counts in the stack height.
  - Use a slack locating rim or strap, and keep at least 50 mm clearance to the grating.
- **Wall clearance and service:** keep about 100 mm to the rockwool (150 mm if push-push). The driver comes out from the front. The grille stands off 40 mm.
- **Handles:** four recessed pocket handles. Move the 2x box on a separate dolly, not fixed castors.
- **Rattle test for the FRP grating and LED fixtures:**
  1. A 120 s log sine sweep, 20–200 Hz, at the 119 dB-seat drive and then +3 dB.
  2. 5 s dwells at 27.7, 29.6, 40.5, 55.3, 59.1 and 60.4 Hz. The 60.4 Hz value is the new (0,0,1) vertical mode at 2.84 m.
  3. Listen at grating height and run a phone spectrogram or accelerometer on the fixtures. A spike in the 5th–20th harmonics at the seats means a rattle.
  4. Fix with neoprene at the hangers and foam at panel joints.

## 5. Spec sheet (recommended)

**2x B&C 21SW152-4 per corner, vented**
- **Acoustics:** 600 L net, Fb 34 Hz. Simulated F3/F10 31.4/27.6 Hz. Simulated 128.6/134.2/134.1/132.6/132.2/132.4 dB at 30/35/40/50/60/80 Hz at 90 V, half-space at 1 m. Peak excursion 12.7 mm at 90 V.
- **Cabinet:** 870×884×1175 mm on 25 mm feet (1.2 m sub with a 0.78 m top). Gross 776 L, 18 mm birch ply.
- **Drivers:** one on the front face and one on the room-side face, heights staggered.
- **Port:** straight bottom slot 834×251×525 mm, port pipe resonance 327 Hz, 16.1 m/s at 90 V.
- **Processing:** 27 Hz BW4 high-pass. Each driver on its own 2 kW/4 Ω channel. At the 119 dB-seat target the drive is 27–32 V.
- **Modes:** liner 82 mm (29 Hz, optional) and plug (sealed ambient mode, about 790 L).
- **Mass:** about 135 kg.

**Compact fallback:** 1x 300/34, 640×656×1175 mm. It reaches 119 dB seat average at 40–52 % of Xmax.

## Scripts

All in /private/tmp/claude-501/s/233873943112/scratchpad/followup/corner-plinth-vented/:
- portsize.py: lumped pre-sizing of the slot ports.
- extract.py: pulls the headline numbers out of the simulator runs.
- roomcombine.py, room_g_realpos.py and seat_final.py: modal model copied unedited from the first pass with Lz = 2.84 m, plus the seat-level calculations.
- cabinet.py: cabinet dimensions and panel lists.
- mech.py: liners, wall-gap loading, reaction forces, feet and top isolator.
- run1_1x.json, run2_2x.json, run3_final.json and run_test_250_29.json: saved simulator output.