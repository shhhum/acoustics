"""Grilles, gratings and 'waveguides' in front of the sub, low-mid box and horn mouth.
2026-12-09. Nothing here is measured. All outputs are [S] = computed by this script from
textbook lumped / 1-D plane-wave models, using [D] datasheet inputs and [E] estimates marked below.
Run:  uv run --with numpy --with scipy python3 grille_models.py > grille_models_output.txt
Writes results.json and chart_data.json (new files only).
"""
import json, math
import numpy as np
from scipy.special import j0, j1, struve

RHO, C, NU = 1.204, 343.0, 1.5e-5
Z0 = RHO * C

# ---------------------------------------------------------------- front types
# kind: 'hole' (round/hex/square cells, Fok end correction) or 'slit' (parallel bars)
# w = opening width (hole equivalent diameter or slit width), pitch, t = depth, all metres
def hex_d(flat):  # equal-area circle of a hexagon with given across-flats size
    return flat * math.sqrt(2 * math.sqrt(3) / math.pi)
FRONTS = [
    dict(key="perf_steel", name="Perforated steel 1.5 mm, 5 mm holes, 51 % open (standard pro grille)",
         kind="hole", w=0.005, pitch=0.00667, t=0.0015, sigma=0.51),
    dict(key="hex_thin", name="NNNN-style hex panel, 3 mm sheet, 38 mm cells, 12 mm webs, 58 % open",
         kind="hole", w=hex_d(0.038), pitch=0.050, t=0.003, sigma=0.58),
    dict(key="hex_ply18", name="Same hex pattern cut in 18 mm plywood, 58 % open",
         kind="hole", w=hex_d(0.038), pitch=0.050, t=0.018, sigma=0.58),
    dict(key="frp_grating", name="FRP egg-crate grating 38x38 mm mesh, 38 mm deep, 69 % open",
         kind="hole", w=0.0317 * 2 / math.sqrt(math.pi), pitch=0.0381, t=0.038, sigma=0.69),
    dict(key="slats_50", name="Slats 20 mm bar / 20 mm gap, 40 mm deep, 50 % open",
         kind="slit", w=0.020, pitch=0.040, t=0.040, sigma=0.50),
    dict(key="slats_25", name="Dense slats 30 mm bar / 10 mm gap, 40 mm deep, 25 % open",
         kind="slit", w=0.010, pitch=0.040, t=0.040, sigma=0.25),
]
FABRIC = dict(key="fabric", name="Speaker cloth, flow resistance 30 Pa.s/m [E]", R=30.0, sigma=1.0)

def fok(xi):
    xi = min(xi, 0.95)
    return max(1 - 1.4092*xi + 0.33818*xi**3 + 0.06793*xi**5 - 0.02287*xi**6 + 0.03015*xi**7 - 0.01641*xi**8, 0.0)

def end_corr(fr):
    """total (both sides) mass end correction length, m"""
    if fr["kind"] == "hole":
        xi = math.sqrt(fr["sigma"] / 0.9069)
        return 0.85 * fr["w"] * fok(xi)
    return -(2 * fr["w"] / math.pi) * math.log(math.sin(math.pi * fr["sigma"] / 2))

def t_eff(fr):
    return fr["t"] + end_corr(fr)

def grille_matrix(fr, f):
    """2x2 transfer matrix per unit FACE area (p, face velocity). Slot = duct of length t,
    characteristic impedance Z0/sigma, with half the end-correction mass and viscous R on each side."""
    w = 2 * np.pi * f; k = w / C; s = fr["sigma"]
    Ze = (1j * w * RHO * end_corr(fr) / s + np.sqrt(8 * NU * w) * RHO * (1 + fr["t"] / fr["w"]) / s) / 2
    Zc = Z0 / s
    A = np.cos(k * fr["t"]); B = 1j * Zc * np.sin(k * fr["t"]); Cc = 1j * np.sin(k * fr["t"]) / Zc; D = A
    # [1 Ze;0 1][A B;C D][1 Ze;0 1]
    A1 = A + Ze * Cc; B1 = B + Ze * D
    return A1, A1 * Ze + B1, Cc, Cc * Ze + D

def insertion_loss(fr, f):
    """plane wave, normal incidence, free air both sides. Valid while pitch < wavelength."""
    A, B, Cc, D = grille_matrix(fr, f)
    return 20 * np.log10(np.abs((A + B / Z0 + Cc * Z0 + D) / 2))

def refl_coeff(fr, f):
    A, B, Cc, D = grille_matrix(fr, f)
    Zin = (A * Z0 + B) / (Cc * Z0 + D)
    return np.abs((Zin - Z0) / (Zin + Z0))

FREQ = 20 * 2 ** (np.arange(0, 10 * 12 + 1) / 12.0)   # 20 Hz .. 20.48 kHz, 1/12 oct
FREQ = FREQ[FREQ <= 20000.1]

