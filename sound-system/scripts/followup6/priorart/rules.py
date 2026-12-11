"""Report 38 - prior art and rule set for a short front horn ("waveguide") on the 12-inch low-mid pair.
numpy only.  Run:  python3 rules.py > rules_out.txt   (also writes rules_results.json)

Tags: [DS] datasheet / maker drawing, [C] computed here, [E] estimate, [M] textbook relation.

Part 0  controls (must reproduce recorded numbers of reports 20, 27, 36/37 before anything new)
Part 1  textbook rules applied to the Altec 828 (hindcast) and to what fits our 0.70 x 0.42 m face
Part 2  1-D front-horn model: on-axis gain over the same driver flush in the baffle
        (a) stiff volume-velocity source  (b) with the 12NW100's own mechanical/electrical impedance
What the 1-D model is NOT: no directivity, no cross modes, no wall loss, flat piston mouth in a large wall.
Report 31 already ruled that such figures are UPPER BOUNDS for shapes that are wider than deep.
"""
import json, math
import numpy as np

RHO, C = 1.20, 343.0
Z0 = RHO * C
OUT = {}

# ------------------------------------------------------------------ special functions (no scipy)
def j1(x):
    x = np.atleast_1d(np.asarray(x, float)); t = (np.arange(3000) + 0.5) * np.pi / 3000
    return np.cos(t[None, :] - x[:, None] * np.sin(t)[None, :]).mean(axis=1)

def struve1(x):
    x = np.atleast_1d(np.asarray(x, float)); t = (np.arange(6000) + 0.5) / 6000
    return (2 * x / np.pi) * (np.sqrt(1 - t ** 2)[None, :] * np.sin(x[:, None] * t[None, :])).mean(axis=1)

def zrad(S, f):
    """acoustic radiation impedance of a flat piston of area S in a large wall [M: Beranek / Olson]"""
    a = math.sqrt(S / math.pi); x = 2 * (2 * np.pi * np.atleast_1d(f) / C) * a
    return Z0 / S * ((1 - 2 * j1(x) / x) + 1j * 2 * struve1(x) / x)

def chain(segs, f):
    """segs = [(S, L), ...] from the cone outward.  Returns A, B, Cc, D of the cascade (pressure / volume velocity)."""
    f = np.atleast_1d(np.asarray(f, float)); k = 2 * np.pi * f / C
    A = np.ones_like(k, dtype=complex); B = np.zeros_like(A); Cc = np.zeros_like(A); D = np.ones_like(A)
    for S, L in segs:
        zc = Z0 / S; c_, s_ = np.cos(k * L), np.sin(k * L)
        a2, b2, c2, d2 = c_, 1j * zc * s_, 1j * s_ / zc, c_
        A, B, Cc, D = A * a2 + B * c2, A * b2 + B * d2, Cc * a2 + D * c2, Cc * b2 + D * d2
    return A, B, Cc, D

def front(segs, S_mouth, f):
    """returns (U_mouth / U_cone, Z_in seen by the cone)"""
    A, B, Cc, D = chain(segs, f); Zr = zrad(S_mouth, f)
    return 1 / (Cc * Zr + D), (A * Zr + B) / (Cc * Zr + D)

def horn_segs(St, Sm, L, n=150, law="conical"):
    """straight-sided horn: linear dimensions grow linearly -> sqrt(S) linear ('conical' law).  'exp' = exponential area."""
    x = (np.arange(n) + 0.5) / n
    if law == "conical":
        S = (math.sqrt(St) + (math.sqrt(Sm) - math.sqrt(St)) * x) ** 2
    else:
        S = St * np.exp(np.log(Sm / St) * x)
    return [(float(s), L / n) for s in S]

TH = [80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800]
FF = np.geomspace(60, 1000, 600)

def db(x): return 20 * np.log10(np.abs(x))

def first_peak(g):
    for i in range(1, len(g) - 1):
        if g[i] > g[i - 1] and g[i] >= g[i + 1] and g[i] > 0.5:
            return round(float(FF[i])), round(float(g[i]), 1)
    return None, None

