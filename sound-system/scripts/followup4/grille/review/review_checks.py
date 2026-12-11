"""Adversarial review of report 27 (grilles / waveguides). 2026-12-09. Nothing measured.
All outputs are [S] computed here unless marked. Independent re-derivations; the specialist's module is imported
ONLY in section B2 (to re-reference their own low-mid cases) and it is imported from a temp copy so that none of
their files are overwritten.
Run: uv run --with numpy --with scipy python3 review_checks.py > review_checks_output.txt
"""
import math, cmath, os, sys, io, contextlib, shutil, tempfile, json
import numpy as np
from scipy.special import j1, struve
RHO, C = 1.204, 343.0; Z0 = RHO * C
out = {}

print("== A. hex open area and plane-wave insertion loss, own lumped formula ==")
flat, web = 0.038, 0.012; p = flat + web; sig = (flat / p) ** 2
print(f"hex 38/12: open area = (flat/pitch)^2 = {sig:.3f}; +-1 px on a 30/39.5 px reading -> {(29/39.5)**2:.2f}..{(31/39.5)**2:.2f}")
def fok(x): return 1 - 1.4092*x + 0.33818*x**3 + 0.06793*x**5 - 0.02287*x**6 + 0.03015*x**7 - 0.01641*x**8
d_eq = flat * math.sqrt(2 * math.sqrt(3) / math.pi)
for lab, xi in (("xi=sqrt(sigma) (Fok/Melling convention)", math.sqrt(sig)), ("xi=sqrt(sigma/0.9069) (specialist)", math.sqrt(sig / 0.9069))):
    te = 0.003 + 0.85 * d_eq * fok(xi)
    il = {f: 10 * math.log10(1 + (2 * math.pi * f * RHO * te / sig / (2 * Z0)) ** 2) for f in (100, 400, 1000, 4000)}
    print(f"  {lab}: t_eff {te*1e3:.1f} mm, IL dB", {k: round(v, 3) for k, v in il.items()})
    out["il_hex_" + lab[:9]] = il
print(f"  above c/pitch = {C/p:.0f} Hz: energy through = sigma -> {-10*math.log10(sig):.1f} dB; but ON-AXIS (zero diffraction order) amplitude = sigma -> {-20*math.log10(sig):.1f} dB")
print(f"  same limits for 63 % small hex: {-10*math.log10(0.63):.1f} / {-20*math.log10(0.63):.1f} dB, but only above c/pitch = {C/0.024:.0f} Hz (19+5 mm) or {C/0.015:.0f} Hz (12+3 mm)")

print("\n== B1. Helmholtz cavity spot checks ==")
def fh(s, g, te): return C / (2 * math.pi) * math.sqrt(s / (g * te))
print("  deep bars 25 %/100 mm gap, t_eff 46.1 mm:", round(fh(0.25, 0.10, 0.0461)), "Hz ; NNNN hex 58 %, t_eff 5.2 mm, 30 mm gap:", round(fh(0.58, 0.03, 0.0052)), "Hz; 300 mm gap:", round(fh(0.58, 0.30, 0.0052)), "Hz")
print("  deep bars 5 %/300 mm gap (in chart_data.json, not in the report table), t_eff 43.2 mm:", round(fh(0.05, 0.30, 0.0432)), "Hz  -> inside the sub band")

print("\n== B2. low-mid grille cases re-referenced to 'same frame without grille' (what the report text says was done) ==")
src = os.path.dirname(os.path.abspath(__file__)) + "/../grille_models.py"
tmp = tempfile.mkdtemp(); shutil.copy(src, tmp + "/grille_models.py"); cwd = os.getcwd(); os.chdir(tmp); sys.path.insert(0, tmp)
with contextlib.redirect_stdout(io.StringIO()):
    import grille_models as g
os.chdir(cwd)
FF = np.geomspace(100, 400, 400)
def rel(segs, S, front, ref_segs):
    a = g.front_gain(segs, S, FF, front, S); b = g.front_gain(ref_segs, S, FF)
    d = a - b; i = int(np.argmax(np.abs(d))); return float(d.min()), float(d.max()), float(FF[i])
cases = [("LM1 hex 3 mm 58 %, 30 mm gap", g.hexthin, 0.03), ("LM2 perf steel 51 %", g.perf, 0.03), ("LM3 hex 18 mm ply", g.hexply, 0.03), ("LM4 FRP grating", g.frp, 0.03),
         ("LM5 slats 50 %", g.slat50, 0.03), ("LM6 slats 25 %, 30 mm", g.slat25, 0.03), ("LM7 slats 25 %, 100 mm", g.slat25, 0.10), ("LM8 slats 10 %, 100 mm", g.s10, 0.10)]