def il_display(fr):
    """model below c/pitch; above that the 1-D model is invalid (bars shadow and diffract).
    There we show the geometric shadow estimate -10log10(sigma) [E], blended over one octave."""
    il = insertion_loss(fr, FREQ)
    fv = C / fr["pitch"]; geo = -10 * math.log10(fr["sigma"])
    out = []
    for f, v in zip(FREQ, il):
        if f <= fv: out.append(float(v))
        else:
            a = min(math.log2(f / fv), 1.0); out.append(float((1 - a) * float(insertion_loss(fr, fv)) + a * geo))
    return out, fv, geo

res = {"meta": {"date": "2026-12-09", "labels": "S=computed here, D=datasheet, E=estimate", "rho": RHO, "c": C}}
print("=== A. INSERTION LOSS (plane wave, normal incidence) [S] ===")
print("front | t_eff mm | valid to Hz | IL dB at 50, 100, 400, 1k, 4k, 8k, 16k (values beyond 'valid' are the geometric estimate [E])")
il_tab = []
for fr in FRONTS:
    disp, fv, geo = il_display(fr)
    pts = {}
    for fq in (50, 100, 400, 1000, 4000, 8000, 16000):
        i = int(np.argmin(np.abs(FREQ - fq))); pts[fq] = round(disp[i], 2)
    row = dict(key=fr["key"], name=fr["name"], open_area_pct=round(fr["sigma"] * 100), depth_mm=fr["t"] * 1e3,
               pitch_mm=fr["pitch"] * 1e3, t_eff_mm=round(t_eff(fr) * 1e3, 1), model_valid_to_hz=round(fv),
               geometric_limit_db=round(geo, 2), il_db=pts,
               slot_halfwave_hz=round(C / (2 * t_eff(fr))) if fr["t"] > 0.01 else None)
    il_tab.append(row)
    print(f'{fr["key"]:12s} | {row["t_eff_mm"]:5.1f} | {fv:6.0f} | ' + "  ".join(f"{pts[q]:5.2f}" for q in pts) + f' | slot half-wave {row["slot_halfwave_hz"]}')
fab_il = 20 * math.log10(1 + FABRIC["R"] / (2 * Z0))
print(f"fabric       |   -   |   -    | {fab_il:.2f} dB flat (resistive), + thin foam typically 0.5-1.5 dB above 8 kHz [E]")
res["insertion_loss"] = il_tab; res["fabric_il_db"] = round(fab_il, 2)

# ---------------------------------------------------------------- B. cavity (Helmholtz) resonance
print("\n=== B. CAVITY RESONANCE: grille holes (mass) on the air trapped between baffle and grille (spring) [S] ===")
print("f = c/2pi * sqrt(sigma / (gap * t_eff)); sealed frame around the gap assumed (worst case)")
def fam_teff(kind, sigma, t, w_or_pitch):
    if kind == "hole":
        fr = dict(kind="hole", sigma=sigma, t=t, w=w_or_pitch)
    else:
        fr = dict(kind="slit", sigma=sigma, t=t, w=w_or_pitch * sigma)
    return t_eff(fr)
GAPS = [0.005, 0.01, 0.02, 0.03, 0.05, 0.075, 0.10, 0.15, 0.20, 0.30]
FAMS = [("thin sheet 2 mm, 10 mm holes", "hole", 0.002, 0.010), ("deep bars 40 mm, slats at 40 mm pitch", "slit", 0.040, 0.040)]
cav = []
for nm, kind, t, wp in FAMS:
    for s in (0.05, 0.10, 0.25, 0.50, 0.70):
        te = fam_teff(kind, s, t, wp)
        fs = [C / (2 * math.pi) * math.sqrt(s / (g * te)) for g in GAPS]
        cav.append(dict(family=nm, open_area_pct=round(s * 100), t_eff_mm=round(te * 1e3, 1), gap_mm=[g * 1e3 for g in GAPS], f_hz=[round(x) for x in fs]))
        print(f"{nm:38s} open {s*100:3.0f}%  t_eff {te*1e3:5.1f} mm  f(Hz) at gaps {[int(g*1e3) for g in GAPS]} mm: {[round(x) for x in fs]}")
res["cavity_resonance"] = cav
# where does it land in 100-400 Hz?  need sigma/(g*t_eff) <= (2 pi 400/c)^2
lim = (2 * math.pi * 400 / C) ** 2
print(f"Lands at or below 400 Hz when sigma/(gap*t_eff) <= {lim:.1f} 1/m^2; at or below 120 Hz when <= {(2*math.pi*120/C)**2:.2f}")
res["cavity_rule"] = {"le_400Hz_sigma_over_gap_teff": round(lim, 1), "le_120Hz": round((2 * math.pi * 120 / C) ** 2, 2)}

# ---------------------------------------------------------------- C. source + front chamber + front + radiation
def zrad_piston(S, f):
    a = math.sqrt(S / math.pi); x = 2 * 2 * np.pi * f / C * a
    R = 1 - 2 * j1(x) / x; X = 2 * struve(1, x) / x
    return Z0 / S * (R + 1j * X)