# =================================================================== PART 0: CONTROLS
print("=== PART 0. CONTROLS (recorded number -> number from this script) ===")
ctl = {}
# 0a Keele's rule, K = 25,000 m.deg.Hz (Keele 1975, eq. 1 and Fig. 18; the paper also gives 1e6 in.deg.Hz = 25,400)
keele = lambda theta, X, K=25000.0: K / (theta * X)
a = keele(70, 0.575), keele(55, 0.505)
print(f"0a  ME464 H/V pattern-control limit, report 20: 0.62 / 0.90 kHz -> {a[0]:.0f} / {a[1]:.0f} Hz")
b = keele(90, 0.70, 25400), keele(70, 0.70, 25400)
print(f"0a' 0.70 m mouth holds 90 / 70 deg above, report 27: 403 / 518 Hz -> {b[0]:.0f} / {b[1]:.0f} Hz (K = 25,400; with K = 25,000: {keele(90,0.70):.0f} / {keele(70,0.70):.0f})")
ctl["keele_me464"] = [round(a[0]), round(a[1])]; ctl["keele_0p70"] = [round(b[0]), round(b[1])]

# 0b beamwidth of the 12-inch pair, pistons 0.335 m apart, a = sqrt(531 cm2 / pi): report 36/37: 109 / 82 / 62 / 48 / 38 deg
a12 = math.sqrt(531e-4 / math.pi)
def pair_bw(f, d=0.335, a=a12):
    k = 2 * math.pi * f / C; th = np.radians(np.arange(0.05, 90.001, 0.05)); x = k * a * np.sin(th)
    p = np.abs(2 * j1(x) / x * np.cos(k * d / 2 * np.sin(th)))
    i = np.argmax(p < 0.5)
    return 180.0 if p.min() >= 0.5 else 2 * math.degrees(th[i])
bw = [round(pair_bw(f)) for f in (400, 500, 630, 800, 1000)]
print(f"0b  12-inch pair -6 dB horizontal beamwidth at 400/500/630/800/1000 Hz, reports 36/37: 109/82/62/48/38 -> {'/'.join(map(str, bw))}")
ctl["pair_bw"] = bw
# 0b' uniform line aperture 0.70 m (report 27 table: 140 / 95 / 73 / 43 deg at 315 / 400 / 500 / 800 Hz)
def line_bw(f, W):
    k = 2 * math.pi * f / C; th = np.radians(np.arange(0.05, 90.001, 0.05)); x = k * W / 2 * np.sin(th)
    p = np.abs(np.sin(x) / x); i = np.argmax(p < 0.5)
    return 180.0 if p.min() >= 0.5 else 2 * math.degrees(th[i])
lb = [round(line_bw(f, 0.70)) for f in (315, 400, 500, 800)]
print(f"0b' ideal 0.70 m mouth beamwidth at 315/400/500/800 Hz, report 27: 140/95/73/43 -> {'/'.join(map(str, lb))}")
ctl["line_bw_0p70"] = lb

# 0c 1-D front-gain model against report 27 (scripts/followup4/grille/grille_models.py, cases LM10 and LM14), own code
Sd12 = 2 * 0.0531; Sface = 0.62 * 0.34; cone12 = (Sd12, 0.07 / 3)
def gain_stiff(segs, Sm, ref_segs, ref_S, f):
    return db(front(segs, Sm, f)[0]) - db(front(ref_segs, ref_S, f)[0])
lm14 = [cone12] + [(Sd12 + (Sface - Sd12) * (i + 0.5) / 6, 0.05) for i in range(6)]
lm10 = [cone12, (Sface, 0.15)]
g14 = gain_stiff(lm14, Sface, [cone12], Sd12, FF); g10 = gain_stiff(lm10, Sface, [cone12], Sd12, FF)
t14 = [round(float(gain_stiff(lm14, Sface, [cone12], Sd12, f)[0]), 1) for f in (100, 160, 200, 250, 315, 400, 500)]
print(f"0c  report 27 'flare 300 mm' (LM14): +2.9 +8.3 +10.8 +5.8 +1.4 -0.2 +1.2 dB at 100..500 Hz, peak +11.0 dB at 194 Hz")
print(f"    -> {' '.join(f'{v:+.1f}' for v in t14)}, peak {first_peak(g14)[1]:+.1f} dB at {first_peak(g14)[0]} Hz")
print(f"    report 27 'recess 150 mm' (LM10): peak +6.1 dB at 240 Hz -> {first_peak(g10)[1]:+.1f} dB at {first_peak(g10)[0]} Hz")
ctl["lm14"] = t14; ctl["lm14_peak"] = first_peak(g14); ctl["lm10_peak"] = first_peak(g10)

