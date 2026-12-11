# Transducer report: choosing a B&C 21" driver for the sound-room subs

**Sources.** All T/S values were read from bcspeakers.com product pages on 2026-12-08:
- 21DS115-4: .../lf-driver/21-0/4/21ds115
- 21DS115-8: .../lf-driver/21/8/21DS115
- 21SW115-4 and -8: .../21-0/4/21sw115 and .../21/8/21SW115
- 21SW152-4 and -8: .../21/4/21SW152 and .../21-0/8/21sw152
- 21SW150: .../archive/21/4/21SW150
- 21IPAL: .../21-0/1/21ipal
- 18DS115, 18SW115, 18TBW100: .../18/8/...

The modelling scripts are in /private/tmp/claude-501/s/233873943112/scratchpad: bc21.py and vent2.py (lumped vented and sealed model, Ql=10, half-space, 1 m). They are scratch files and are not committed.

## 0. Checking the catalogue against the datasheets
- **All catalogue numbers match the current datasheets** (Fs, Qts, Vas, Sd, Xmax, Pe, sensitivity). The catalogue's "Pe" is B&C's *nominal* rating. The "continuous" rating is double that.
- **Correction:** the 21SW150 is **archived** ("Replaced by 21SW152"). Drop it from the shortlist.
- **No newer 21" models found.** Searches for 21DS100, 21NW, 21TBW and 21SW155 returned nothing. The B&C product-overview page did not load, so I cannot fully rule out a model announced very recently.
- **How B&C defines the excursion limits** (bcspeakers.com/en/products-overview/excursion-limits):
  - Xmax is a "linear mathematical" figure, not a measured one, and B&C does not publish the formula.
  - Xvar is the excursion where Bl and/or Cms fall to 50% of their small-signal value.
  - **Xvar is smaller than Xmax on the DS series and the IPAL** (21DS115-4: 11.5 vs 15 mm; 21IPAL: 15 vs 22 mm). I use min(Xmax, Xvar) as the practical limit.
  - Xdamage is given only as a "features" claim: 60 mm peak-to-peak (SW115, SW150) and 80 mm peak-to-peak (IPAL).

| Model | Re Ω | Qes / Qms / Qts | Vas L | Bl T·m | Mms g | Le mH | Xmax / Xvar mm | Nominal / cont. W | VC | B&C box suggestion | Price |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 21DS115-4 | 2.1 | .22/9.8/.21 | 219 | 28.6 | 409 | 2.3 | 15/11.5 | 1700/3400 | 116 mm Al | 130 L @ 40 Hz | €569 (Thomann BE) |
| 21DS115-8 | 5.1 | .28/10.2/.27 | 204 | 39.3 | 404 | 4.9 | 16.5/13.5 | 1700/3400 | 116 mm Al | 170 L @ 40 Hz | €569 |
| 21SW115-8 | 5.4 | .39/10.9/.37 | 318 | 30.1 | 342 | 2.1 | 14/16 | 1700/3400 | 116 mm Cu | 250 L @ 32 Hz | €592 |
| 21SW152-8 | 6.0 | .38/6.4/.36 | 200 | 39.0 | 450 | 2.2 | 15/16 | 2000/4000 | 153 mm Cu | 190 L @ 33 Hz | €666 (Thomann BE) |
| 21SW152-4 | 3.3 | .31/7.0/.30 | 200 | 32.5 | 460 | 1.5 | 15/16 | 2000/4000 | 153 mm Cu | 190 L @ 33 Hz | not found |
| 21IPAL-1 | 0.7 | .22/4.9/.21 | 155 | 19.1 | 487 | 0.5 | 22/15 | 2500/5000 | 153 mm Al | 200 L @ 40 Hz | $1,732 (VIP Pro Audio); €982.50 ex-VAT (Sonovente, out of stock) |

- The 21SW115-4 is Re 3.6, Qts .36, Bl 24.8.
- None of these pages lists applications. They give only the recommended box.
- Prices are single-retailer snapshots.
- As a consistency check, Fs and Qes recomputed from Mms, Vas, Bl and Re agree with the datasheets within 5%.

## 1. Which driver suits which loading (computed from the datasheet values)