def duct(S, L, f):
    k = 2 * np.pi * f / C; Zc = Z0 / S
    return np.cos(k * L), 1j * Zc * np.sin(k * L), 1j * np.sin(k * L) / Zc, np.cos(k * L)

def mul(m1, m2):
    A1, B1, C1, D1 = m1; A2, B2, C2, D2 = m2
    return A1 * A2 + B1 * C2, A1 * B2 + B1 * D2, C1 * A2 + D1 * C2, C1 * B2 + D1 * D2

def front_gain(segments, S_mouth, f, front=None, S_front=None):
    """Volume-velocity source (cone, stiff) -> duct segments [(S, L), ...] -> optional grille over area S_front -> piston radiation.
    Returns 20log|U_out/U_cone| = change in far-field level vs the same source flush in the baffle (low ka)."""
    m = (1, 0, 0, 1)
    for S, L in segments: m = mul(m, duct(S, L, f))
    if front is not None:
        A, B, Cc, D = grille_matrix(front, f)
        m = mul(m, (A, B / S_front, Cc * S_front, D))
    Zr = zrad_piston(S_mouth, f)
    return -20 * np.log10(np.abs(m[2] * Zr + m[3]))

FC = np.array([25, 31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000.0])
FF = np.geomspace(20, 2000, 800)
def summarize(tag, segs, S_mouth, front=None, S_front=None, band=(100, 400), ref=None):
    """ref = (segments, S_mouth) of the comparison case. Grille cases are compared with the SAME frame and gap without the grille
    (isolates the grille). Recess / flare cases are compared with the flush driver (cone cavity only)."""
    def G(f):
        g = front_gain(segs, S_mouth, f, front, S_front)
        if ref is not None: g = g - front_gain(ref[0], ref[1], f)
        return g
    g = G(FF)
    ib = (FF >= band[0]) & (FF <= band[1])
    loc = [i for i in range(1, len(g) - 1) if g[i] > g[i - 1] and g[i] >= g[i + 1] and g[i] > 0.5]
    pk = (round(float(FF[loc[0]])), round(float(g[loc[0]]), 1)) if loc else (None, None)
    row = dict(case=tag, band=list(band), in_band_min_db=round(float(g[ib].min()), 2), in_band_max_db=round(float(g[ib].max()), 2),
               first_resonance_hz=pk[0], first_resonance_db=pk[1],
               at={int(fq): round(float(G(np.array([fq]))[0]), 2) for fq in FC})
    pks = f"first resonance {pk[1]:+5.1f} dB at {pk[0]} Hz" if pk[0] else "no resonance below 2 kHz"
    print(f"{tag:70s} in-band {row['in_band_min_db']:+5.2f}..{row['in_band_max_db']:+5.2f} dB | {pks}")
    return row

def table(rows, fqs):
    print("   dB at " + " ".join(f"{q:>6d}" for q in fqs) + " Hz")
    for r in rows: print(f"   {r['case'][:5]:5s} " + " ".join(f"{r['at'][q]:+6.1f}" for q in fqs))

