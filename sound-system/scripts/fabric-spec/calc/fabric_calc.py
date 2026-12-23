#!/usr/bin/env python3
"""Fabric-skin physics for a brand-neutral specification template.
Author: Claude Fable 5.2 (calc role), 2026-12-23.  Run: python3 fabric_calc.py
Writes results.txt and chart_data.json beside this file.

(A) loudspeaker cover: limp porous sheet, Zs = Rs || j*w*m, plane wave, air both sides.
    IL = 20 log10 |1 + Zs/(2 rho c)|.
(B) absorber facing: Miki (1990) equivalent fluid, bulk-reacting, transfer matrix,
    facing Zs in series at the surface; normal incidence and Paris diffuse (0-90 deg).
    JCA (project parameter rules) as a second model for the project wall.
(C) Rs -> air permeability, linear flow v = dp/Rs.
"""
import json, math, os
import numpy as np

RHO, C0 = 1.204, 343.0
Z0 = RHO * C0                      # 413 Pa.s/m
ETA, GAMMA, PR, P0 = 1.82e-5, 1.4, 0.71, 101325.0
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
chart = {}
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

RS_A = [10, 25, 50, 100, 200, 400, 1000]
RS_B = [0, 25, 50, 100, 200, 400, 1000]
MASSES = [0.1, 0.2, 0.3, 0.4]

def zsheet(f, Rs, m):
    """Limp porous sheet: flow resistance in parallel with mass reactance."""
    w = 2 * np.pi * np.asarray(f, float)
    zm = 1j * w * m
    if Rs == 0: return np.zeros_like(zm)
    if math.isinf(Rs): return zm
    return Rs * zm / (Rs + zm)

def il_db(f, Rs, m):
    return 20 * np.log10(np.abs(1 + zsheet(f, Rs, m) / (2 * Z0)))

# ---------------------------------------------------------------- (A)
P("=" * 78); P("(A) LOUDSPEAKER COVER - insertion loss, plane wave, Zs = Rs || jwm"); P("=" * 78)
P(f"rho={RHO} c={C0} rho*c={Z0:.1f} Pa.s/m")
P("\nCONTROL A1: Rs -> 0 gives 0 dB:", np.max(np.abs(il_db([20, 1000, 20000], 0, 0.3))))
fchk = np.array([100., 1000., 10000.])
ml = 20 * np.log10(np.abs(1 + 1j * 2 * np.pi * fchk * 0.3 / (2 * Z0)))
P("CONTROL A2: impervious (Rs=inf), m=0.3 kg/m2 vs normal-incidence mass law 20log|1+jwm/2rc|:")
P("   f      model    mass-law"); 
for f, a, b in zip(fchk, il_db(fchk, math.inf, 0.3), ml): P(f"  {f:6.0f} {a:8.3f} {b:8.3f}")
P("CONTROL A3: m -> inf (cloth clamped) gives 20log(1+Rs/2rc) at all f:",
  [round(float(il_db([1000], r, 1e9)[0]), 3) for r in RS_A], "vs",
  [round(20 * math.log10(1 + r / (2 * Z0)), 3) for r in RS_A])

fA = [20, 31.5, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]
for m in MASSES:
    P(f"\nInsertion loss dB, m = {m*1000:.0f} g/m2")
    P("  Rs\\f " + "".join(f"{f:>8g}" for f in fA) + "   clamped-limit")
    for Rs in RS_A:
        P(f"  {Rs:5d} " + "".join(f"{v:8.2f}" for v in il_db(fA, Rs, m)) + f"   {20*math.log10(1+Rs/(2*Z0)):8.2f}")
fl = np.logspace(math.log10(20), math.log10(20000), 121)
chart["A_insertion_loss"] = {"f_Hz": fl.round(1).tolist(),
    "curves": {f"Rs{Rs}_m{int(m*1000)}": il_db(fl, Rs, m).round(3).tolist() for Rs in RS_A for m in MASSES}}

