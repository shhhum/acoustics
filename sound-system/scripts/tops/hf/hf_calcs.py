"""HF section calculations for the sound-room tops (HF/waveguide specialist).

All numbers here are COMPUTED from the stated inputs (datasheet values cited in the report).
Run: python3 hf_calcs.py  -> prints tables and writes hf_results.json next to this file.
"""
import json, math, os
import numpy as np

OUT = {}
dB = lambda x: 10 * math.log10(x)

# ---------------------------------------------------------------- 1. hiss
# Amp output noise (dBu, unweighted-ish wideband 20 Hz-20 kHz) -> volts; SPL = S(2.83V,1m) + 20log(Vn/2.83) - 20log(r)
# Fraction of white-noise power above the HF crossover: (20k - fc)/(20k - 20)
def hiss_spl(noise_dbu, sens_283, r, fc, pad_db=0.0):
    vn = 0.775 * 10 ** (noise_dbu / 20)
    band = (20000 - fc) / 19980
    spl1 = sens_283 + 20 * math.log10(vn / 2.83) + dB(band) - pad_db
    return spl1 - 20 * math.log10(r)

hiss = []
for name, sens in [("compression 1.4in on horn 110 dB", 110.0), ("DCX464 HF 111.4 dB", 111.4),
                   ("compression 108 dB", 108.0), ("AMT on horn 104 dB", 104.0), ("dome 92 dB (2.83V, 8ohm)", 92.0)]:
    for nz in (-66, -70, -76, -85, -95):
        for pad in (0, 10):
            hiss.append(dict(driver=name, noise_dbu=nz, pad_db=pad,
                             spl_1m5=round(hiss_spl(nz, sens, 1.5, 1000, pad), 1),
                             spl_5m=round(hiss_spl(nz, sens, 5.0, 1000, pad), 1)))
OUT["hiss"] = hiss
# 1/3-octave audibility: white noise; level in the 4 kHz 1/3-oct band relative to 1k-20k total
bw4k = 4000 * (2 ** (1 / 6) - 2 ** (-1 / 6))
OUT["third_oct_4k_rel_db"] = round(dB(bw4k / 19000), 1)

# ---------------------------------------------------------------- 2. level/power need
# Club: 100-103 dBA Leq at listening area; crest 12-15 dB.  Assume HF band (>~1 kHz) carries
# Leq_HF = Leq_total - 8 dB for EDM spectra (assumption, from memory: club spectra fall ~3-4 dB/oct above 1 kHz;
# A-weighting puts the 1-4 kHz region close to the top).  Peak_HF = Leq_HF + 15 dB crest.
need = {}
for leq in (100, 103):
    leq_hf = leq - 8
    pk_hf = leq_hf + 15
    need[leq] = dict(leq_hf=leq_hf, peak_hf=pk_hf)
OUT["hf_need"] = need

def power_needed(sens_1w, target_1m):
    return 10 ** ((target_1m - sens_1w) / 10)

# far listener ~6.5 m from a front corner in a 2-point system, one stack carrying ~70% (other stack adds ~1.5 dB)
r_far = 6.5
rows = []
for leq in (100, 103):
    pk = need[leq]["peak_hf"]
    target_1m = pk + 20 * math.log10(r_far) - 1.5  # -1.5 dB: second stack contribution (incoherent)
    for name, s1w, pmax_cont in [("B&C DE250 108.5 dB/1W, 60 W nom", 108.5, 60),
                                 ("B&C DE980TN 108.5 dB/1W, 110 W nom", 108.5, 110),
                                 ("B&C DCX464 HF 111.4 dB/1W, 80 W nom", 111.4, 80),
                                 ("Beyma TPL-150 on 80x30 horn ~104 dB/1W, 80 W AES", 104.0, 80),
                                 ("Mundorf AMT U160W1.1 ~90 dB/1W, 15 W RMS", 90.0, 15),
                                 ("SB Satori TW29BN 95 dB/2.83V(4ohm)=92 dB/1W, 80 W IEC", 92.0, 80)]:
        p_pk = power_needed(s1w, target_1m)
        p_avg = p_pk / 10 ** (15 / 10)
        maxspl_cont = s1w + dB(pmax_cont)
        rows.append(dict(club_leq=leq, driver=name, target_peak_1m=round(target_1m, 1),
                         peak_W=round(p_pk, 1), avg_W=round(p_avg, 2),
                         max_cont_spl_1m=round(maxspl_cont, 1),
                         max_peak_spl_at_5m=round(maxspl_cont + 6 - 20 * math.log10(5), 1),
                         ok=bool(p_avg < pmax_cont * 0.5 and p_pk < pmax_cont * 4)))
OUT["power"] = rows