out["lowmid_rereferenced"] = {}
for nm, fr, gap in cases:
    segs = [g.cone12, (g.Sface, gap)]
    lo, hi, fx = rel(segs, g.Sface, fr, segs)
    absg = g.front_gain(segs, g.Sface, FF, fr, g.Sface)
    print(f"  {nm:28s} report (vs flush cone, NOT vs frame): {absg.min():+.2f}..{absg.max():+.2f} dB | truly vs same frame: {lo:+.2f}..{hi:+.2f} dB (largest at {fx:.0f} Hz)")
    out["lowmid_rereferenced"][nm] = dict(report_min=round(float(absg.min()), 2), report_max=round(float(absg.max()), 2), vs_frame_min=round(lo, 2), vs_frame_max=round(hi, 2))

print("\n== B3. own independent 1-D check of the 150 mm open recess (0.62 x 0.34 m) at 240 Hz ==")
def zrad(S, f):
    a = math.sqrt(S / math.pi); x = 2 * 2 * math.pi * f / C * a
    return Z0 / S * ((1 - 2 * j1(x) / x) + 1j * 2 * struve(1, x) / x)
S = 0.62 * 0.34
for f in (200, 240, 315):
    k = 2 * math.pi * f / C; zr = zrad(S, f) / (Z0 / S)
    gain = -20 * math.log10(abs(math.cos(k * 0.15) + 1j * zr * math.sin(k * 0.15)))
    print(f"  {f} Hz: duct-only gain {gain:+.1f} dB (specialist, incl. cone cavity and flush reference: +5.2/+6.1/+3.3)")
print("  depth/width of that recess = 0.15/0.62 = 0.24 -> not a duct; the radiation end-correction (0.85a = %.2f m) is longer than the recess itself. Treat the dB as an upper bound, like the 30 mm frame." % (0.85 * math.sqrt(S / math.pi)))
print("  low-mid box volume budget: outer 0.70 x 0.72 x 0.42 m, 18 mm ply -> inner %.0f L gross vs 110 L net needed" % ((0.70 - .036) * (0.72 - .036) * (0.42 - .036) * 1e3))

print("\n== C. grille across the sub port: own vented-box model (independent code) ==")
def box(V, f, zeta=0.0, zeta0=0.0, QL=7.0):
    Fs, Re, Bl, Mms, Qms, Sd, Le = 32.0, 3.3, 32.5, 0.460, 7.0, 0.168, 1.5e-3      # [D] bcspeakers.com 21SW152-4 (fetched 2026-12-09)
    Vb, Sp, Fb = 0.300, 0.604 * 0.177, 34.0
    w = 2 * math.pi * f; s = 1j * w
    Cms = 1 / ((2 * math.pi * Fs) ** 2 * Mms); Rms = 2 * math.pi * Fs * Mms / Qms
    Cab = Vb / (RHO * C * C); Map = 1 / ((2 * math.pi * Fb) ** 2 * Cab); Ral = QL / (2 * math.pi * Fb * Cab)
    u = 5.0
    for _ in range(500):
        Rp = 8 / (3 * math.pi) * (zeta + zeta0) * RHO * u / 2 / Sp + w * Map / 50
        Zbox = 1 / (s * Cab + 1 / Ral + 1 / (s * Map + Rp))
        v = (Bl * V * math.sqrt(2) / (Re + s * Le)) / (Rms + s * Mms + 1 / (s * Cms) + Bl * Bl / (Re + s * Le) + Sd * Sd * Zbox)
        pb = -Sd * v * Zbox; Up = pb / (s * Map + Rp); un = abs(Up) / Sp
        if abs(un - u) < 1e-7: break
        u = 0.5 * (u + un)
    U = Sd * v + Up + pb / Ral
    return 20 * math.log10(abs(s * RHO * U / (2 * math.pi)) / math.sqrt(2) / 2e-5), abs(v) / w * 1e3, abs(Up) / Sp
def zeta_idel(s): return (0.707 * (1 - s) ** 0.375 + 1 - s) ** 2 / s ** 2
print("  control 90 V:", {f: tuple(round(x, 1) for x in box(90, f)) for f in (30, 32, 34, 35, 40, 50)}, "(SPL dB, cone mm pk, port m/s pk)")
print("  README: 123.6/128.6/128.3/126.6 dB at 30/35/40/50 Hz, port 16.6-17.3 m/s")
out["port"] = {}
for lab, kw in (("as specialist (zeta0=0, QL=7)", {}), ("open port already has exit loss zeta0=1 [E]", dict(zeta0=1.0)), ("QL=15 (tight box)", dict(QL=15.0)),
                ("zeta -30 %", dict(scale=0.7)), ("zeta +30 %", dict(scale=1.3))):
    sc = kw.pop("scale", 1.0)
    for s_open in (0.58, 0.80, 0.90):
        d = {}
        for f in (28, 30, 34, 40):
            a = box(90, f, 0.0, **kw); b = box(90, f, sc * zeta_idel(s_open), **kw); d[f] = round(b[0] - a[0], 2)
        a34 = box(90, 34, 0.0, **kw); b34 = box(90, 34, sc * zeta_idel(s_open), **kw); b30 = box(90, 30, sc * zeta_idel(s_open), **kw)
        print(f"  {lab:44s} open {s_open:.2f}: dSPL {d} | x34 {a34[1]:.1f}->{b34[1]:.1f} mm | hole speed 30 Hz {b30[2]/s_open:.1f} m/s")
        out["port"][f"{lab}|{s_open}"] = d
