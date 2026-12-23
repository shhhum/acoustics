"""Extra validation of indep.biot and the summary numbers quoted in notes.md.
Run: cd sim && uv run python ../scripts/reanalysis-2026-12-23/tmm-solver/frame_checks.py"""
import sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import indep as I
W = I.wool; E0 = lambda r: 398e3*(r/100)**2.64
P = lambda Rs, cap, h=.006, m=.3: [I.fabric(Rs, m), W(40,.2), W(cap,.025), I.ply(h)]
s, g = I.gl(32)
print("CHECK 1 soft frame -> limp (20-60 Hz only: the 6x6 product overflows for softer/higher)")
f = np.geomspace(20, 60, 40); Rl, Tl, _ = I.solve(P(900,160), f, s, limp=True); Rr, Tr, _ = I.solve(P(900,160), f, s)
print("  rigid vs limp: max dR %.3f max dTL %.2f"%(abs((Rr-Rl)@g).max(), abs(10*np.log10((Tr@g)/(Tl@g))).max()))
for e in (3000., 1000., 300.):
    R, T = I.biot(P(900,160), f, s, lambda r: e, loss=1., bonded=False)
    print(f"  E={e:.0f} Pa, loss 1: max dR {abs((R-Rl)@g).max():.3f}  max dTL {abs(10*np.log10((T@g)/(Tl@g))).max():.2f} dB")
print("CHECK 2 (100-1000 Hz) nearly impermeable stiff Biot slab must equal the thin plate (tests E, shear, oblique terms)")
f = np.geomspace(100, 1000, 60); th = np.radians([0, 30, 60, 78]); s2 = np.sin(th)**2
slab = [I.fabric(1e-9, 1e-9), W(600, .009, sigma=3e7), dict(t="ply", m=0., D=0.)]
R, T = I.biot(slab, f, s2, lambda r: 8e9, loss=.03, nu=.3, bonded=False); _, T2, _ = I.solve([I.ply(.009)], f, s2)
d = abs(10*np.log10(T/T2)); print("  max dTL per angle 0/30/60/78:", np.round(d.max(0), 2), "dB")
print("CHECK 3 passivity 20-300 Hz: max(R+tau) for E/3, E, 3E")
f = np.geomspace(20, 300, 80)
for k in (1/3, 1, 3):
    for b in (True, False):
        R, T = I.biot(P(900,160), f, s, lambda r: k*E0(r), bonded=b); print(f"  {k:.2f} bonded={b}: {(R+T).max():.4f}")
f = np.geomspace(20, 355, 160); q = lambda y, a, b: float(np.mean(y[(f >= a) & (f < b)]))
models = [("rigid", lambda st: I.solve(st, f, s)[:2]), ("limp", lambda st: I.solve(st, f, s, limp=True)[:2])]+[
    (f"biot {n}", lambda st, k=k: I.biot(st, f, s, lambda r: k*E0(r))) for n, k in (("E/3",1/3),("E",1.),("3E",3.))]
print("SUMMARY octave-band TL (tau averaged) 31.5/63/125/250 ; R 20-50 / 50-300")
oc = lambda T: " ".join(f"{-10*np.log10(q(T, c/2**.5, c*2**.5)):5.1f}" for c in (31.5, 63, 125, 250))
for nm, st in (("presented160", P(900,160)), ("presented100", P(900,100)), ("presented160 fabric Rs300", P(300,160)), ("presented160 fabric Rs100", P(100,160)), ("control A ply9 Rs300", P(300,160,.009)), ("ply 6 alone", None)):
    print(nm)
    for mn, m in models:
        if st is None:
            if mn != "rigid": continue
            R, T = I.solve([I.ply(.006)], f, s)[:2]
        else: R, T = m(st)
        R, T = R@g, T@g; print(f"  {mn:9s} TL {oc(T)} | R {q(R,20,50):.3f} {q(R,50,300):.3f} | R150-300 {q(R,150,300):.3f}")
m = 3.6+8+4
print("total-mass law (field ~ normal-5) for 15.6 kg/m2 at 31.5/63/125:", [round(10*np.log10(1+(np.pi*x*m/I.Z0)**2)-5, 1) for x in (31.5,63,125)])
for r, d in ((30,.2),(40,.2),(100,.025),(160,.025)):
    L = W(r,d); print(f"wool {r}x{d*1e3:.0f}: sigma {L['sigma']:.0f}, sigma*d {L['sigma']*d:.0f} Pa.s/m, mass {r*d:.1f} kg/m2, frame coupled below f=sigma/(2 pi rho_b) = {L['sigma']/2/np.pi/r:.0f} Hz")