slat50 = FRONTS[4]; slat25 = FRONTS[5]; hexthin = FRONTS[1]; hexply = FRONTS[2]; frp = FRONTS[3]; perf = FRONTS[0]
print("\n=== C1. LOW-MID BOX (2 x 12NW100, Sd 2x531 cm2 [D], 100-400 Hz): front chamber / recess / grille [S] ===")
Sd12 = 2 * 0.0531; Sface = 0.62 * 0.34   # usable opening of the 0.70 x 0.42 m front [E]
Vcone12 = 2 * 0.0531 * 0.07 / 3          # air inside the two cones, cone depth ~70 mm [E]
cone12 = (Sd12, Vcone12 / Sd12)
lm = []
FL12 = ([cone12], Sd12); FR12 = ([cone12, (Sface, 0.03)], Sface); FR12b = ([cone12, (Sface, 0.10)], Sface)
lm.append(summarize("LM0 flush baffle, no front (control, must be 0 dB)", [cone12], Sd12, ref=FL12))
lm.append(summarize("LM1 hex 3 mm 58% on 30 mm spacers, full face", [cone12, (Sface, 0.03)], Sface, hexthin, Sface))
lm.append(summarize("LM2 perforated steel 51% on 30 mm spacers, full face", [cone12, (Sface, 0.03)], Sface, perf, Sface))
lm.append(summarize("LM3 hex 18 mm ply 58%, 30 mm gap", [cone12, (Sface, 0.03)], Sface, hexply, Sface))
lm.append(summarize("LM4 FRP grating 38 mm 69%, 30 mm gap", [cone12, (Sface, 0.03)], Sface, frp, Sface))
lm.append(summarize("LM5 slats 50% 40 mm deep, 30 mm gap", [cone12, (Sface, 0.03)], Sface, slat50, Sface))
lm.append(summarize("LM6 dense slats 25% 40 mm deep, 30 mm gap", [cone12, (Sface, 0.03)], Sface, slat25, Sface))
lm.append(summarize("LM7 dense slats 25% 40 mm deep, 100 mm gap", [cone12, (Sface, 0.10)], Sface, slat25, Sface))
s10 = dict(kind="slit", w=0.004, pitch=0.040, t=0.040, sigma=0.10)
lm.append(summarize("LM8 'almost solid' slats 10% 40 mm deep, 100 mm gap", [cone12, (Sface, 0.10)], Sface, s10, Sface))
lm.append(summarize("LM9 recess 60 mm, open mouth (picture-frame)", [cone12, (Sface, 0.06)], Sface, ref=FL12))
lm.append(summarize("LM10 recess 150 mm, open mouth", [cone12, (Sface, 0.15)], Sface, ref=FL12))
lm.append(summarize("LM11 recess 150 mm, mouth narrowed to 50% (slot look)", [cone12, (Sface, 0.15), (Sface * 0.5, 0.018)], Sface * 0.5, ref=FL12))
lm.append(summarize("LM12 recess 150 mm, mouth narrowed to 25%", [cone12, (Sface, 0.15), (Sface * 0.25, 0.018)], Sface * 0.25, ref=FL12))
# shallow flare: 100 mm deep cone-area -> face-area in 4 steps
steps = [(Sd12 + (Sface - Sd12) * (i + 0.5) / 4, 0.025) for i in range(4)]
lm.append(summarize("LM13 shallow flare 100 mm deep, cone area -> full face ('waveguide')", [cone12] + steps, Sface, ref=FL12))
steps2 = [(Sd12 + (Sface - Sd12) * (i + 0.5) / 6, 0.05) for i in range(6)]
lm.append(summarize("LM14 flare 300 mm deep, cone area -> full face", [cone12] + steps2, Sface, ref=FL12))
lm.append(summarize("LM15 frame only: 30 mm lip, no grille (1-D model artefact check)", [cone12, (Sface, 0.03)], Sface, ref=FL12))
table(lm, [100, 160, 200, 250, 315, 400, 500, 630, 800])
res["lowmid_front_cases"] = lm
print(f"lateral cross-modes of a 0.62 m wide front chamber: {C/(2*0.62):.0f} Hz (odd, cancelled only if both 12s match) and {C/0.62:.0f} Hz")

print("\n=== C2. SUB (21SW152, Sd 1680 cm2 [D], 25-120 Hz) [S] ===")
Sd21 = 0.168; Sface21 = 0.66 * 0.70   # front above the slot port [E]
Vcone21 = Sd21 * 0.11 / 3; cone21 = (Sd21, Vcone21 / Sd21)
sb = []
FL21 = ([cone21], Sd21); FR21 = ([cone21, (Sface21, 0.05)], Sface21); FR21b = ([cone21, (Sface21, 0.10)], Sface21)
sb.append(summarize("SB0 flush, no front (control)", [cone21], Sd21, band=(25, 120), ref=FL21))
sb.append(summarize("SB1 hex 3 mm 58%, 50 mm gap, full face", [cone21, (Sface21, 0.05)], Sface21, hexthin, Sface21, band=(25, 120), ref=FR21))
sb.append(summarize("SB2 FRP grating 38 mm 69%, 50 mm gap", [cone21, (Sface21, 0.05)], Sface21, frp, Sface21, band=(25, 120), ref=FR21))
sb.append(summarize("SB3 slats 50% 40 mm deep, 50 mm gap", [cone21, (Sface21, 0.05)], Sface21, slat50, Sface21, band=(25, 120), ref=FR21))
sb.append(summarize("SB4 dense slats 25% 40 mm deep, 50 mm gap", [cone21, (Sface21, 0.05)], Sface21, slat25, Sface21, band=(25, 120), ref=FR21))
sb.append(summarize("SB5 'almost solid' slats 10%, 100 mm gap", [cone21, (Sface21, 0.10)], Sface21, s10, Sface21, band=(25, 120), ref=FR21b))
sb.append(summarize("SB6 recess 150 mm, open mouth", [cone21, (Sface21, 0.15)], Sface21, band=(25, 120), ref=FL21))
sb.append(summarize("SB7 flare 300 mm deep cone -> full face", [cone21] + [(Sd21 + (Sface21 - Sd21) * (i + 0.5) / 6, 0.05) for i in range(6)], Sface21, band=(25, 120), ref=FL21))
table(sb, [25, 40, 63, 80, 100, 125, 160, 200])
res["sub_front_cases"] = sb

# ---------------------------------------------------------------- D. air speed, noise, compression
print("\n=== D1. AIR SPEED THROUGH A GRILLE IN FRONT OF THE 21\" CONE [S] ===")
def zeta(s):  # Idelchik thin sharp-edged perforated plate, loss coefficient on approach velocity
    return (0.707 * (1 - s) ** 0.375 + 1 - s) ** 2 / s ** 2
