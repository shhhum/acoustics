"""Audit part 2: does a motionless-frame wool model hold at 20-300 Hz? limp + elastic (Biot) frame; finite panel.
Run: cd sim && uv run python ../scripts/reanalysis-2026-12-23/tmm-solver/frame.py
E data: stone wool 100 kg/m3 398, 160 kg/m3 1375, loss 0.3 (Ballesteros Villarreal 2023, FA2023 no. 0635, Table 2;
the table prints MPa - read here as kPa, since MPa is impossible for wool). Power law through them: E = 398 kPa (rho/100)^2.64."""
import sys, csv
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; ROOT = H.parents[2]; sys.path.insert(0, str(H))
OUT = ROOT/"docs/research/figures/2026-12-23-reanalysis/tmm-solver"
import indep as I
f = np.geomspace(20, 300, 80); s, g = I.gl(32)
W = I.wool
E0 = lambda r: 398e3*(r/100)**2.64
print("E(30,40,100,160) kPa", [round(E0(r)/1e3, 1) for r in (30,40,100,160)], "| frame quarter-wave f, 200 mm:", {r: round(np.sqrt(E0(r)/r)/.8, 1) for r in (30,40)}, "Hz")
def run(st, model):
    if model == "rigid": a = I.solve(st, f, s)[:2]
    elif model == "limp": a = I.solve(st, f, s, limp=True)[:2]
    else:
        k, b = model; a = I.biot(st, f, s, lambda r: k*E0(r), bonded=b)
    return a[0]@g, a[1]@g
P160 = [I.fabric(900), W(40,.2), W(160,.025), I.ply(.006)]
P100 = [I.fabric(900), W(40,.2), W(100,.025), I.ply(.006)]
WIN = [I.fabric(300), W(30,.2), W(160,.025), I.ply(.009)]
# --- solver self-checks
Rr, Tr = run(P160, "rigid"); Rl, Tl = run(P160, "limp")
R, T = [x@g for x in I.biot(P160, f, s, lambda r: 1e9, bonded=False, heavy=1e4)]
print("Biot, very stiff+heavy frame vs rigid: max dR %.1e dTL %.2f dB" % (abs(R-Rr).max(), abs(10*np.log10(T/Tr)).max()))
for e in (300., 30.):
    R, T = [x@g for x in I.biot(P160, f, s, lambda r: e, bonded=False)]
    print(f"Biot, E={e:.0f} Pa vs limp: max dR {abs(R-Rl).max():.1e} dTL {abs(10*np.log10(T/Tl)).max():.2f} dB")
q = lambda y, a, b: float(np.mean(y[(f >= a) & (f < b)]))
MODELS = [("rigid", "rigid"), ("limp", "limp"), ("biot E/3", (1/3, True)), ("biot E", (1., True)), ("biot 3E", (3., True)), ("biot E unbonded", (1., False))]
tl = lambda T, a, b: -10*np.log10(q(T, a, b))
B = ((20,30),(30,50),(50,100),(100,200),(50,300)); rows = [("f",)+tuple(f)]
for nm, st in (("winner", WIN), ("presented160", P160), ("presented100", P100)):
    print(f"\n{nm}: reflected / TL(tau-avg) in bands", B)
    for mn, m in MODELS:
        R, T = run(st, m); rows += [(f"{nm}|{mn}|R",)+tuple(R), (f"{nm}|{mn}|TL",)+tuple(-10*np.log10(T))]
        print(f"  {mn:16s} R "+" ".join(f"{q(R,*b):.3f}" for b in B)+"  TL "+" ".join(f"{tl(T,*b):5.1f}" for b in B))
csv.writer(open(OUT/"frame_curves.csv", "w")).writerows(zip(*rows))
print("\nRANKING, fabric 300, ply 9, wool 225 mm (R50-300 / R20-50 / TL50-100)")
C = {"30x225": [W(30,.225)], "40x225": [W(40,.225)], "30x200|160x25": [W(30,.2),W(160,.025)], "30x200|100x25": [W(30,.2),W(100,.025)],
     "40x200|160x25": [W(40,.2),W(160,.025)], "40x200|100x25": [W(40,.2),W(100,.025)], "40x175|160x50": [W(40,.175),W(160,.05)],
     "60x225": [W(60,.225)], "160x25|30x200 (reversed)": [W(160,.025),W(30,.2)]}
for mn, m in MODELS[:4]+MODELS[5:]:
    r = {k: run([I.fabric(300), *v, I.ply(.009)], m) for k, v in C.items()}
    print(mn); [print(f"   {k:26s} {q(R,50,300):.3f} {q(R,20,50):.3f} {tl(T,50,100):5.1f}") for k, (R, T) in sorted(r.items(), key=lambda x: q(x[1][0],50,300))]
print("\nFINITE PANEL (order of magnitude)")
for h in (.006, .009):
    p = I.ply(h); D = p["D"].real
    for a in (.4, .6): print(f"ply {h*1e3:.0f} mm, {a} x 2.9 m stud bay, simply supported: bare f11 {np.pi/2*np.sqrt(D/p['m'])*(1/a**2+1/2.9**2):.0f} Hz; carrying 12 kg/m2 of wool {np.pi/2*np.sqrt(D/(p['m']+12))*(1/a**2+1/2.9**2):.0f} Hz")
a = 2*4*2.9/(2*(4+2.9))/1.; ss, gg = I.gl(200)
for fr in (25, 31.5, 63, 125, 250):
    k = 2*np.pi*fr/I.C; c = np.sqrt(1-ss); qq = np.pi/(k*a)**2; sig = 1/np.sqrt(c**2+qq**2)
    t = I.solve(P160, [fr], ss)[1][0]; print(f"{fr} Hz: finite 4 x 2.9 m radiation (Davy 2009 form, from memory) raises TL by {10*np.log10((t@gg)/((t*sig*c)@gg)):.1f} dB")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(12, 4.5)); d = {r[0]: r[1:] for r in rows}
for mn, _ in MODELS:
    ax[0].semilogx(f, 100*np.array(d[f"presented160|{mn}|R"]), label=mn); ax[1].semilogx(f, d[f"presented160|{mn}|TL"])
ax[0].set(title="Presented wall (160 cap): reflected, %", xlabel="Hz"); ax[1].set(title="Transmission loss, dB", xlabel="Hz"); ax[0].legend()
for x in ax: x.set_xticks([20,50,100,200,300], ["20","50","100","200","300"]); x.minorticks_off(); x.grid(alpha=.3)
fig.tight_layout(); fig.savefig(OUT/"frame_models.png", dpi=150)