| Model | EBP = Fs/Qes | Bl²/Re | Vd = Sd × min(X) |
|---|---|---|---|
| 21DS115-4 | 145 | 390 | 1.86 L |
| 21DS115-8 | 121 | 303 | 2.19 L |
| 21SW115-8 | 77 | 168 | 2.35 L |
| 21SW152-8 | 84 | 254 | 2.52 L |
| 21SW152-4 | 103 | 320 | 2.52 L |
| 21IPAL | 168 | 521 | 2.52 L (3.70 L at Xmax) |
| 18DS115 | 143 | 304 | 1.69 L |
| 18SW115 | 100 | 173 | 1.69 L |
| 18TBW100 | 85 | 132 | 1.45 L |

- **21DS115 and 21IPAL** (low Qts, EBP 120–170, light Mms for their motor): these are horn-throat and compression-loaded drivers. They suit a front-loaded horn, a compound horn, or a 6th-order bandpass, and a vented box only at 40 Hz or above. They have the least Vd of the range.
- **21SW152 and 21SW115** (Qts 0.30–0.37, EBP 77–103, highest usable Vd): these suit a sealed box, a vented box at 30–33 Hz, and quarter-wave types (tapped horn, offset-driver, stubbed, paraflex, MEH-style). **This is a rule of thumb, not a simulation:** tapped horns favour Qts 0.3–0.45, high Vd and a strong motor.

## 2. Displacement-limited SPL for one driver

Formula, half space at 1 m: p_pk = ρ·ω²·Sd·x_pk / (2π·r).

| Model | Vd at Xmax | 30 Hz | 40 Hz |
|---|---|---|---|
| 21SW115 | 2.35 L | 115.1 dB | 120.1 dB |
| 21SW152 | 2.52 L | 115.7 dB | 120.7 dB |
| 21DS115-8 | 2.67 L | 116.2 dB | 121.2 dB |
| 21DS115-8 at Xvar | 2.19 L | 114.4 dB | — |
| 21IPAL at Xvar | 2.52 L | 115.7 dB | — |
| 18SW115 | 1.69 L | 112.2 dB | — |

**This is the ceiling for a sealed box.** My sealed model gives 115.1 dB at 30 Hz for the 21SW115 in 150 L, which matches the formula.

**Vented-box model, my simulation:** maximum SPL limited by min(Xvar or Xmax, nominal power into nominal impedance), with no power compression.