print("cone peak velocity = 2 pi f x.  Tight grille: hole speed = cone speed / open area. Spaced full-face grille: flow spreads, up to x(Sd/face) lower.")
flow = []
for f, x in ((25, 15), (30, 15), (40, 15), (50, 15), (60, 12), (80, 7)):
    v = 2 * math.pi * f * x * 1e-3
    row = dict(f_hz=f, x_mm=x, cone_ms=round(v, 2), hole_ms_tight={round(s * 100): round(v / s, 1) for s in (0.25, 0.5, 0.58, 0.7)},
               hole_ms_spread={round(s * 100): round(v * Sd21 / Sface21 / s, 1) for s in (0.25, 0.5, 0.58, 0.7)})
    flow.append(row); print(row)
res["cone_flow"] = flow
print("Strouhal tone of a bar in that flow, f = 0.2 u / d: " + ", ".join(f"u={u} m/s d={d} mm -> {0.2*u/(d*1e-3):.0f} Hz" for u, d in ((5, 12), (10, 12), (10, 5), (17, 12), (17, 25), (30, 12))))
print("zeta (pressure-loss coefficient) vs open area:", {round(s * 100): round(zeta(s), 2) for s in (0.1, 0.25, 0.4, 0.5, 0.58, 0.7, 0.8, 0.9)})
res["zeta"] = {round(s * 100): round(zeta(s), 2) for s in (0.1, 0.25, 0.4, 0.5, 0.58, 0.7, 0.8, 0.9)}

# vented box model of the sub (control first)
def sub_box(Vrms, f, zeta_port=0.0, zeta_cone=0.0, plug=False):
    Fs, Re, Bl, Mms, Qms, Sd, Le = 32.0, 3.3, 32.5, 0.460, 7.0, 0.168, 1.5e-3   # [D] B&C 21SW152-4
    Vb, Sp, Fb, QL = 0.300, 0.604 * 0.177, 34.0, 7.0                              # QL [E]
    Cms = 1 / ((2 * math.pi * Fs) ** 2 * Mms); Rms = 2 * math.pi * Fs * Mms / Qms
    w = 2 * math.pi * f; Cab = Vb / (RHO * C ** 2)
    Leff = C ** 2 * Sp / (Vb * (2 * math.pi * Fb) ** 2)       # effective length that gives Fb = 34 Hz (0.651 m centre-line + ends)
    Map = RHO * Leff / Sp; Rl = QL / (2 * math.pi * Fb * Cab)
    Vpk = Vrms * math.sqrt(2); up = 1.0; vc = 1.0
    for _ in range(200):
        Rap = (8 / (3 * math.pi)) * zeta_port * RHO * up / (2 * Sp) + 0.02 * w * Map   # small linear port loss (Qp 50) [E]
        Rmc = (8 / (3 * math.pi)) * zeta_cone * RHO * vc * Sd / 2
        Zp = 1j * w * Map + Rap
        Yb = 1j * w * Cab + 1 / Zp + 1 / Rl
        Zm = Rms + Rmc + 1j * w * Mms + 1 / (1j * w * Cms)
        Ze = Re + 1j * w * Le
        v = Bl * Vpk / Ze / (Zm + Sd ** 2 / Yb + Bl ** 2 / Ze)
        p = -Sd * v / Yb; Up = p / Zp; Ul = p / Rl
        up_new = abs(Up) / Sp; vc_new = abs(v)
        if abs(up_new - up) < 1e-6 and abs(vc_new - vc) < 1e-6: break
        up = 0.5 * up + 0.5 * up_new; vc = 0.5 * vc + 0.5 * vc_new
    Utot = Sd * v + Up + Ul
    spl = 20 * math.log10(abs(1j * w * RHO * Utot / (2 * math.pi)) / math.sqrt(2) / 2e-5)
    return dict(spl=spl, x_mm=abs(v) / w * 1e3, port_ms=abs(Up) / Sp, box_pa=abs(p))

print("\n=== D2. SUB BOX CONTROL (must reproduce README: ~17 m/s port peak, 123.6/128.6/128.3/126.6 dB at 30/35/40/50 Hz, 90 Vrms half-space 1 m) ===")
ctrl = {f: sub_box(90, f) for f in (25, 28, 30, 32, 34, 35, 40, 50, 60, 80)}
for f, r in ctrl.items(): print(f"{f:3d} Hz  SPL {r['spl']:6.1f} dB  cone {r['x_mm']:5.1f} mm pk  port {r['port_ms']:5.1f} m/s pk  box {r['box_pa']:6.0f} Pa pk")
res["sub_control"] = {f: {k: round(v, 2) for k, v in r.items()} for f, r in ctrl.items()}