# ---------------------------------------------------------------- 3. horn size (Keele 1975 rule of thumb)
# Pattern-control lower limit f = K / (theta * W), K = 25,000 deg*m/s (Keele, from memory)
K = 25000.0
horns = [("B&C ME20 90x60 145x145", 90, 60, .145, .145), ("B&C ME45 90x40 310x140", 90, 40, .31, .14),
         ("B&C ME90 80x60 270x270", 80, 60, .27, .27), ("B&C ME60 60x40 270x237", 60, 40, .27, .237),
         ("18S XT1086 80x60 260x215", 80, 60, .26, .215), ("18S XT1464 60x50 380x304", 60, 50, .38, .304),
         ("B&C ME464 70x55 575x505", 70, 55, .575, .505)]
hz = []
for n, th, tv, w, h in horns:
    hz.append(dict(horn=n, f_ctrl_H=round(K / (th * w)), f_ctrl_V=round(K / (tv * h))))
OUT["horn_ctrl"] = hz
need_w = []
for f in (500, 700, 1000, 1500, 2500):
    need_w.append(dict(f=f, W90=round(K / (90 * f), 3), W70=round(K / (70 * f), 3), W60=round(K / (60 * f), 3),
                       H40=round(K / (40 * f), 3), H50=round(K / (50 * f), 3)))
OUT["mouth_needed"] = need_w

# ---------------------------------------------------------------- 4. coverage toy model (incoherent, HF ~3 kHz)
# Directivity: Gaussian-in-dB, -6 dB at half the nominal angle, floor at -20 dB.
def dirgain(ang, cov):
    return max(-6 * (ang / (cov / 2)) ** 2, -20)

def unit(v):
    return v / np.linalg.norm(v)

def stack_spl(src, aim_xy, tilt, H, V, p):
    d = p - src
    r = np.linalg.norm(d)
    fwd = unit(np.array([aim_xy[0], aim_xy[1], 0.0]))
    # rotate forward by tilt (deg, negative = down)
    t = math.radians(tilt)
    fwd = unit(np.array([fwd[0] * math.cos(t), fwd[1] * math.cos(t), math.sin(t)]))
    side = unit(np.cross(np.array([0, 0, 1.0]), fwd))
    up = np.cross(fwd, side)
    x, y, z = d @ fwd, d @ side, d @ up
    ah = math.degrees(math.atan2(y, x))
    av = math.degrees(math.atan2(z, math.hypot(x, y)))
    return dirgain(ah, H) + dirgain(av, V) - 20 * math.log10(r)

def system(points, stacks, H, V, tilt, floorR=0.5):
    out = []
    for p in points:
        e = 0.0
        for s, aim in stacks:
            e += 10 ** (stack_spl(s, aim, tilt, H, V, p) / 10)
            img = np.array([p[0], p[1], -p[2]])  # floor image: listener mirrored
            e += floorR * 10 ** (stack_spl(s, aim, tilt, H, V, img) / 10)
        out.append(10 * math.log10(e))
    return np.array(out)

zh = 1.75  # horn centre height (stack top 2.0 m)
C = np.array([3.1, 2.9])
front = [(np.array([0.35, 0.35, zh]), C - [0.35, 0.35]), (np.array([5.85, 0.35, zh]), C - [5.85, 0.35])]
rear = [(np.array([0.35, 5.45, zh]), C - [0.35, 5.45]), (np.array([5.85, 5.45, zh]), C - [5.85, 5.45])]
xs = np.linspace(0.8, 5.4, 10)
cov_rows = []
for ears, ez in (("lying", 0.3), ("seated", 0.9), ("standing", 1.6)):
    for layout, stacks, ymax in (("2-point", front, 5.0), ("4-point", front + rear, 5.0), ("4-point area<=4.5m", front + rear, 4.5)):
        ys = np.linspace(1.5, ymax, 8)
        pts = [np.array([x, y, ez]) for x in xs for y in ys]
        for H, V, tilt in ((90, 40, -10), (90, 40, -20), (90, 60, -10), (70, 55, -10), (60, 40, -10), (90, 60, 0), (60, 40, -20)):
            L = system(pts, stacks, H, V, tilt)
            cov_rows.append(dict(ears=ears, layout=layout, H=H, V=V, tilt=tilt,
                                 range_db=round(float(L.max() - L.min()), 1),
                                 std_db=round(float(L.std()), 2),
                                 p10_p90=round(float(np.percentile(L, 90) - np.percentile(L, 10)), 1)))
OUT["coverage"] = cov_rows

# all ear heights pooled
pool = {}
for r_ in cov_rows:
    k = (r_["layout"], r_["H"], r_["V"], r_["tilt"])
    pool.setdefault(k, []).append(r_["std_db"])
OUT["coverage_pooled"] = [dict(layout=k[0], H=k[1], V=k[2], tilt=k[3], mean_std_db=round(sum(v) / len(v), 2))
                          for k, v in sorted(pool.items(), key=lambda kv: (kv[0][0], sum(kv[1])))]

# ---------------------------------------------------------------- 5. geometry angles
geo = []
for ez in (0.3, 0.9, 1.6):
    for r in (1.5, 3.0, 5.0, 6.5):
        geo.append(dict(ear=ez, r=r, angle_below_horn_deg=round(math.degrees(math.atan2(zh - ez, r)), 1)))