| Box | 25 Hz | 28 Hz | 30 Hz | 35 Hz | 40 Hz | 50 Hz |
|---|---|---|---|---|---|---|
| 21SW152-8, 190 L @ 33 Hz | 115.0 | 122.3 | 124.6 | 127.4 | 128.1 | 128.2 |
| 21SW115-8, 250 L @ 32 Hz | 115.7 | 123.6 | 125.5 | 128.0 | 128.7 | 128.5 |
| 21DS115-4, 130 L @ 40 Hz (B&C's box) | 106.1 | 111.5 | 115.2 | 125.4 | 129.1 | — |
| 21DS115-4, 200 L @ 33 Hz | 112.4 | 119.7 | 125.6 | 129.3 | — | — |
| 21IPAL, 200 L @ 40 Hz | 108.7 | — | 117.8 | — | 132.3 | — |

- B&C's own boxes for the DS and IPAL are tuned for 40 Hz club use, not for 28–35 Hz fundamentals.
- Port compression is not modelled.

## 3. IPAL
- **It needs Powersoft's IpalMod amplifier.** The module is single-channel, rated 8.5 kW into 1 Ω (180 Vpeak, 110 Apeak), with a separate differential-pressure sensor (DPC) in a closed feedback loop (powersoft.com IpalMod page).
- **Ordinary amplifiers cannot sensibly drive a 0.7 Ω Re load.**
- **DPC would genuinely lower distortion and control box resonances.** That is attractive for deep listening.
- **Cost and access are the problem:**
  - The driver costs about 1.7–3× an SW152.
  - I could not find a price for the module, and it appears aimed at manufacturers (OEM).
  - DIY integration is unsupported.
- **Its usable Vd (Xvar 15 mm) is no more than the SW152's, and its Fs of 37 Hz suits 40 Hz tuning.**
- **Verdict: not justified for a 36 m² room.**

## 4. Thermal limits and long-term power (estimates)
- **Power compression:** coil resistance rises about 0.39%/K for copper and about 0.40–0.43%/K for aluminium. A sustained 100 K rise costs about 2.9 dB; 150 K costs about 4 dB. B&C's pages publish no compression data.
- **Amplifier peak:** if the amp's peak equals the continuous rating (2× nominal), the long-term average is:

  | Driver | Crest factor 6 dB | Crest factor 9 dB |
  |---|---|---|
  | 21SW152 | 1000 W | 500 W |
  | 21SW115 | 850 W | 425 W |

- **Sustained electronic sub content is close to a sine wave.** Set an RMS limiter (time constant of seconds to minutes) at about 0.5 × nominal power, roughly 850–1000 W per driver. Expect about 3 dB below the thermal-limit SPL in the table above.
- **Amplifier channel per 21SW152-8:** about 4 kW into 8 Ω, i.e. about 180 Vpeak. Its nominal voltage is √(2000 × 8) = 126 Vrms.

## 5. 21" or 18"?
- **Usable Vd:** a 21" gives 2.2–2.5 L; an 18" gives 1.45–1.7 L. That is a +3 to +4.7 dB advantage per driver.
- **Cost per litre of Vd:** 21SW115 €252/L; 21SW152 €264/L; 18DS115 €319/L (€539, Thomann GR). I found no prices for the 18SW115 or 18TBW100.
- **Matching Vd:** three 18SW115 (5.1 L) roughly equal two 21SW115 (4.7 L), with 50% more drivers and amp channels.
- **Box size:** B&C's suggested boxes are 190–250 L for the 21" and 100–200 L for the 18". For a quarter-wave horn, path length is set by the tuning frequency, not the driver, so the 21" mainly makes the cross-section wider.
- **Upper bass is not a constraint if the crossover is at or below about 100 Hz:**
  - ka = 1 at about 236 Hz for the 21" cone.
  - The Re/(2πLe) corner is 145–410 Hz.
  - The DS 8 Ω has the highest Le (4.9 mH), which rolls off earliest.
- **Verdict: 21" is right here.**

## 6. One driver per shortlisted typology
- **Sealed with EQ** (lowest group delay, ambient listening): **21SW152-8**.
  - In 150 L sealed my model gives Qtc ≈ 0.55 and fc ≈ 49 Hz.
  - Reaching Xmax at 30 Hz takes about 98 V (about 1.2 kW), within its rating.
  - The 21SW115-8 is the cheaper alternative.
- **Vented at 30–33 Hz:** **21SW152-8**, 190 L, or 21SW115-8, 250 L.
- **Tapped horn, offset-driver, stubbed, paraflex, MEH:** **21SW152-8**. Not simulated by me.
- **Front-loaded, compound or back-loaded horn, and 6th-order bandpass:** **21DS115-8**. A 30 Hz front-loaded horn mouth (about 10 m² in free space by the rule of thumb) will not fit, so expect cutoff at 40 Hz or above.
- **Push-push and push-pull:** a matched pair of **21SW152-8**. It is 261 mm deep, so reverse mounting is feasible.
  - Push-pull cancels the even-order distortion from Bl(x), Cms(x) and Le(x) asymmetry.
  - I could not verify the Bl and Le symmetry, or whether this model has a demodulating ring. The archived 21SW150 had one.

## Driver count
- Four vented 21SW152 drivers give about 124.6 + 12 − 3 (compression) ≈ 134 dB at 30 Hz, half space, 1 m, before room gain.
- Two drivers give about 128 dB.
- From a displacement standpoint, **2–4 drivers** is the range. The room-acoustics specialists should set the final count.

## Not verified
- 21SW152-4 price; 18SW115 and 18TBW100 prices; IpalMod price.
- Power-compression data.
- Bl(x) and Le(x) curves.
- B&C's Xmax formula.
- Thomann's "Available since April 2024" date for the 21SW152, which conflicts with a June 2026 date on another of its listings.