P("\nRs limit for a given maximum loss (high-frequency / clamped asymptote, Rs = 2*rho*c*(10^(L/20)-1)):")
for L in (0.25, 0.5, 1.0, 2.0, 3.0):
    P(f"  loss <= {L:4.2f} dB  ->  Rs <= {2*Z0*(10**(L/20)-1):6.1f} Pa.s/m")
P("\nFrequency above which the cloth stops moving with the air, f_t = Rs/(2 pi m) [Hz]:")
P("  Rs\\m  " + "".join(f"{int(m*1000):>7d}g" for m in MASSES))
for Rs in RS_A: P(f"  {Rs:5d} " + "".join(f"{Rs/(2*math.pi*m):8.0f}" for m in MASSES))
P("\nReflection back to the source |R| = |Zs/(2rc+Zs)| (clamped limit) and worst-case comb ripple")
P("if all of it returns from a rigid baffle, +-20log(1+-|R|):")
for Rs in RS_A:
    R = Rs / (2 * Z0 + Rs)
    P(f"  Rs {Rs:5d}: |R| = {R:.3f}  ripple +{20*math.log10(1+R):.2f} / {20*math.log10(1-R):.2f} dB")

# particle velocity at the horn level
P("\nParticle velocity for the horn: 130 dB peak at 1 m -> p_pk = 2e-5*10^(130/20) =",
  f"{2e-5*10**6.5:.1f} Pa; u = p/rho c = {2e-5*10**6.5/Z0*1000:.0f} mm/s peak at 1 m.")
for r in (0.1, 0.2, 0.3):
    P(f"   at {r} m (1/r, far-field scaling, upper bound near the mouth): {2e-5*10**6.5/Z0/r:.2f} m/s")

# ---- vented sub: port and cone behind cloth (lumped, linear; same form as scripts/vent.py)
P("\n--- Vented sub with cloth over the port / over the cone (lumped model as scripts/vent.py)")
drv = dict(Fs=32, Re=3.3, Qes=0.31, Qms=7.0, Vas=200e-3, Sd=0.168, Bl=32.5, Mms=0.460, Le=1.5e-3)
Vb, Fb, Sp, QL, V = 0.300, 34.0, 0.1156, 10.0, 90.0
P(f"driver 21SW152-4 (params from scripts/vent.py), Vb={Vb*1e3:.0f} L, fb={Fb} Hz, port area {Sp} m2, QL={QL}, {V} V rms")
def sub(f, Rs_port=0.0, Rs_cone=0.0, S_cone_cloth=None):
    d = drv; w = 2 * math.pi * f
    Cms = d["Vas"] / (RHO * C0**2 * d["Sd"]**2); Rms = 2 * math.pi * d["Fs"] * d["Mms"] / d["Qms"]
    Ze = d["Re"] + 1j * w * d["Le"] * 0.5
    Cab = Vb / (RHO * C0**2); Map = 1 / ((2 * math.pi * Fb)**2 * Cab); Ral = QL * 2 * math.pi * Fb * Map
    Zd = (d["Bl"]**2 / Ze + Rms + 1j * w * d["Mms"] + 1 / (1j * w * Cms)) / d["Sd"]**2
    if Rs_cone: Zd += Rs_cone / (S_cone_cloth or d["Sd"])       # cloth clamped, area S
    Zport = 1j * w * Map + Rs_port / Sp                          # cloth clamped across the mouth
    Zb = 1 / (1j * w * Cab + 1 / Zport + 1 / Ral)
    Ud = (V * d["Bl"] / (Ze * d["Sd"])) / (Zd + Zb); Pb = Ud * Zb
    Up = Pb / Zport
    Urad = Ud - Pb * 1j * w * Cab - Pb / Ral
    spl = 20 * math.log10(RHO * w * abs(Urad) / (2 * math.pi) / 2e-5)
    return spl, abs(Up) / Sp * math.sqrt(2), abs(Ud) / (w * d["Sd"]) * math.sqrt(2) * 1e3, abs(Ud)/d["Sd"]*math.sqrt(2), Map
