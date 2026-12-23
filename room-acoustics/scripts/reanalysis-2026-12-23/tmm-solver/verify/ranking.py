import sys; from pathlib import Path; import numpy as np, itertools
sys.path.insert(0, str(Path(__file__).parent)); from fem_biot import *
f = np.geomspace(20, 300, 70); th, g = tmm.paris_angles(24)
q = lambda y, a, b: float(np.mean(y[(f>=a)&(f<b)])); s = lambda r: (q(r[0]@g,50,300), q(r[0]@g,20,50), -10*np.log10(q(r[1]@g,50,100)))
CAND = {"30x225":[(30,.225)],"40x225":[(40,.225)],"30x200|160x25":[(30,.2),(160,.025)],"30x200|100x25":[(30,.2),(100,.025)],"40x200|160x25":[(40,.2),(160,.025)],"40x200|100x25":[(40,.2),(100,.025)],"60x225":[(60,.225)],"160x25|30x200 REV":[(160,.025),(30,.2)]}
print("A. RANKING (R50-300, R20-50, TL50-100), wool 225 mm")
for Rs, h in ((300,.009),(900,.006)):
    for nm, fn in (("rigid", lambda w: tm(Rs,w,h,f,th)),("limp", lambda w: tm(Rs,w,h,f,th,limp=True)),*[(f"biot {k}E", lambda w,k=k: fem(Rs,w,h,f,th,E=lambda r:k*E0(r),le=.0125)) for k in (1,3,10)],
                   ("gripped .4 x5", lambda w: fem(Rs,w,h,f,th,le=.0125,Ks=lambda r:5*E0(r)/2*(np.pi/.4)**2))):
        print(f" Rs {Rs} ply {h*1e3:.0f} {nm}: "+"; ".join(f"{k} {a:.3f}/{b:.3f}/{t:.1f}" for k,(a,b,t) in sorted({k:s(fn(w)) for k,w in CAND.items()}.items(), key=lambda x:x[1][0])), flush=True)
print("B. WIDE limp/rigid sweep, 225 mm wool, front 30/40/60, back 40..160, back 0-100 mm: top 6")
for Rs, h in ((300,.009),(900,.006)):
    for limp in (False, True):
        r = {}
        for a, b, d in itertools.product((30,40,60),(60,80,100,120,160),(0,.025,.05,.075,.1)):
            w = [(a,.225-d)]+([(b,d)] if d else []); r[f"{a}x{225-d*1e3:.0f}"+(f"|{b}x{d*1e3:.0f}" if d else "")] = s(tm(Rs,w,h,f,th,limp))
        print(f" Rs {Rs} ply {h*1e3:.0f} limp={limp}: "+"; ".join(f"{k} {a:.3f}/{b:.3f}/{t:.1f}" for k,(a,b,t) in sorted(r.items(), key=lambda x:x[1][0])[:6]))
print("C. PAIRED sigma uncertainty: cap gain = R(plain) - R(capped), 400 draws, independent lognormal factor per layer, sd ln(1.35)")
rng = np.random.default_rng(1); th, g = tmm.paris_angles(12)
def tm2(Rs, wools, h, limp, sg):
    L = [tmm.ScreenLayer(Rs,.3)]
    for (rho,d), sc in zip(wools, sg): L.append(tmm.FluidLayer(d, lambda f,rho=rho,sc=sc: porous.characteristic(*eq(rho,f,limp,sc)[:2],f)))
    L.append(tmm.PlateLayer(600*h, mat.plate_bending_stiffness(8e9,h,.3,.03)))
    return abs(tmm.reflection(tmm.surface_impedance(L,f,th,"air"),th))**2@g
for face, cap, Rs, h in ((30,160,300,.009),(40,160,900,.006),(40,100,900,.006)):
    for limp in (False, True):
        d = []; l = []
        for _ in range(400):
            a, b = np.exp(rng.normal(0, np.log(1.35), 2)); p = tm2(Rs,[(face,.225)],h,limp,[a]); c = tm2(Rs,[(face,.2),(cap,.025)],h,limp,[a,b])
            d.append(q(p,50,300)-q(c,50,300)); l.append(q(p,20,50)-q(c,20,50))
        print(f"  {face}|{cap} Rs {Rs} limp={limp}: gain 50-300 median {np.median(d):+.3f} 5-95% {np.percentile(d,5):+.3f}..{np.percentile(d,95):+.3f} P(>0) {np.mean(np.array(d)>0):.2f} | 20-50 median {np.median(l):+.3f}")
print("D. FINITE 4x2.9 m baffled panel, forced-wave radiation by wavenumber integral (azimuth averaged)")
def sigf(fr, th, A=4., B=2.9):
    k = 2*np.pi*fr/C; ps = (np.arange(400)+.5)/400*np.pi/2; al = (np.arange(720)+.5)/720*2*np.pi; kr = k*np.sin(ps); out = []
    X, Y = np.outer(kr, np.cos(al)), np.outer(kr, np.sin(al))
    for t in th:
        v = 0
        for az in (np.arange(8)+.5)/8*np.pi/2:
            px, py = k*np.sin(t)*np.cos(az), k*np.sin(t)*np.sin(az)
            v += ((np.sinc((X-px)*A/2/np.pi)*np.sinc((Y-py)*B/2/np.pi))**2*kr[:,None]).sum()/8
        out.append(k*A*B/(4*np.pi**2)*v*(np.pi/2/400)*(2*np.pi/720))   # dk'/kz' = k dpsi cos/ (k cos)
    return np.array(out)
W = [(40,.2),(160,.025)]
for c in (31.5,63,125,250):
    fr = c*2**np.array([-.4,-.2,0,.2,.4]); sg = np.array([sigf(x,th) for x in fr])*np.cos(th); out = []
    for nm, r in (("rigid",tm(900,W,.006,fr,th)),("limp",tm(900,W,.006,fr,th,limp=True)),("biotE",fem(900,W,.006,fr,th))):
        out.append(f"{nm} inf {-10*np.log10((r[1]@g).mean()):.1f} finite {-10*np.log10(((r[1]*sg)@g).mean()):.1f}")
    print(f"  {c} Hz: "+" | ".join(out), flush=True)