OUT["vert_angles"] = geo

# ---------------------------------------------------------------- 6. 2-way vs 3-way crossover: low-mid beaming
# piston beaming: ka = 1 at f = c/(2*pi*a); -6 dB at ~ +/-30 deg near ka ~ 2.2 (from memory)
c = 343.0
beam = []
for n, d in (("6.5in (eff. dia 0.13 m)", .13), ("8in (0.17 m)", .17), ("10in (0.21 m)", .21), ("12in (0.26 m)", .26), ("15in (0.33 m)", .33)):
    a = d / 2
    beam.append(dict(cone=n, f_ka1=round(c / (2 * math.pi * a)), f_ka2=round(2 * c / (2 * math.pi * a))))
OUT["cone_beaming"] = beam

# ---------------------------------------------------------------- 7. c-t-c and lobing
# centre-to-centre between HF horn and woofer; first vertical null when path diff = lambda/2 at crossover
lob = []
for fc in (700, 900, 1200, 2000, 3000):
    lam = c / fc
    for ctc in (0.30, 0.40, 0.50):
        s = lam / (2 * ctc)
        lob.append(dict(fc=fc, ctc_m=ctc, first_null_deg=round(math.degrees(math.asin(s)), 1) if s <= 1 else None))
OUT["lobing"] = lob

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hf_results.json")
json.dump(OUT, open(p, "w"), indent=1)
for k, v in OUT.items():
    print("==", k)
    if isinstance(v, list):
        for r_ in v:
            print(r_)
    else:
        print(v)

# ---------------------------------------------------------------- 8. pooled coverage across ear heights (one std over all heights)
pooled2 = []
for layout, stacks, ymax in (("2-point", front, 5.0), ("4-point", front + rear, 5.0), ("4-point area<=4.5m", front + rear, 4.5)):
    for H, V, tilt in ((90, 60, -10), (90, 40, -10), (70, 55, -10), (60, 40, -10)):
        Ls = []
        per = {}
        for ears, ez in (("lying", 0.3), ("seated", 0.9), ("standing", 1.6)):
            ys = np.linspace(1.5, ymax, 8)
            pts = [np.array([x, y, ez]) for x in xs for y in ys]
            L = system(pts, stacks, H, V, tilt)
            per[ears] = round(float(L.mean()), 1)
            Ls.append(L)
        A = np.concatenate(Ls)
        pooled2.append(dict(layout=layout, H=H, V=V, tilt=tilt, std_all=round(float(A.std()), 2),
                            p10_p90_all=round(float(np.percentile(A, 90) - np.percentile(A, 10)), 1),
                            range_all=round(float(A.max() - A.min()), 1), mean_by_height=per))
OUT["coverage_all_heights"] = pooled2
for r_ in pooled2:
    print(r_)

# ---------------------------------------------------------------- 9. Molloy Q and throat-intensity 2nd harmonic (Thuras/Klipsch, from memory)
def molloy_q(h, v):
    return 180 / math.degrees(math.asin(math.sin(math.radians(h / 2)) * math.sin(math.radians(v / 2))))
dist = []
for h, v in ((90, 60), (80, 50), (70, 55), (60, 40)):
    q = molloy_q(h, v)
    for sens in (108.5,):
        eff = 4 * math.pi * 10 ** ((sens - 120) / 10) / q  # acoustic W per electrical W (on-axis sens, Q)
        for throat, area_cm2 in (("1in", 4.91), ("1.4in", 9.62)):
            for pel, label in ((42, "club peak 103 dBA"), (1.3, "club avg"), (0.42, "ambient 85 dBA peak"), (0.013, "ambient 85 dBA avg")):
                I = eff * pel / area_cm2
                for f, fc in ((4000, 500), (4000, 800)):
                    d2 = 1.73 * (f / fc) * math.sqrt(I)
                    dist.append(dict(H=h, V=v, Q=round(q, 1), eff_pct=round(100 * eff, 1), throat=throat, Pel=pel, case=label, f=f, fc=fc, D2_pct=round(d2, 2)))
OUT["throat_d2"] = dist
for r_ in dist:
    if r_["H"] == 80 and r_["fc"] == 800:
        print(r_)

# ---------------------------------------------------------------- 10. series protection capacitor (first-order, 8 ohm nominal; actual Z varies)
caps = [dict(f_hp=f, C_uF_8ohm=round(1e6 / (2 * math.pi * 8 * f), 1), C_uF_16ohm=round(1e6 / (2 * math.pi * 16 * f), 1)) for f in (400, 500, 700, 1000)]
OUT["prot_cap"] = caps
print(caps)
# pad cost in amp power: peak need (2-point, 103 dBA, DE980TN) 42 W -> with pad
OUT["pad_power"] = [dict(pad=p, peak_W_needed=round(42.3 * 10 ** (p / 10)), hiss_1m5_at_m70dBu=round(25.0 - p, 1)) for p in (0, 3, 6, 9, 12)]
print(OUT["pad_power"])
json.dump(OUT, open(p, "w"), indent=1)
