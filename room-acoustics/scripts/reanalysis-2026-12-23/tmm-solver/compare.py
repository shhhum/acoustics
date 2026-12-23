"""Audit part 1: control, simulator vs independent solver, order, convergence, conventions.
Run: cd sim && uv run python ../scripts/reanalysis-2026-12-23/tmm-solver/compare.py"""
import sys, json, csv
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; ROOT = H.parents[2]; sys.path[:0] = [str(H), str(ROOT/"scripts")]
OUT = ROOT/"docs/research/figures/2026-12-23-reanalysis/tmm-solver"
import indep as I
import compare_caps_presentation as cc
from soundroom.config import *; from soundroom.wall import compute_wall, build_layers
from soundroom import tmm, statistical as st
r, t = cc.control(); assert .2685 <= r <= .2705 and 22.4 <= t <= 22.65, "control failed"
S = cc.S; f = np.geomspace(20, 10000, 400)
win = WallStack(**json.load(open(ROOT/"data/walls/30x200|160x25 winner.json")))
ZF = Fabric(thickness=0); 
cases = {
 "winner": (win, [I.fabric(300), I.wool(30,.2), I.wool(160,.025), I.ply(.009)]),
 "presented160": (cc.stack(160,3,6), [I.fabric(900), I.wool(40,.2), I.wool(160,.025), I.ply(.006)]),
 "presented100": (cc.stack(100,3,6), [I.fabric(900), I.wool(40,.2), I.wool(100,.025), I.ply(.006)]),
 "ply9": (WallStack(fabric=ZF, layers=[], plywood=Plywood(thickness=.009)), [I.ply(.009)]),
 "ply6": (WallStack(fabric=ZF, layers=[], plywood=Plywood(thickness=.006)), [I.ply(.006)]),
 "winner_REVERSED": (win.model_copy(update={"layers": win.layers[::-1]}), [I.fabric(300), I.wool(160,.025), I.wool(30,.2), I.ply(.009)]),
}
band = lambda y, a, b: float(np.mean(np.asarray(y)[(f >= a) & (f < b)]))
bm = lambda y, ctr: st.band_average(f, np.asarray(y), np.array(ctr), 1)
rows = [("f",)+tuple(f)]
print("\nMAX |sim - independent| over 20 Hz-10 kHz")
for k, (w, s) in cases.items():
    r = compute_wall(w, S); R, T, D = I.field(s, f, 600)
    dR = np.abs(np.array(r["energy"]["reflected"])-R).max(); dT = np.abs(np.array(r["energy"]["transmitted"])-T).max()
    a = np.array(r["TL"]["field"]); b = -10*np.log10(T); i = np.abs(a-b).argmax()
    bal = np.abs(R+T+sum(D.values())-1).max()
    dA = np.abs(np.array(r["alpha_air"]["field"])-(1-R)).max()
    # pointwise, same angles (separates physics from quadrature)
    th = np.radians([0, 25, 50, 70, 78, 85]); L, _ = build_layers(w)
    tp = np.abs(tmm.transmission_coefficient(L, f, th))**2; rp = np.abs(tmm.reflection(tmm.surface_impedance(L, f, th, "air"), th))**2
    Rp, Tp, _ = I.solve(s, f, np.sin(th)**2)
    print(f"{k:16s} pointwise |dR2| {np.abs(rp-Rp).max():.1e} rel tau {np.abs(tp/Tp-1).max():.1e} | field dR {dR:.1e} dalpha {dA:.1e} dtau {dT:.1e} dTL {abs(a-b)[i]:.3f} dB @ {f[i]:.0f} Hz | indep. energy closure {bal:.1e} | refl50-300 {band(R,50,300):.4f} TL125(sim oct) {r['TL']['octave']['field'][2]:.2f}")
    rows += [(f"{k}_R_sim",)+tuple(r["energy"]["reflected"]), (f"{k}_R_ind",)+tuple(R), (f"{k}_TL_sim",)+tuple(a), (f"{k}_TL_ind",)+tuple(b)]
csv.writer(open(OUT/"compare_curves.csv", "w")).writerows(zip(*rows))
print("\nSLAB 100 mm 40/60/100 kg/m3, rigid backing")
for rho in (40, 60, 100):
    r = compute_wall(WallStack(fabric=ZF, layers=[RockwoolLayer(density=rho, thickness=.1)], plywood=Plywood(thickness=0)), S)
    R, _, _ = I.field([I.wool(rho, .1)], f, 400, rigid_back=True); R9, _, _ = I.field([I.wool(rho, .1)], f, 1500, 90., rigid_back=True)
    print(rho, "max dalpha field", f"{np.abs(np.array(r['alpha_rigid']['field'])-1+R).max():.1e}", "random(90)", f"{np.abs(np.array(r['alpha_rigid']['random'])-1+R9).max():.1e}")
