## Cabinet-builder report: proven 21" typologies, what fits this room, cost

Labels used below: **[V]** = checked in a datasheet or listing this session (URL given). **[F]** = forum or community figure. **[M]** = from memory, not verified. **[E]** = my estimate or rule of thumb.

### 1. What has actually been built (external volume ÷ drivers = m³ per driver)

| Box | Type | W×H×D mm | kg | m³/drv | LF claim | Src |
|---|---|---|---|---|---|---|
| L-Acoustics KS21 | 1×21 reflex | 764×571×601 | 49 | 0.26 | 29 Hz −10 dB | [V] l-acoustics.com/products/ks21 |
| d&b 21S-SUB | 1×21 reflex | 1100×580×526 | 54 | 0.34 | – | [V] dbaudio.com 21s-sub |
| RCF SUB 9007-AS (archived) | 2×21 reflex | 1188×708×780 | 96 | 0.33 | 20 Hz (marketing) | [V] rcf.it sub-9007-as |
| d&b SL-SUB | 3×21 cardioid | 1300×585×975 | 138 | 0.25 | 30 Hz −5 dB | [V] dbaudio.com sl-sub |
| L-Acoustics KS28 (18" reference) | 2×18 reflex | 1340×550×719 | 79 | 0.27 | 25 Hz | [V] l-acoustics.com KS28 |
| Funktion-One F221 | 2×21 horn-loaded | 582×1686×867 | 130 | 0.43 | – | [V] funktion-one.com/product/f221 |
| Danley TH221 | 2×21 tapped horn | 1524×1524×711 | 218 | 0.83 | 22–180 Hz, 109 dB sens. | [V] Danley TH-221 spec sheet PDF |
| Danley TH118 (18") | tapped horn | 1016×572×724 | 73 | 0.42 | 37 Hz ±3, 29 Hz −10 | [V] Danley TH118 sheet |
| Danley DBH218 | 2×18 front-loaded horn | 1143×1143×572 | 126 | 0.37 | 34 Hz −3 dB | [V] danleysoundlabs.com/products/dbh218 |
| Skram / Skhorn | 1×/2× hybrid bandpass | 610×813×914 / ~679 L | – | 0.34–0.45 | – | [F] diyaudio |
| Paraflex Type R / C-2E | 1×21 hybrid, 32 Hz tuning | 1200×600×800 / 1200×915×610 | – | 0.58–0.67 | tuned 32 Hz | [F] SketchUp 3D Warehouse models |
| Paraflex Type O | 1×18/21 | Euro-pallet footprint (1200×800) | – | – | tuned 38 Hz | [F] |

Things I could not verify:
- **Paraflex "Type C" 2×21:** I found no dimensions.
- **Othorn:** the plans are offline. It was a 21" box about 24" wide [F].
- **CKRAM:** it is a 1×21 reflex tuned to 30 Hz, convertible to 6th-order bandpass [F]. No dimensions found.
- **Devastator (21") and "Cubo":** nothing found.
- **Commercial pro push-push 21":** none found. The search showed only DIY threads. Hi-fi examples exist but I have not checked them: KEF and REL opposed designs [M].
- **Commercial pro push-pull 21":** none found. The only push-pull products that came up are Perlisten and M&K home subs [F]. US patent 5,537,479 claims the reversed driver cuts even-order harmonics by 15–25 dB [V, patent].
- **PK Sound:** only the T218 turned up: 2×18, 1395×518×780 mm, 104 kg [V, retailer]. I found no PK 21" box.
- **IPAL vs M-Force:** these are different things [V, powersoft.com].
  - IPAL is a 1 Ω moving-coil driver (B&C 21IPAL) paired with a Powersoft IPAL amp module using Differential Pressure Control (DPC). It cannot run from an ordinary amp.
  - M-Force is a Powersoft moving-magnet motor with a stationary coil. It is not a B&C product.
  - I could not confirm which RCF, KV2 or Danley boxes use IPAL. The only box I found that fits the 21IPAL is the DIY cabinet WW Speaker Cabinets X21, reflex tuned to 19 Hz [V, audioxpress].

**What the survey shows [E]:**
- Reflex boxes for 21" drivers cluster at 0.25–0.34 m³ per driver and 49–54 kg per driver.
- Tapped horns that reach 22–30 Hz need about 0.8 m³ per 21" driver, roughly 3× the volume.
- A front-loaded horn (FLH) that is fully developed at 30 Hz needs a mouth of about λ²/4π ≈ 10 m² in free space, or about 1.3 m² in a corner. A path of about λ/4 is 2.9 m. Every commercial FLH stops at 34 Hz or higher and relies on arraying.
- In a 6.2 m room, where λ/2 at 28 Hz is 6.1 m, nothing you can fit is a "real" horn below about 40 Hz.

**Driver match (EBP ≈ Fs/Qes; Qts used as a proxy) [E]:**
- **21DS115:** Qts 0.21, EBP about 150. It suits horns and bandpass. In a sealed box it would be Qtc 0.5 at about 46 L with Fc about 76 Hz, which needs heavy EQ.
- **21SW152 / 21SW115-8:** Qts 0.30–0.37. These suit reflex and opposed boxes.
- A QB3 rule of thumb for the 21SW152-8 gives about 160 L tuned to 34 Hz. For 28–30 Hz, use about 220–300 L net with EQ. The physics team must simulate this.

**Displacement ceiling [E, formula]:** p = ρω²·Sd·Xmax/(2πr). With Vd = 0.168 m² × 15 mm = 2.5 L, one driver at 30 Hz in half-space at 1 m reaches about **115.6 dB**. Each doubling of driver count adds 6 dB. Horn loading raises sensitivity; it does not raise this excursion ceiling unless the horn compresses the load.

### 2. Build burden per typology [E unless noted]

| Typology | 18 mm sheets per drv (2500×1250) | Hours per box | Internal panels / angles | Main failure modes |
|---|---|---|---|---|
| Sealed / reflex | 1.5–2 | 12–20 | 4–6 braces; none | Port chuffing (slot vent ≥ Sd/3 ≈ 560 cm², about 0.6–0.7 m long for 250 L at 30 Hz) and rattles |
| Push-push (opposed) | 2 | 15–25 | Through-bolt between magnets | Unequal loading. A forum post notes cancellation is never 100% [F] |
| Push-pull | 2 | 15–25 | Guard over the external motor (about 250 mm protrusion [M]) | Noise from the reversed motor's vent. Second harmonic sometimes rises in measurements [F, diyaudio 191833] |
| Bandpass / Paraflex / Skram | 3–4 | 30–45 | 8–12, a few angles | Chamber leaks; driver access needs a sealed hatch |
| Tapped horn (TH) | 3–4 | 35–60 | 6–10, folds | Leaks in folds. High tolerance sensitivity. Upper-band resonances force a low-pass at 90–100 Hz. Driver sits enclosed in the throat with poor cooling |
| FLH / offset / stubbed / compound / MEH | 4–5 | 40–80 | 10–20, many angles | Leaks and bracing of large flat panels. Too short for 30 Hz here |

### 3. Fit in this room

**Floor budget [E].** Standing club use needs about 0.5 m² per person, so 60 people need 30 m² of the 36 m². Lying sessions need about 1.5–2 m² per person. Subs should therefore take **≤ 2.5 m² (about 7%)**, concentrated at the face with the tops.

**Which wall.** Apertures are centred on the other three walls, so the **tops' wall is the only solid face**. The subs belong there.

**Soft walls [E].** Energy reflected at 20–50 Hz is 0.55–0.6, so the pressure reflection |R| is about 0.75.
- Wall boundary gain is therefore about 20·log(1.75) = +4.9 dB, not +6 dB.
- Floor and ceiling are hard and give the full +6 dB.
- The effective rigid reflector is the venue shell, behind the 235 mm build-up and the gap.
- A box 0.6 m deep standing against the fabric puts its baffle about 0.85 m or more from that reflector. That gives a speaker-boundary interference (SBIR) notch near c/4d ≈ 100 Hz, right at the crossover.
- Mitigation: build the subs flush into the build-up, or fire them sideways or down along the wall.
- Cabinets touching the 6 mm ply will excite it. Push-push, or resilient feet, reduces that coupling and also reduces floor-borne transmission into the hard venue floor.

**Layouts:**
- **A. Front-wall bench or DJ riser.** About 4.0 × 0.6 × 0.55 m (1.3 m³ external), on 2.4 m² of floor. It holds 4×21 reflex or opposed boxes at about 250 L net each. Drivers fire sideways (push-push) and the slot vents fire forward.
- **B. Plinths under the tops.** Two boxes of about 0.9 × 0.8 × 0.7 m in the two corners, 1.44 m² in total. Each holds 1×21 tapped horn or Paraflex, or 2×21 opposed. This keeps subs and tops time-coherent. Corners excite all modes; ask physics whether that helps or hurts.
- **C. Built into the 235 mm zone or the gap to the venue.** Only if the gap is ≥ 600 mm. Boxes would fire through the fabric, flush-mounted, which removes the SBIR notch. Do **not** use an infinite baffle: the rear wave would go straight into the venue.

**Bench or seating subs** are tactile and attractive for deep listening. The risks are rattles, ears at 0.3 m from a vent, and sound leaking through the floor; I would treat them as secondary. Hatches for driver service must face into the room.

### 4. Cost, excluding amps [E]

**Inputs:**
- **Drivers [V, Thomann, 2026]:** 21DS115-8 at €555–569, 21SW152 at €629–666 including VAT. That is below the brief's €600–900. The 21IPAL is about $1,732 at one retailer [V, undated], plus a mandatory Powersoft IPAL module whose price I could not find.
- **Plywood [M/E]:** about €130 per birch sheet.
- **Hardware, gaskets and finish [E]:** €150 per box.

| Typology | 2 drivers | 4 drivers |
|---|---|---|
| Sealed / reflex / push-pull | €1.9–2.1k | €3.8–4.1k |
| Push-push (2×21 per box) | €1.9–2.1k | €3.8–4.1k |
| Paraflex / bandpass | €2.2–2.5k | €4.4–4.9k |
| Tapped horn | €2.4–2.7k | €4.9–5.4k |
| FLH | €2.7–3.0k | €5.4–6.0k |
| IPAL | over €4k, amp module not costed | over €8k |

**Amp and mains [E]:** at 1.7 kW AES per driver, 4 drivers need about 7–10 kW of 4-channel amplification. A 16 A, 230 V circuit is enough at music crest factors.

### 5. Recommendation

1. **4× 21SW152 (or 21SW115-8) in two 2×21 boxes, push-push, with the opposed pair also wired push-pull, forming the front-wall bench (Layout A).** The 21SW152 is my pick in a vented box. Use 220–300 L net per driver, a slot vent at 28–30 Hz, and EQ. This is the most proven route (KS21 / 21S-class boxes), is the easiest to build, needs about 2.4 m² and costs about €4k.
   - Combining opposition and reversal should cancel both reaction forces and even-order distortion. Both cones move outward and the frame forces oppose, so this works on paper [E]. It is unproven commercially.
   - Main risk: vent noise at club level. Size the vents generously and verify by simulation.
2. **2–4× 21DS115 in tapped horns as corner plinths (Layout B).** This gains about 4–6 dB of sensitivity from 35 to 90 Hz, so it needs less amp. Each driver takes about 0.8 m³, so 4 drivers will not fit; 2 is realistic.
   - Main risks: build tolerance and leaks, and output collapsing below about 30 Hz in a box this size.
3. **Paraflex- or Skram-style hybrids, 2× 21DS115.** This is a middle path in size, build effort and cost.
   - Main risk: unverified community plans with no published measurements. Hornresp verification is needed before cutting wood.

**Not recommended for this room:** FLH, MEH, compound and stubbed horns (at 30 Hz they cannot be fully sized here), and IPAL (cost, amp lock-in, and Fs of 37 Hz).

**Sources:** [TH221](https://www.danleysoundlabs.com/wp-content/uploads/2022/02/TH-221-spec-sheet1.pdf), [TH118](https://www.danleysoundlabs.com/products/th118/), [DBH218](https://www.danleysoundlabs.com/products/dbh218/), [KS21](https://www.l-acoustics.com/products/ks21/), [KS28](https://www.l-acoustics.com/products/KS28), [SL-SUB](https://www.dbaudio.com/global/en/products/series/sl-series/sl-sub/), [21S-SUB](https://www.dbaudio.com/global/en/products/series/xs-series/21s-sub/), [RCF 9007](https://www.rcf.it/en/products/product-detail/sub-9007-as), [F221](https://www.funktion-one.com/product/f221), [Paraflex R](https://3dwarehouse-classic.sketchup.com/model/f4bb85a2-f99b-4ca5-b79a-6dd092fef5b4/PARAFLEX-TYPE-R-1x21-Subwoofer-METRIC-18mm), [Paraflex C-2E](https://embed-3dwarehouse-classic.sketchup.com/model/0114cdf5-9c4f-4788-a0d4-8a9a5b6ef257/PARAFLEX-Silver-Formula-C-2E-Subwoofer-18-or-21-METRIC-18mm), [Skram thread](https://www.diyaudio.com/community/threads/skram-20-smaller-with-18.428618/), [Othorn thread](https://www.diyaudio.com/community/threads/the-othorn-tapped-horn.193418/latest), [push-pull test](https://www.diyaudio.com/forums/subwoofers/191833-push-pull-vs-normal-distortion-compared.html), [US 5,537,479](https://patents.justia.com/patent/5537479), [21IPAL](https://bcspeakers.com/en/products/lf-driver/21/1/21IPAL), [M-Force](https://www.powersoft.com/en/products/transducers/m-force-technologies/), [WW X21](https://www.audioxpress.com/article/ww-speaker-cabinets-introduces-21-inch-subwoofer-for-diy-home-audio-market), [21DS115 Thomann](https://www.thomann.de/be/bc_21ds115.htm), [21SW152 Thomann](https://www.thomann.fr/bc_21sw152.htm), [PK T218](https://store.face.be/t218).