print("\n=== D3. GRILLE ACROSS THE PORT MOUTH at 90 Vrms: change vs no grille [S] ===")
print("open% | zeta | hole speed at 30 Hz | dSPL 28/30/34/40 Hz | cone excursion 34 Hz mm (no grille -> with)")
portg = []
for s in (0.9, 0.8, 0.7, 0.58, 0.5, 0.4, 0.25):
    z = zeta(s); d = {}
    for f in (28, 30, 34, 40):
        a = sub_box(90, f); b = sub_box(90, f, zeta_port=z); d[f] = (b["spl"] - a["spl"], a, b)
    row = dict(open_area_pct=round(s * 100), zeta=round(z, 2), hole_ms_30Hz=round(d[30][2]["port_ms"] / s, 1), port_ms_30Hz=round(d[30][2]["port_ms"], 1),
               dspl={f: round(d[f][0], 2) for f in d}, x34_mm=[round(d[34][1]["x_mm"], 1), round(d[34][2]["x_mm"], 1)],
               x30_mm=[round(d[30][1]["x_mm"], 1), round(d[30][2]["x_mm"], 1)])
    portg.append(row)
    print(f"{row['open_area_pct']:3d} | {row['zeta']:6.2f} | {row['hole_ms_30Hz']:5.1f} m/s (port {row['port_ms_30Hz']}) | " + " ".join(f"{row['dspl'][f]:+5.2f}" for f in d) + f" | 34 Hz {row['x34_mm']}  30 Hz {row['x30_mm']}")
res["port_grille"] = portg
print("same at 30 Vrms (-9.5 dB, loud listening) for 58 % open:", {f: round(sub_box(30, f, zeta_port=zeta(0.58))['spl'] - sub_box(30, f)['spl'], 2) for f in (28, 30, 34, 40)},
      " hole speed", round(sub_box(30, 30, zeta_port=zeta(0.58))['port_ms'] / 0.58, 1), "m/s")

print("\n=== D4. GRILLE TIGHT IN FRONT OF THE CONE at 90 Vrms: compression [S] ===")
coneg = []
for s in (0.7, 0.58, 0.5, 0.25, 0.10):
    d = {f: sub_box(90, f, zeta_cone=zeta(s))["spl"] - sub_box(90, f)["spl"] for f in (30, 40, 50, 80)}
    coneg.append(dict(open_area_pct=round(s * 100), dspl={f: round(v, 3) for f, v in d.items()}))
    print(f"open {round(s*100):3d}%  dSPL 30/40/50/80 Hz: " + " ".join(f"{v:+6.3f}" for v in d.values()))
res["cone_grille_compression"] = coneg

# ---------------------------------------------------------------- E. rattle: panel modes and forces
print("\n=== E. GRILLE PANEL RESONANCES (simply supported plate; perforation knock-down E*=E(1-s)^1.5 [E], mass x(1-s)) [S] ===")
MATS = [("steel 1.5 mm", 2.0e11, 7850, 0.0015, 0.3), ("steel 3 mm", 2.0e11, 7850, 0.003, 0.3), ("aluminium 3 mm", 7.0e10, 2700, 0.003, 0.33),
        ("birch ply 12 mm", 9.0e9, 680, 0.012, 0.3), ("birch ply 18 mm", 9.0e9, 680, 0.018, 0.3)]
PAN = [("sub front 0.70 x 0.75", 0.70, 0.75), ("low-mid 0.70 x 0.42", 0.70, 0.42), ("horn 0.70 x 0.58", 0.70, 0.58), ("between fixings 0.20 x 0.20", 0.20, 0.20), ("between fixings 0.15 x 0.15", 0.15, 0.15)]
pm = []
s = 0.58
for mn, E, rho, h, nu in MATS:
    D = E * (1 - s) ** 1.5 * h ** 3 / (12 * (1 - nu ** 2)); mu = rho * h * (1 - s)
    row = dict(material=mn, mass_kg_m2=round(mu, 2), f11_hz={})
    for pn, a, b in PAN:
        f11 = math.pi / 2 * math.sqrt(D / mu) * (1 / a ** 2 + 1 / b ** 2)
        nlow = sum(1 for m in range(1, 30) for n in range(1, 30) if math.pi / 2 * math.sqrt(D / mu) * ((m / a) ** 2 + (n / b) ** 2) < 400)
        row["f11_hz"][pn] = round(f11, 1); row.setdefault("modes_below_400Hz", {})[pn] = nlow
    pm.append(row); print(mn, row["mass_kg_m2"], "kg/m2  f11:", row["f11_hz"], " modes<400 Hz:", row["modes_below_400Hz"])
res["panel_modes"] = pm
# alternating force on a tight sub grille
v40 = 2 * math.pi * 40 * 0.015
for sg in (0.58, 0.25):
    dp_nl = zeta(sg) * RHO * v40 ** 2 / 2
    print(f"alternating pressure drop across a tight grille at 40 Hz / 15 mm, {round(sg*100)} % open: {dp_nl:.0f} Pa pk -> {dp_nl*Sd21:.0f} N pk on the panel")