fS = [28, 30, 34, 40, 50, 63, 80, 100]
base = {f: sub(f) for f in fS}
Map = base[34][4]
P("CONTROL A4 (baseline, no cloth): peak port speed m/s",
  {f: round(base[f][1], 1) for f in fS}, "(project record: 17.0-17.7 m/s at a true 90 V)")
P("  cone peak excursion mm", {f: round(base[f][2], 1) for f in fS}, " cone peak velocity m/s", {f: round(base[f][3], 2) for f in fS})
P(f"  port mass reactance per unit area at fb: w*Map*Sp = {2*math.pi*Fb*Map*Sp:.0f} Pa.s/m  -> Q_cloth = that / Rs")
P("\nCloth ACROSS THE PORT MOUTH (clamped, linear Rs): level change dB vs no cloth; peak port speed; static dp = Rs*u; power in cloth")
P("  Rs    Qcloth " + "".join(f"  dB@{f:<4g}" for f in fS) + "  u_pk@30  dp=Rs*u_pk  P_cloth@30 W")
port_rows = []
for Rs in (2, 5, 10, 25, 50, 100, 200):
    r = {f: sub(f, Rs_port=Rs) for f in fS}
    u = r[30][1]
    P(f"  {Rs:4d} {2*math.pi*Fb*Map*Sp/Rs:7.1f} " + "".join(f"{r[f][0]-base[f][0]:9.2f}" for f in fS)
      + f"  {u:7.1f}  {Rs*u:9.0f} Pa  {0.5*Rs*u*u*Sp:9.0f}")
    port_rows.append({"Rs": Rs, "dB": {str(f): round(r[f][0] - base[f][0], 2) for f in fS}, "u_pk_30": round(u, 1)})
chart["A_port_cloth"] = port_rows
ub = base[30][1]
P(f"  uncovered: u_pk@30 = {ub:.1f} m/s; dynamic pressure 0.5*rho*u^2 = {0.5*RHO*ub**2:.0f} Pa (adds a quadratic loss K*this, K~1-10 for 30-50 % open cloth, not modelled)")
P(f"  air stroke at the port at 30 Hz: +-{ub/(2*math.pi*30)*1000:.0f} mm - a cloth cannot ride with it, so 'clamped' is the right limit here")
P("\nCloth IN FRONT OF THE CONE (clamped, area = cone area Sd, worst case): level change dB")
P("  Rs   " + "".join(f"  dB@{f:<4g}" for f in fS) + "   dp=Rs*u_cone,pk@30")
cone_rows = []
for Rs in (10, 25, 50, 100, 200, 400, 1000):
    r = {f: sub(f, Rs_cone=Rs) for f in fS}
    P(f"  {Rs:4d} " + "".join(f"{r[f][0]-base[f][0]:9.2f}" for f in fS) + f"   {Rs*r[30][3]:7.0f} Pa")
    cone_rows.append({"Rs": Rs, "dB": {str(f): round(r[f][0] - base[f][0], 2) for f in fS}})
chart["A_cone_cloth"] = cone_rows
P("  (same with the cloth spread over 4x the cone area, e.g. a full cabinet front: divide Rs by 4)")

# ---------------------------------------------------------------- (B)
P("\n" + "=" * 78); P("(B) ABSORBER FACING - Miki model, bulk-reacting TMM, rigid backing"); P("=" * 78)
def miki(f, sigma):
    X = f / sigma
    Zc = Z0 * (1 + 0.070 * X**-0.632 - 1j * 0.107 * X**-0.632)
    k = 2 * np.pi * f / C0 * (1 + 0.109 * X**-0.618 - 1j * 0.160 * X**-0.618)
    return Zc, k