print("\nPLY ALONE: normal TL vs textbook mass law; coincidence")
for h in (.006, .009, .012):
    p = I.ply(h); _, T0, _ = I.solve([p], f, np.array([0.])); ml = 10*np.log10(1+(np.pi*f*p["m"]/I.Z0)**2)
    fc = I.C**2/2/np.pi*np.sqrt(p["m"]/abs(p["D"])); s78 = np.sin(np.radians(78))**2; ff = np.geomspace(500, 10000, 400)
    TL = -10*np.log10(I.field([p], ff, 3000)[1]); d = (ff > fc*.5) & (ff < fc*2.5)
    print(f"{h*1e3:.0f} mm: max dev normal {np.abs(-10*np.log10(T0[:,0])-ml).max():.1e} dB; fc {fc:.0f} Hz, fc/sin2(78) {fc/s78:.0f}, dip min {TL[d].min():.1f} dB at {ff[d][TL[d].argmin()]:.0f} Hz; field@125 {np.interp(125,f,-10*np.log10(I.field([p],f,400)[1])):.1f} vs normal {np.interp(125,f,ml):.1f}")
print("\nANGLE LIMIT / COUNT (presented160)")
s = cases["presented160"][1]
for thm in (60, 78, 85, 90):
    R, T, _ = I.field(s, f, 1500, thm); print(thm, "refl20-50 %.3f 50-300 %.3f 300-1k %.3f 1k-4k %.3f" % tuple(band(R,*b) for b in ((20,50),(50,300),(300,1000),(1000,4000))), "TL125oct %.2f TL2k %.1f"%tuple(bm(-10*np.log10(T),[125,2000])))
L, _ = build_layers(cases["ply6"][0]); ref = -10*np.log10(I.field(cases["ply6"][1], f, 6000)[1])
for n in (32, 64, 256, 1024): print(f"ply6 alone midpoint n={n}: max TL err {np.abs(tmm.field_transmission_loss(L, f, n)-ref).max():.3f} dB")
print("\nOCTAVE TL: simulator averages dB(f); standard practice averages tau")
for k in ("winner", "presented160", "presented100"):
    _, T, _ = I.field(cases[k][1], f, 400); c = [31.5, 63, 125, 250, 500, 1000]
    print(k, "dB-avg", np.round(bm(-10*np.log10(T), c), 1), "tau-avg", np.round(-10*np.log10(bm(T, c)), 1))
print("\nORDER")
for k in ("winner", "winner_REVERSED"):
    R, T, D = I.field(cases[k][1], f, 400); print(k, "oct alpha", np.round(bm(1-R, [63,125,250,500,1000]), 3), "refl50-300 %.3f"%band(R,50,300))
print([l["layer"] for l in compute_wall(win, S)["layers"]])
print("winner + documented 15 mm gap behind cap: refl50-300 %.3f ; between %.3f ; as saved (no gap) %.3f"%tuple(band(I.field(q,f,400)[0],50,300) for q in (
 [I.fabric(300),I.wool(30,.2),I.wool(160,.025),I.gap(.015),I.ply(.009)],[I.fabric(300),I.wool(30,.2),I.gap(.015),I.wool(160,.025),I.ply(.009)],cases["winner"][1])))
print("\nCHART: csv reflected vs independent R")
c = np.genfromtxt(ROOT/"docs/research/figures/2026-12-06-cap-160-vs-100/curves.csv", delimiter=",", names=True)
for cap in (160, 100):
    R, T, _ = I.field(cases[f"presented{cap}"][1], f, 400); print(cap, "max|dR|", np.abs(c[f"reflected_{cap}"]-R).max(), "max|dtau|", np.abs(c[f"transmitted_{cap}"]-T).max())
print("where the energy goes, presented160 (share of incident):")
R, T, D = I.field(s, f, 400)
for a, b in ((20,30),(30,50),(50,100),(100,300),(300,1000),(1000,4000)):
    print(f"{a}-{b}: refl {band(R,a,b):.3f} trans {band(T,a,b):.3f} fabric {band(D[0],a,b):.3f} wool40 {band(D[1],a,b):.3f} cap {band(D[2],a,b):.3f} ply {band(D[3],a,b):.4f}")