print(f"sound pressure itself: 125 dB = {2e-5*10**(125/20):.0f} Pa rms; 140 dB at the baffle = {2e-5*10**(140/20):.0f} Pa rms (acts on both faces of an open grille, net force small)")
res["grille_force"] = {"dp_pa_58": round(zeta(0.58) * RHO * v40 ** 2 / 2, 1), "dp_pa_25": round(zeta(0.25) * RHO * v40 ** 2 / 2, 1)}

# ---------------------------------------------------------------- F. can a waveguide in a 0.70 m box steer 100-400 Hz?
print("\n=== F. DIRECTIVITY: 0.70 m wide mouth vs the plain two-12\" baffle [S] ===")
def bw_line(L, f):       # -6 dB full beamwidth of a uniform line aperture
    x = 0.6034 * (C / f) / L
    return 360.0 if x >= 1 else 2 * math.degrees(math.asin(x))
def bw_two12(f, a=0.13, d=0.33):
    th = np.radians(np.linspace(0.01, 90, 9000)); k = 2 * math.pi * f / C
    xx = k * a * np.sin(th); Dp = 2 * j1(xx) / xx * np.cos(k * d * np.sin(th) / 2)
    idx = np.where(np.abs(Dp) <= 0.5)[0]
    return 360.0 if len(idx) == 0 else 2 * math.degrees(th[idx[0]])
dirv = []
for f in (60, 100, 160, 200, 250, 315, 400, 500, 630, 800):
    row = dict(f_hz=f, wavelength_m=round(C / f, 2), mouth_over_wavelength=round(0.70 / (C / f), 2), bw_ideal_070_mouth=round(bw_line(0.70, f)), bw_two_12_flush=round(bw_two12(f)))
    dirv.append(row); print(row)
res["directivity"] = dirv
keele = {th: round(25400 / (th * 0.70)) for th in (60, 70, 90, 120)}
print("Keele pattern-control limit f = 25400/(angle x mouth width m) for a 0.70 m mouth:", keele, "Hz [E rule]")
print("mouth needed to hold 90 deg down to 100 Hz:", round(25400 / (90 * 100), 2), "m; to hold 90 deg to 40 Hz:", round(25400 / (90 * 40), 2), "m")
res["keele_limit_hz"] = keele
print("volume lost to a recess on the low-mid box (face 0.62 x 0.34 m): " + ", ".join(f"{d} mm -> {0.62*0.34*d/1000*1000:.0f} L of 110 L" for d in (60, 100, 150, 300)))
print("volume lost on the sub (face 0.66 x 0.70 m): " + ", ".join(f"{d} mm -> {0.66*0.70*d/1000*1000:.0f} L of 300 L" for d in (50, 100, 150, 300)))

# ---------------------------------------------------------------- G. grille across the ME464 horn mouth
print("\n=== G. GRILLE ACROSS THE HORN MOUTH (575 x 505 mm, horn ~0.46 m long) [S] ===")
print("front | reflection |r| at 1k/2k/4k/8k Hz | ripple pk-pk dB if throat reflects 0.5 [E] | ripple spacing")
hg = []
for fr in FRONTS:
    rr = {fq: float(refl_coeff(fr, np.array([float(fq)]))[0]) for fq in (1000, 2000, 4000, 8000) if fq <= C / fr["pitch"] * 1.2}
    rip = {fq: 20 * math.log10((1 + 0.5 * r) / (1 - 0.5 * r)) for fq, r in rr.items()}
    row = dict(key=fr["key"], refl={k: round(v, 3) for k, v in rr.items()}, ripple_pkpk_db={k: round(v, 2) for k, v in rip.items()},
               grating_lobes_above_hz_on_axis=round(C / fr["pitch"]), grating_lobes_above_hz_45deg=round(C / (fr["pitch"] * (1 + math.sin(math.radians(45))))))
    hg.append(row); print(fr["key"], row)
print("ripple spacing c/2L =", round(C / (2 * 0.46)), "Hz")
res["horn_grille"] = hg

print("\nG2. Line of sight through deep cells for sound leaving the horn at an angle (matters when wavelength < opening, i.e. above c/opening) [S geometric]")
los = []
for fr in FRONTS:
    op = fr["w"] if fr["kind"] == "slit" else fr["w"] * 0.95
    row = dict(key=fr["key"], depth_over_opening=round(fr["t"] / op, 2), applies_above_hz=round(C / op),
               open_fraction_and_db={ang: (round(max(1 - fr["t"] / op * math.tan(math.radians(ang)), 0), 2),
                                           round(10 * math.log10(max(1 - fr["t"] / op * math.tan(math.radians(ang)), 1e-3)), 1)) for ang in (0, 15, 27.5, 35)})
    los.append(row); print(row)
res["horn_line_of_sight"] = los
print("depth/opening that keeps the 35 degree edge loss under 1 dB:", round((1 - 10 ** -0.1) / math.tan(math.radians(35)), 2))