def jca(f, sigma, rho_bulk):
    """Project rules (room-acoustics/docs/decisions.md): phi=1-rho/2600, a_inf=1 (1.05 >= 90),
    Lambda=sqrt(8 a eta/(sigma phi)), Lambda'=2 Lambda. exp(+jwt)."""
    w = 2 * np.pi * f; phi = 1 - rho_bulk / 2600; a = 1.05 if rho_bulk >= 90 else 1.0
    L = math.sqrt(8 * a * ETA / (sigma * phi)); Lp = 2 * L
    rho_e = a * RHO / phi * (1 + sigma * phi / (1j * w * RHO * a) * np.sqrt(1 + 4j * a * a * ETA * RHO * w / (sigma**2 * L**2 * phi**2)))
    K = (GAMMA * P0 / phi) / (GAMMA - (GAMMA - 1) / (1 + 8 * ETA / (1j * Lp**2 * PR * w * RHO) * np.sqrt(1 + 1j * RHO * w * PR * Lp**2 / (16 * ETA))))
    return np.sqrt(rho_e * K), w * np.sqrt(rho_e / K)

def surf_Z(f, theta, layers, backing="rigid", m_back=0.0, model="miki"):
    """layers: list of (d, sigma, rho_bulk) from room side to back. Returns surface impedance (normal)."""
    k0 = 2 * np.pi * f / C0; kt = k0 * math.sin(theta)
    if backing == "rigid": Z = None
    else: Z = 1j * 2 * np.pi * f * m_back + Z0 / math.cos(theta)   # limp plate + air half-space (no bending)
    for d, sigma, rb in reversed(layers):
        Zc, k = miki(f, sigma) if model == "miki" else jca(f, sigma, rb)
        kx = np.sqrt(k * k - kt * kt); kx = np.where(kx.imag > 0, -kx, kx)
        Zl = Zc * k / kx; t = np.tan(kx * d)
        Z = -1j * Zl / t if Z is None else Zl * (Z + 1j * Zl * t) / (Zl + 1j * Z * t)
    return Z
def alpha(f, theta, layers, Rs, m, **kw):
    Z = surf_Z(f, theta, layers, **kw) + zsheet(f, Rs, m)
    ct = math.cos(theta); R = (Z * ct - Z0) / (Z * ct + Z0)
    return 1 - np.abs(R)**2
TH = np.linspace(0, math.pi / 2, 91)[:-1] + math.pi / 360          # midpoints, 1 deg
def alpha_diff(f, layers, Rs, m, **kw):
    num = sum(alpha(f, th, layers, Rs, m, **kw) * math.sin(2 * th) for th in TH)
    return num / sum(math.sin(2 * th) for th in TH)
BANDS = [50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000]
def band_f(fc, n=7): return fc * 2 ** (np.linspace(-1, 1, n) / 6 * (n - 1) / n)
def bands(fun): return np.array([float(np.mean(fun(band_f(fc)))) for fc in BANDS])
def octs(a):  # third-octave energy-mean to octaves 125..4000
    return [float(np.mean(a[BANDS.index(fc) - 1:BANDS.index(fc) + 2])) for fc in (125, 250, 500, 1000, 2000, 4000)]