d30 = {f: round(box(30, f, zeta_idel(0.58))[0] - box(30, f)[0], 2) for f in (28, 30, 34, 40)}
print("  30 V, 58 %:", d30)
print("  one 12 mm round bar across the 177 mm slot height: blockage %.0f %% -> %.0f %% open; Strouhal tone 0.2*17/0.012 = %.0f Hz (the report's own whistle formula applies to the bar it recommends)" % (12 / 177 * 100, 100 - 12 / 177 * 100, 0.2 * 17 / 0.012))
print("  peak air displacement in the port at 30 Hz, 16 m/s: %.0f mm (>> 38 mm cell, quasi-steady loss coefficient is reasonable at full power)" % (16 / (2 * math.pi * 30) * 1e3))

print("\n== D. cone-side air speed ==")
v = 2 * math.pi * 40 * 0.015
print(f"  40 Hz / 15 mm: cone {v:.2f} m/s; tight grille 70/58/25 %: {v/0.7:.1f}/{v/0.58:.1f}/{v/0.25:.1f} m/s; spread over 0.66x0.70 m: x{0.66*0.70/0.168:.2f} lower")

print("\n== E. grille panel resonance: simply-supported (specialist) vs point-fixed (what screws actually give) ==")
def f_plate(E, rho, h, nu, a, b, s=0.58, lam=None):
    D = E * (1 - s) ** 1.5 * h ** 3 / (12 * (1 - nu ** 2)); mu = rho * h * (1 - s)
    if lam is None: return math.pi / 2 * math.sqrt(D / mu) * (1 / a ** 2 + 1 / b ** 2)
    return lam / (2 * math.pi * a * a) * math.sqrt(D / mu)
out["panel"] = {}
for nm, E, rho, h, nu in (("steel 1.5 mm", 2e11, 7850, .0015, .3), ("steel 3 mm", 2e11, 7850, .003, .3), ("ply 12 mm", 9e9, 680, .012, .3), ("ply 18 mm", 9e9, 680, .018, .3)):
    row = {"whole sub front, edges simply supported": round(f_plate(E, rho, h, nu, .70, .75), 1)}
    for a in (0.20, 0.15):
        row[f"fixings {int(a*1e3)} mm: specialist (line support, 19.74)"] = round(f_plate(E, rho, h, nu, a, a))
        row[f"fixings {int(a*1e3)} mm: point supports, cylindrical mode (9.87)"] = round(f_plate(E, rho, h, nu, a, a, lam=math.pi ** 2))
        row[f"fixings {int(a*1e3)} mm: corner-point-supported square (7.12)"] = round(f_plate(E, rho, h, nu, a, a, lam=7.12))
    print(" ", nm, row); out["panel"][nm] = row
print("  (frequency parameters: SS square 19.74; plate on a square grid of point supports has a cylindrical-bending mode sin(pi x/a) at pi^2 = 9.87; corner-supported free square 7.12 - Leissa, Vibration of Plates)")

print("\n== F. directivity ==")
for f in (315, 400, 500):
    x = 0.6034 * (C / f) / 0.70
    print(f"  uniform 0.70 m line, {f} Hz: -6 dB beamwidth {'all round' if x >= 1 else round(2*math.degrees(math.asin(x)))}")
print(f"  Keele f = 25400/(angle*width m): 90 deg, 0.70 m -> {25400/(90*0.70):.0f} Hz; 90 deg to 100 Hz needs {25400/9000:.2f} m")

print("\n== G. clearance budget, sub ==")
print("  [D] flange+gasket 16 mm, Xmax 15, Xvar 16 mm. Front-mounted driver: flange face sits 16 mm proud of the baffle (unless rebated).")
print("  cone/surround forward reach from baffle face ~ 16 (flange) + ~10 (roll above flange [E]) + 16..30 (travel) = 42..56 mm -> a 50 mm gap from the BAFFLE face has 0-8 mm margin at 30 mm overshoot; measure from the flange face instead.")

print("\n== H. NNNN Gage 125 grille (the report says it has none) ==")
print("  render Gage125_front_pair.png: body 390 px = 412 mm [D] -> 1.06 mm/px; ~27 hex holes across ~370 px -> pitch ~14 mm, holes ~10-11 mm, webs ~3-4 mm -> open ~%.0f..%.0f %% [E, +-15 %%]; denser/thinner webs over the driver centre" % ((10/14)**2*100, (11/14)**2*100))
json.dump(out, open(os.path.dirname(os.path.abspath(__file__)) + "/review_checks.json", "w"), indent=1)