# 0d textbook check of the transfer-matrix chain: a finite exponential horn terminated in the impedance of the infinite
#    horn must show the infinite-horn impedance at its throat: (rho c / S) [sqrt(1 - (fc/f)^2) + j fc/f]  [M: Olson; Keele 1973 eqs. 2-3]
fc = 100.0; m = 4 * math.pi * fc / C; St = 5e-3; L = 1.5; Sm = St * math.exp(m * L)
segs = [(St * math.exp(m * (i + 0.5) * L / 1500), L / 1500) for i in range(1500)]
def zin_matched(f):
    A, B, Cc, D = chain(segs, f); zl = Z0 / Sm * (math.sqrt(1 - (fc / f) ** 2) + 1j * fc / f)
    return complex(((A * zl + B) / (Cc * zl + D))[0]) / (Z0 / St)
r = [zin_matched(f).real for f in (150, 200, 400)]
th_ = [math.sqrt(1 - (fc / f) ** 2) for f in (150, 200, 400)]
print(f"0d  exponential horn (fc 100 Hz) with matched end, normalised throat resistance at 150/200/400 Hz: theory {th_[0]:.3f}/{th_[1]:.3f}/{th_[2]:.3f} -> {r[0]:.3f}/{r[1]:.3f}/{r[2]:.3f}")
ctl["exp_horn"] = dict(theory=[round(v, 3) for v in th_], got=[round(v, 3) for v in r])
OUT["controls"] = ctl

# =================================================================== PART 1: RULES
print("\n=== PART 1. TEXTBOOK RULES APPLIED ===")
print("f_mouth  = frequency where the mouth circumference equals one wavelength (equal-area circle, ka = 1) [M: Olson; Keele 1973 finds the best match at ka = 0.93-1 in half space]")
print("f_flare  = cutoff of the exponential horn that joins throat and mouth areas over the depth, fc = m c / (4 pi), m = ln(Sm/St)/D [M]")
print("f_quart  = c / (4 D): below this the horn is shorter than a quarter wavelength and cannot transform anything [M, rule of thumb]")
print("f_K90/60 = Keele: mouth of width X holds a coverage angle theta down to 25,000 / (theta X) [M: Keele 1975 eq. 1]")
print("wallH/V  = included angle of straight walls from cone edge to mouth edge = the coverage the horn would give IF it were big enough")
def rules(name, W, H, D, St, wt, ht, Sd, note=""):
    Sm = W * H; a = math.sqrt(Sm / math.pi)
    r = dict(case=name, mouth_m=[W, H], depth_m=D, mouth_area_m2=round(Sm, 3), throat_area_m2=round(St, 4),
             mouth_over_cone_area=round(Sm / Sd, 2),
             f_mouth_ka1=round(C / (2 * math.pi * a)), f_mouth_perimeter=round(C / (2 * (W + H))),
             f_flare=round(math.log(Sm / St) / D * C / (4 * math.pi)), f_quarter=round(C / (4 * D)),
             f_keele_90_H=round(keele(90, W)), f_keele_60_H=round(keele(60, W)), f_keele_60_V=round(keele(60, H)),
             wall_angle_H=round(2 * math.degrees(math.atan((W - wt) / 2 / D))), wall_angle_V=round(2 * math.degrees(math.atan((H - ht) / 2 / D))),
             delay_ms=round(D / C * 1000, 2), air_volume_L=round(D * (St + Sm + math.sqrt(St * Sm)) / 3 * 1000, 1), note=note)
    return r