# ---------------------------------------------------------------- H. clearances
print("\n=== H. CLEARANCE [D]/[E] ===")
clr = dict(sub_21SW152=dict(xmax_mm=15, xvar_mm=16, surround_above_flange_mm_E=15, overshoot_peak_mm_E=30, min_grille_gap_from_baffle_mm=50),
           lowmid_12NW100=dict(xmax_mm=9, xvar_mm=10, surround_above_flange_mm_E=10, overshoot_peak_mm_E=18, min_grille_gap_from_baffle_mm=30))
print(clr); res["clearance"] = clr

# ---------------------------------------------------------------- chart data
chart = {
    "meta": {"date": "2026-12-09", "note": "All curves computed (label S), nothing measured. Insertion loss is for a plane wave at normal incidence; "
             "above model_valid_to_hz the value is a geometric shadow estimate (label E) and real grilles show +-1 to 3 dB ripple there.",
             "script": "scripts/followup4/grille/grille_models.py"},
    "insertion_loss": {"x_label": "Frequency (Hz)", "y_label": "Level lost through the front (dB)", "freq_hz": [round(float(f), 1) for f in FREQ], "series": []},
    "cavity_resonance": {"x_label": "Gap between baffle and front (mm)", "y_label": "Cavity resonance (Hz)", "gap_mm": [g * 1e3 for g in GAPS],
                         "bands_hz": {"sub": [25, 120], "low_mid": [100, 400], "horn": [400, 18000]}, "series": []},
    "rules": [],
}
for fr in FRONTS:
    disp, fv, geo = il_display(fr)
    chart["insertion_loss"]["series"].append(dict(key=fr["key"], name=fr["name"], open_area_pct=round(fr["sigma"] * 100), depth_mm=round(fr["t"] * 1e3, 1),
                                                  pitch_mm=round(fr["pitch"] * 1e3, 1), model_valid_to_hz=round(fv), il_db=[round(v, 2) for v in disp]))
chart["insertion_loss"]["series"].append(dict(key="fabric", name=FABRIC["name"], open_area_pct=None, depth_mm=0.5, pitch_mm=None, model_valid_to_hz=20000,
                                              il_db=[round(fab_il, 2)] * len(FREQ)))
for cset in cav:
    chart["cavity_resonance"]["series"].append(dict(name=f'{cset["family"]}, {cset["open_area_pct"]} % open', family=cset["family"], open_area_pct=cset["open_area_pct"], f_hz=cset["f_hz"]))
chart["rules"] = [
    dict(item="Open area", sub="60 % or more over the cone", low_mid="50 % or more", horn="60 % or more, thin sheet", why="Keeps loss under 0.5 dB and hole air speed low"),
    dict(item="Bar / sheet depth", sub="any depth if 60 % open; bars 12 mm or thicker, rounded", low_mid="up to 40 mm", horn="3 mm or less (depth under 0.3 x opening); no deep bars", why="Deep cells shadow the edges of the horn coverage above about 9 kHz and ripple the treble"),
    dict(item="Cell or slat pitch", sub="any", low_mid="any", horn="25 mm or less (grating lobes above c/pitch)", why="50 mm cells scatter above about 4-7 kHz off axis"),
    dict(item="Gap baffle to front", sub="50 mm or more from baffle face", low_mid="30 mm or more", horn="5-10 mm off the mouth flange, or flush", why="Cone travel plus surround; lets the air spread"),
    dict(item="Port mouth", sub="NO bars or mesh across the slot port; leave it open", low_mid="keep ports open or 80 % open", horn="-", why="17 m/s in the port becomes about 23 m/s in the holes of a 58 % grille: wind noise, -1.1 to -1.7 dB at 28-34 Hz, 20 % more cone travel at 34 Hz"),
    dict(item="Sealed frame around gap", sub="fine if 50 % open or more", low_mid="fine if 50 % open or more", horn="-", why="Cavity resonance stays above 1 kHz; below 25 % open with a deep gap it drops into the band"),
    dict(item="Fixing", sub="screws every 150-200 mm, on a continuous 3 mm EPDM gasket", low_mid="same", horn="same, or frame bonded", why="A 0.7 m sheet has its first resonance at 10-70 Hz; short spans push it above 400 Hz"),
    dict(item="Backing", sub="none, or 5-10 mm open-cell foam (not over the port)", low_mid="thin foam or cloth OK", horn="thin acoustic cloth only; foam costs 0.5-1.5 dB of top treble", why="Hides the drivers behind large cells"),
    dict(item="Waveguide / flare", sub="does nothing below 400 Hz at this size", low_mid="does nothing below 400 Hz; costs box volume", horn="already has one (the ME464)", why="A 0.70 m mouth controls 90 degrees only above about 400 Hz"),
]
res["chart_rules_count"] = len(chart["rules"])
json.dump(res, open("results.json", "w"), indent=1)
json.dump(chart, open("chart_data.json", "w"), indent=1)
print("\nwrote results.json, chart_data.json")
