import sys; from pathlib import Path; import numpy as np
sys.path.insert(0, str(Path(__file__).parent)); from fem_biot import *
f = np.geomspace(20, 355, 90); th, g = tmm.paris_angles(20)
q = lambda y, a, b: float(np.mean(y[(f>=a)&(f<b)])); oc = lambda T: " ".join(f"{-10*np.log10(q(T,c/2**.5,c*2**.5)):5.1f}" for c in (31.5,63,125,250))
sh = lambda n, r: print(f"  {n:26s} TL {oc(r[1]@g)} | R20-50 {q(r[0]@g,20,50):.3f} R50-300 {q(r[0]@g,50,300):.3f}", flush=True)
W = lambda c: [(40,.2),(c,.025)]
print("CHECKS: FEM vs rigid (heavy restraint) and vs limp (E->small)")
r = tm(900,W(160),.006,f,th); l = tm(900,W(160),.006,f,th,limp=True)
a = fem(900,W(160),.006,f,th,Ks=lambda r:1e12,bonded=False); print("  Ks=1e12 vs rigid: dR %.1e dTL %.3f"%(abs(a[0]-r[0]).max(), abs(10*np.log10(a[1]/r[1])).max()))
ff = np.geomspace(20,60,15); a = fem(900,W(160),.006,ff,th,E=lambda r:1000.,loss=1.,bonded=False,le=.001); l2 = tm(900,W(160),.006,ff,th,limp=True)
print("  E=1 kPa vs limp 20-60 Hz: dR %.1e dTL %.3f"%(abs(a[0]-l2[0]).max(), abs(10*np.log10(a[1]/l2[1])).max()))
for c in (160,100):
    print("presented", c); sh("rigid", tm(900,W(c),.006,f,th)); sh("limp", tm(900,W(c),.006,f,th,limp=True))
    for k in (1/3,1,3,10): sh(f"biot FEM {k:.2f}E bonded", fem(900,W(c),.006,f,th,E=lambda r:k*E0(r)))
    sh("biot FEM E unbonded", fem(900,W(c),.006,f,th,bonded=False))
    for mul in (1,5):
        for bay in (.4,.6): sh(f"E, batt gripped {bay} x{mul}", fem(900,W(c),.006,f,th,Ks=lambda r: mul*E0(r)/2*(np.pi/bay)**2))