SD15 = 0.0855   # 15-inch cone, typical effective area [E]
# Altec 828B, Altec drawing 3D438-03 (1972) as redrawn by M. Kay 2004: cabinet 30 x 42 x 24 in; mouth 28-1/2 x 20-3/8 in;
# baffle 18 x 17 in with a 13-1/4 in circle cut down to ~8 in wide; horn bottom plate 14-5/8 in at 14 deg; side flares bent to 31 in radius
r_c = 13.25 / 2 * 0.0254; hw = 4 * 0.0254
St828 = 2 * (hw * math.sqrt(r_c ** 2 - hw ** 2) + r_c ** 2 * math.asin(hw / r_c))
D828 = 14.625 * 0.0254 * math.cos(math.radians(14))
print(f"Altec 828B from the drawing: throat opening {St828*1e4:.0f} cm2 (15-inch cone ~{SD15*1e4:.0f} cm2 -> compression ratio {SD15/St828:.2f}); axial depth {D828:.3f} m")
cases = [
    rules("Altec 828 (A7/A5), one 15-inch", 28.5 * 0.0254, 20.375 * 0.0254, D828, St828, 8 * 0.0254, 17 * 0.0254, SD15, "drawing [DS]"),
    rules("ours: one horn per 12-inch, D 0.10", 0.33, 0.40, 0.10, 0.0531, 0.26, 0.26, 0.0531),
    rules("ours: one horn per 12-inch, D 0.20", 0.33, 0.40, 0.20, 0.0531, 0.26, 0.26, 0.0531),
    rules("ours: one horn per 12-inch, D 0.30", 0.33, 0.40, 0.30, 0.0531, 0.26, 0.26, 0.0531),
    rules("ours: shared mouth, both 12-inch, D 0.30", 0.68, 0.40, 0.30, 0.1062, 0.595, 0.26, 0.1062, "pair acts as one source below ~500 Hz"),
]
hdr = ("case", "mouth_area_m2", "mouth_over_cone_area", "f_mouth_ka1", "f_flare", "f_quarter", "f_keele_90_H", "f_keele_60_V", "wall_angle_H", "wall_angle_V", "delay_ms", "air_volume_L")
print(" | ".join(hdr))
for r in cases: print(" | ".join(str(r[h]) for h in hdr))
OUT["rules"] = cases
# what the rules ask for at OUR band
need = {}
for f in (100, 200, 400):
    a = C / (2 * math.pi * f)
    need[f] = dict(mouth_area_half_space_m2=round(math.pi * a * a, 3), mouth_area_quarter_space_m2=round(math.pi * a * a / 2, 3),
                   keele_width_90_m=round(25000 / (90 * f), 2), keele_width_60_m=round(25000 / (60 * f), 2), quarter_wave_depth_m=round(C / (4 * f), 2))
    print(f"to work from {f} Hz: mouth area {need[f]['mouth_area_half_space_m2']} m2 (wall only) / {need[f]['mouth_area_quarter_space_m2']} m2 (wall + one more surface); "
          f"mouth width for 90 deg {need[f]['keele_width_90_m']} m, for 60 deg {need[f]['keele_width_60_m']} m; depth >= {need[f]['quarter_wave_depth_m']} m")
OUT["needed"] = need
print(f"we have: 0.264-0.272 m2 for BOTH drivers, width 0.68 m, depth 0.10-0.30 m.   828 scaled to a 0.33 m wide mouth = x{0.33/(28.5*0.0254):.2f}: "
      f"a {15*0.33/(28.5*0.0254):.1f}-inch cone, working band shifted up x{(28.5*0.0254)/0.33:.1f}")
# beamwidth: best possible 0.68 m mouth vs the plain pair
print("horizontal -6 dB beamwidth, deg:   f | plain pair of 12-inch | ideal uniform 0.68 m mouth | one 0.33 m mouth")
bwt = []
for f in (200, 250, 315, 400, 500):
    row = dict(f=f, pair=round(pair_bw(f)), mouth068=round(line_bw(f, 0.68)), mouth033=round(line_bw(f, 0.33)))
    bwt.append(row); print(f"   {f:4d} | {row['pair']:4d} | {row['mouth068']:4d} | {row['mouth033']:4d}")
OUT["beamwidth"] = bwt

# =================================================================== PART 2: 1-D GAIN
print("\n=== PART 2. 1-D MODEL: ON-AXIS GAIN OVER THE SAME DRIVER(S) FLUSH IN THE BAFFLE ===")
print("(a) stiff source = cone velocity unchanged by the horn (upper bound).  (b) coupled = 12NW100 pair with its own mass, motor and the 110 L / 52 Hz box.")
# 12NW100-8 [DS via the 00 Bits catalogue used in report 19]: Fs 42 Hz, Qts 0.20, Vas 44 L, Sd 531 cm2, Mms 119 g, Re 5.1 ohm, Le 1.9 mH.  Bl and Rms derived [C], Qms 7 [E].
Sd1, Mms1, Re, Le, Fs, Qts, Vas, Qms = 0.0531, 0.119, 5.1, 1.9e-3, 42.0, 0.20, 0.044, 7.0
Cms1 = Vas / (RHO * C * C * Sd1 * Sd1); Mtot = 1 / ((2 * math.pi * Fs) ** 2 * Cms1)
Qes = Qts * Qms / (Qms - Qts); Bl = math.sqrt(2 * math.pi * Fs * Mtot * Re / Qes); Rms1 = 2 * math.pi * Fs * Mtot / Qms
print(f"12NW100 derived: Cms {Cms1*1e6:.0f} um/N, Bl {Bl:.1f} Tm [C], Rms {Rms1:.1f} kg/s [E]")
Vb, Fb = 0.110, 52.0; Cab = Vb / (RHO * C * C); Map = 1 / ((2 * math.pi * Fb) ** 2 * Cab)
def coupled(segs, Sm, f, Vbox=Vb):
    """returns (U_mouth per volt, U_cone per volt) for the PAIR (two drivers, two amplifier channels at the same voltage)"""
    f = np.atleast_1d(np.asarray(f, float)); w = 2 * np.pi * f
    T, Zf = front(segs, Sm, f)
    cab = Vbox / (RHO * C * C); mp = 1 / ((2 * math.pi * Fb) ** 2 * cab)       # port retuned to the same Fb
    Zrear = 1 / (1j * w * cab + 1 / (1j * w * mp))
    Ze = Re + 1j * w * Le
    Zm = 2 * (Rms1 + 1j * w * Mms1 + 1 / (1j * w * Cms1) + Bl * Bl / Ze) + (2 * Sd1) ** 2 * (Zf + Zrear)
    Uc = 2 * Sd1 * (2 * Bl / Ze) / Zm
    return Uc * T, Uc