# controls
P("\nCONTROL B1: thin-layer / no-facing identities")
L0 = [(0.1, 20000, 60)]
P("  Rs=0 facing changes nothing:", float(np.max(np.abs(alpha(np.array([100., 1000.]), 0, L0, 0, 0.3) - alpha(np.array([100., 1000.]), 0, L0, 1e-12, 0.3)))))
P("  two 50 mm layers == one 100 mm layer:", float(np.max(np.abs(alpha(np.array([100., 1000.]), 0.5, [(0.05, 20000, 60)] * 2, 0, 0.3) - alpha(np.array([100., 1000.]), 0.5, L0, 0, 0.3)))))
P("  resistive sheet Rs=rho*c alone, quarter-wave in front of a wall (air gap 0.1 m, f=c/4d=857.5 Hz) -> alpha=1:")
Zgap = -1j * Z0 / math.tan(2 * math.pi * 857.5 / C0 * 0.1) + Z0
P("     alpha =", round(float(1 - abs((Zgap - Z0) / (Zgap + Z0))**2), 6))
P("\nCONTROL B2: bare stone wool vs manufacturer reverberation-room data (ASTM C423, mounting not stated on the sheets)")
P("  flow resistivity from the project's Bies-Hansen estimate (materials.json): 96 kg/m3 -> 53.6k, 128 kg/m3 -> 83.1k Pa.s/m2")
ctrl = [("Rockboard 60, 96 kg/m3, 50.8 mm (TDS 04-2026)", 0.0508, 53600, 96, [0.28, 0.75, 1.11, 1.08, 1.05, 1.07]),
        ("Rockboard 60, 96 kg/m3, 76.2 mm (TDS 04-2026)", 0.0762, 53600, 96, [0.85, 0.96, 1.05, 1.01, 1.04, 0.98]),
        ("Rockboard 60, 96 kg/m3, 101.6 mm (TDS 04-2026)", 0.1016, 53600, 96, [0.88, 0.88, 1.05, 1.06, 1.06, 1.12]),
        ("Rockboard 80, 128 kg/m3, 50.8 mm (TDS 01-2018)", 0.0508, 83100, 128, [0.43, 0.78, 0.90, 0.97, 0.97, 1.00]),
        ("Rockboard 80, 128 kg/m3, 76.2 mm (TDS 01-2018)", 0.0762, 83100, 128, [0.75, 0.82, 0.89, 0.94, 1.00, 1.00])]
chart["B_control"] = []
for name, d, s, rb, meas in ctrl:
    lay = [(d, s, rb)]
    dm = octs(bands(lambda f: alpha_diff(f, lay, 0, 0.3)))
    dj = octs(bands(lambda f: alpha_diff(f, lay, 0, 0.3, model="jca")))
    nm = octs(bands(lambda f: alpha(f, 0, lay, 0, 0.3)))
    P(f"  {name}")
    P("     octave          125   250   500    1k    2k    4k")
    P("     measured      " + "".join(f"{v:6.2f}" for v in meas))
    P("     Miki diffuse  " + "".join(f"{v:6.2f}" for v in dm))
    P("     JCA  diffuse  " + "".join(f"{v:6.2f}" for v in dj))
    P("     Miki normal   " + "".join(f"{v:6.2f}" for v in nm))
    chart["B_control"].append({"name": name, "measured": meas, "miki_diffuse": [round(v, 3) for v in dm], "jca_diffuse": [round(v, 3) for v in dj], "miki_normal": [round(v, 3) for v in nm]})

# grid
P("\nGRID: thickness 50/100/150 mm x flow resistivity 10/20/40 kPa.s/m2, rigid backing, facing m = 300 g/m2")
hdr = "   Rs  " + "".join(f"{b:>6g}" for b in BANDS)
grid = {}
summary = []
def run_case(tag, layers, m=0.3, **kw):
    res = {"bands": BANDS}
    for mode in ("diffuse", "normal"):
        fn = (lambda f, Rs: alpha_diff(f, layers, Rs, m, **kw)) if mode == "diffuse" else (lambda f, Rs: alpha(f, 0, layers, Rs, m, **kw))
        a0 = bands(lambda f: fn(f, 0))
        res[mode] = {"bare": a0.round(3).tolist(), "delta": {}}
        P(f"\n  {tag} - {mode} incidence"); P(hdr)
        P("  bare " + "".join(f"{v:6.2f}" for v in a0))
        for Rs in RS_B[1:]:
            dlt = bands(lambda f: fn(f, Rs)) - a0
            res[mode]["delta"][str(Rs)] = dlt.round(3).tolist()
            P(f"  {Rs:4d} " + "".join(f"{v:+6.2f}" for v in dlt))
            summary.append((tag, mode, Rs, float(dlt.min()), BANDS[int(dlt.argmin())], float(dlt.max()), BANDS[int(dlt.argmax())],
                            float(dlt[:BANDS.index(250) + 1].mean()), float(dlt[BANDS.index(2000):].mean())))
    grid[tag] = res