flush = ([cone12], Sd12)
def run(name, segs, Sm, ref=flush, do_coupled=True, Vbox=Vb, band=(100, 400)):
    gs = gain_stiff(segs, Sm, ref[0], ref[1], FF)
    row = dict(case=name, stiff_peak=first_peak(gs), stiff={f: round(float(gain_stiff(segs, Sm, ref[0], ref[1], f)[0]), 1) for f in TH})
    ib = (FF >= band[0]) & (FF <= band[1])
    row["stiff_band_min_max"] = [round(float(gs[ib].min()), 1), round(float(gs[ib].max()), 1)]
    if do_coupled:
        Um, Uc = coupled(segs, Sm, FF, Vbox); Um0, Uc0 = coupled(ref[0], ref[1], FF)
        g = db(Um) - db(Um0); x = db(Uc) - db(Uc0)
        pw = g + 10 * np.log10(np.real(zrad(Sm, FF)) / np.real(zrad(ref[1], FF)))     # total radiated power, same voltage
        row["power_gain"] = {f: round(float(np.interp(f, FF, pw)), 1) for f in TH}
        row["coupled_peak"] = first_peak(g); row["coupled_band_min_max"] = [round(float(g[ib].min()), 1), round(float(g[ib].max()), 1)]
        row["coupled"] = {f: round(float(np.interp(f, FF, g)), 1) for f in TH}
        row["excursion_change"] = {f: round(float(np.interp(f, FF, x)), 1) for f in TH}
        row["headroom_vs_excursion"] = {f: round(float(np.interp(f, FF, g - x)), 1) for f in TH}
    print(f"\n{name}")
    print("   Hz              " + " ".join(f"{f:>6d}" for f in TH))
    print("   stiff, dB       " + " ".join(f"{row['stiff'][f]:+6.1f}" for f in TH) + f"   first peak {row['stiff_peak'][1]} dB at {row['stiff_peak'][0]} Hz")
    if do_coupled:
        print("   coupled, dB/V   " + " ".join(f"{row['coupled'][f]:+6.1f}" for f in TH) + f"   first peak {row['coupled_peak'][1]} dB at {row['coupled_peak'][0]} Hz; 100-400 Hz range {row['coupled_band_min_max']}")
        print("   power, dB/V     " + " ".join(f"{row['power_gain'][f]:+6.1f}" for f in TH) + "   (sound into the whole room; on-axis minus power = beam narrowing)")
        print("   cone travel, dB " + " ".join(f"{row['excursion_change'][f]:+6.1f}" for f in TH))
    return row
res = []
# hindcast: Altec 828 with one 15-inch (stiff source only: no trustworthy 416/515 parameters were retrieved)
cone15 = (SD15, 0.09 / 3)
Sm828 = 28.5 * 0.0254 * 20.375 * 0.0254
res.append(run("H1 Altec 828 hindcast: 15-inch, throat 640 cm2, mouth 0.724 x 0.518 m, depth 0.36 m (vs the same 15-inch flush)",
               [cone15] + horn_segs(St828, Sm828, D828), Sm828, ref=([cone15], SD15), do_coupled=False, band=(100, 800)))