for d in (0.05, 0.10, 0.15):
    for s in (10000, 20000, 40000):
        run_case(f"{int(d*1000)} mm, {s//1000} kPa.s/m2", [(d, s, 60)])

P("\n" + "-" * 78)
P("PROJECT WALL (room-acoustics/data/walls/'30x200|160x25 winner.json'): 200 mm 30 kg/m3 (9.0k) + 25 mm 160 kg/m3 (117.1k)")
P("  + 9 mm plywood 600 kg/m3 = 5.4 kg/m2 treated as a limp plate with air behind (bending ignored); Miki and JCA")
PW = [(0.2, 9000, 30), (0.025, 117100, 160)]
run_case("PROJECT 30Kx200+160Kx25+ply9 (Miki)", PW, backing="plate", m_back=5.4)
run_case("PROJECT 30Kx200+160Kx25+ply9 (JCA)", PW, backing="plate", m_back=5.4, model="jca")
PW2 = [(0.2, 14000, 40), (0.025, 117100, 160)]
run_case("PROJECT-B 40Kx200+160Kx25+ply9 (Miki)", PW2, backing="plate", m_back=5.4)
chart["B_grid"] = grid

P("\n" + "-" * 78)
P("SUMMARY (m = 300 g/m2): worst band loss, best band gain, mean change 50-250 Hz, mean change 2-8 kHz")
P(f"  {'case':42s} {'inc':8s} {'Rs':>5s} {'worst':>7s} {'@Hz':>6s} {'best':>7s} {'@Hz':>6s} {'bass':>7s} {'treble':>7s}")
for t, mo, Rs, mn, fmn, mx, fmx, lo, hi in summary:
    P(f"  {t:42s} {mo:8s} {Rs:5d} {mn:+7.3f} {fmn:6g} {mx:+7.3f} {fmx:6g} {lo:+7.3f} {hi:+7.3f}")

P("\nLargest Rs (fine sweep, m=300 g/m2) for which no third-octave band 50 Hz-8 kHz loses more than 0.05 / 0.02 / 0.10:")
fine = [10, 25, 50, 75, 100, 125, 150, 175, 200, 250, 300, 350, 400, 500, 600, 800, 1000, 1500, 2000]
thr_tab = {}
def thresholds(tag, layers, **kw):
    row = {}
    for mode in ("diffuse", "normal"):
        fn = (lambda f, Rs: alpha_diff(f, layers, Rs, 0.3, **kw)) if mode == "diffuse" else (lambda f, Rs: alpha(f, 0, layers, Rs, 0.3, **kw))
        a0 = bands(lambda f: fn(f, 0)); worst = {}
        for Rs in fine: worst[Rs] = float((bands(lambda f: fn(f, Rs)) - a0).min())
        row[mode] = {str(t): max([r for r in fine if all(worst[q] >= -t for q in fine if q <= r)] or [0]) for t in (0.02, 0.05, 0.10)}
        row[mode + "_worst"] = {str(r): round(worst[r], 3) for r in fine}
    thr_tab[tag] = row
    P(f"  {tag:42s} diffuse: 0.02->{row['diffuse']['0.02']:>5}  0.05->{row['diffuse']['0.05']:>5}  0.10->{row['diffuse']['0.1']:>5}"
      f"   | normal: 0.02->{row['normal']['0.02']:>5}  0.05->{row['normal']['0.05']:>5}  0.10->{row['normal']['0.1']:>5}")
for d in (0.05, 0.10, 0.15):
    for s in (10000, 20000, 40000):
        thresholds(f"{int(d*1000)} mm, {s//1000} kPa.s/m2", [(d, s, 60)])
thresholds("PROJECT 30Kx200+160Kx25+ply9 (Miki)", PW, backing="plate", m_back=5.4)
thresholds("PROJECT 30Kx200+160Kx25+ply9 (JCA)", PW, backing="plate", m_back=5.4, model="jca")
thresholds("PROJECT-B 40Kx200+160Kx25+ply9 (Miki)", PW2, backing="plate", m_back=5.4)
chart["B_thresholds"] = thr_tab