res.append(run("H2 same, exponential area law instead of straight walls (sensitivity of the hindcast to the flare law)",
               [cone15] + horn_segs(St828, Sm828, D828, law="exp"), Sm828, ref=([cone15], SD15), do_coupled=False, band=(100, 800)))
# ours, depth ladder (one variable: depth).  Two horns of 0.33 x 0.40 m side by side = one source of 0.264 m2 in 1-D.
SmA = 2 * 0.33 * 0.40
for D in (0.05, 0.10, 0.15, 0.20, 0.30):
    res.append(run(f"A{int(D*100):02d} two horns 0.33 x 0.40 m, straight walls, depth {D:.2f} m, throat = cone area", [cone12] + horn_segs(Sd12, SmA, D), SmA))
# one variable: mouth (shared 0.68 x 0.40)
res.append(run("B30 one shared mouth 0.68 x 0.40 m, depth 0.30 m", [cone12] + horn_segs(Sd12, 0.272, 0.30), 0.272))
# one variable: throat squeezed like the 828 (compression ratio 1.34)
res.append(run("C30 as A30 but throat squeezed to cone area / 1.34 (Altec-style slot)", [cone12] + horn_segs(Sd12 / 1.34, SmA, 0.30), SmA))
# one variable: box volume given up to the horn (A30 takes ~52 L of air space; report 31: ~174 L gross for 110 L net -> ~64 L spare)
res.append(run("A30v as A30 with the box cut from 110 to 90 L (if the horn eats more than the spare volume)", [cone12] + horn_segs(Sd12, SmA, 0.30), SmA, Vbox=0.090))
# what an 828-size horn would do for the pair (does not fit: 0.724 x 0.518 m mouth, 0.36 m deep)
res.append(run("X  NOT BUILDABLE HERE: pair of 12-inch on an 828-size horn (mouth 0.375 m2, depth 0.36 m)", [cone12] + horn_segs(Sd12, Sm828, D828), Sm828))
OUT["gain"] = res

# ---- Y: the only shape that fits AND has Altec-like proportions: ONE 12-inch at the throat of the full-width mouth (0.68 x 0.40 m, area ratio 5.1)
#      compared per volt with the present flush PAIR (so the lost driver is counted).  Box kept at 110 L / 52 Hz.
def coupled_n(n, segs, Sm, f):
    f = np.atleast_1d(np.asarray(f, float)); w = 2 * np.pi * f
    T, Zf = front(segs, Sm, f); Zrear = 1 / (1j * w * Cab + 1 / (1j * w * Map)); Ze = Re + 1j * w * Le
    Zm = n * (Rms1 + 1j * w * Mms1 + 1 / (1j * w * Cms1) + Bl * Bl / Ze) + (n * Sd1) ** 2 * (Zf + Zrear)
    Uc = n * Sd1 * (n * Bl / Ze) / Zm
    return Uc * T, Uc
cone1 = (Sd1, 0.07 / 3)
print("\nY  ONE 12-inch in the full-width horn (mouth 0.68 x 0.40 m, depth 0.30 m, straight walls) vs the present flush PAIR, same voltage per driver")
Um0, Uc0 = coupled_n(2, [cone12], Sd12, FF)
yrow = {}
for tag, St in (("throat = cone area", Sd1), ("throat = cone area / 1.34", Sd1 / 1.34)):
    Um, Uc = coupled_n(1, [cone1] + horn_segs(St, 0.272, 0.30), 0.272, FF)
    g = db(Um) - db(Um0); x = db(Uc / Sd1) - db(Uc0 / (2 * Sd1))
    pw = g + 10 * np.log10(np.real(zrad(0.272, FF)) / np.real(zrad(Sd12, FF)))
    yrow[tag] = dict(on_axis={f: round(float(np.interp(f, FF, g)), 1) for f in TH}, power={f: round(float(np.interp(f, FF, pw)), 1) for f in TH},
                     cone_travel={f: round(float(np.interp(f, FF, x)), 1) for f in TH})
    print(f"   {tag}")
    print("   Hz              " + " ".join(f"{f:>6d}" for f in TH))
    for k_, lab in (("on_axis", "on-axis, dB/V  "), ("power", "power, dB/V    "), ("cone_travel", "cone travel, dB")):
        print(f"   {lab} " + " ".join(f"{yrow[tag][k_][f]:+6.1f}" for f in TH))
OUT["one_driver_full_width"] = yrow
json.dump(OUT, open(__file__.replace("rules.py", "rules_results.json"), "w"), indent=1, default=str)