P("\nMASS SENSITIVITY (diffuse, 100 mm 20 kPa.s/m2 and project wall): change vs bare at selected bands")
sel = [50, 63, 100, 125, 250, 500, 1000, 4000, 8000]
masssens = {}
for tag, lay, kw in (("100 mm 20k", [(0.1, 20000, 60)], {}), ("PROJECT (Miki)", PW, dict(backing="plate", m_back=5.4))):
    a0 = np.array([float(np.mean(alpha_diff(band_f(fc), lay, 0, 0.3, **kw))) for fc in sel])
    P(f"  {tag}:  bands " + "".join(f"{b:>7g}" for b in sel))
    for Rs in (100, 400, 1000):
        for m in MASSES + [1e6]:
            dl = np.array([float(np.mean(alpha_diff(band_f(fc), lay, Rs, m, **kw))) for fc in sel]) - a0
            lab = "clamped" if m > 1e3 else f"{int(m*1000)} g"
            P(f"    Rs {Rs:4d} m {lab:>8s} " + "".join(f"{v:+7.3f}" for v in dl))
            masssens[f"{tag}|Rs{Rs}|{lab}"] = dl.round(3).tolist()
chart["B_mass_sensitivity"] = {"bands": sel, "delta": masssens}

# ---------------------------------------------------------------- (C)
P("\n" + "=" * 78); P("(C) Rs -> AIR PERMEABILITY (linear flow, v = dp/Rs)"); P("=" * 78)
P("ISO 9237: mm/s = 1000*dp/Rs (1 mm/s = 1 l/m2/s); ASTM D737: cfm/ft2 = (125/Rs)*196.85; Frazier/20 mmWG: l/m2/s = 1.96e5/Rs")
P(f"  {'Rs Pa.s/m':>10s} {'Rs/rho c':>9s} {'ISO9237@100Pa mm/s = l/m2/s':>28s} {'@200Pa':>9s} {'D737@125Pa cfm/ft2':>19s} {'m3/m2/h @100Pa':>15s} {'IL dB (clamped)':>16s}")
conv = []
for Rs in (10, 25, 50, 75, 100, 150, 200, 300, 400, 600, 1000, 2000):
    v100 = 100 / Rs; row = dict(Rs=Rs, iso100_mm_s=round(v100 * 1000, 1), iso200_mm_s=round(2 * v100 * 1000, 1),
                                d737_cfm_ft2=round(125 / Rs * 196.85, 1), m3_m2_h_100=round(v100 * 3600, 0),
                                IL_dB=round(20 * math.log10(1 + Rs / (2 * Z0)), 2))
    conv.append(row)
    P(f"  {Rs:10d} {Rs/Z0:9.2f} {row['iso100_mm_s']:28.0f} {row['iso200_mm_s']:9.0f} {row['d737_cfm_ft2']:19.0f} {row['m3_m2_h_100']:15.0f} {row['IL_dB']:16.2f}")
chart["C_conversion"] = conv
P("Reynolds number of the test flow through a 0.2 mm pore at v_face/open-area(0.3): Re = rho*v*d/eta")
for Rs in (50, 200, 1000):
    v = 100 / Rs / 0.3; P(f"   Rs {Rs}: pore speed {v:.1f} m/s, Re = {RHO*v*0.0002/ETA:.0f}  (Darcy flow needs Re <~ 1-10)")

with open(os.path.join(HERE, "results.txt"), "w") as fh: fh.write("\n".join(out) + "\n")
chart["_meta"] = dict(author="Claude Fable 5.2 (calc role)", date="2026-12-23", script="fabric_calc.py",
                      constants=dict(rho=RHO, c=C0, rho_c=Z0), model_B="Miki 1990 bulk-reacting TMM; JCA cross-check on project wall",
                      model_A="limp porous sheet Zs = Rs || jwm, plane wave")
with open(os.path.join(HERE, "chart_data.json"), "w") as fh: json.dump(chart, fh, indent=1)
