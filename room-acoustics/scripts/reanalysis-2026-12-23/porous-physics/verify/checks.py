"""Rigid-limit validation of biot.py, angle/frequency convergence, and what declared-minimum sigma implies."""
import numpy as np, biot as B
I=B.I; F=np.geomspace(20,1000,160); m=(F>=50)&(F<300); o=(F>=88.4)&(F<176.8)
def st(v): return "R50-300 %.4f TL125 %.2f"%(v[0][m].mean(), np.mean(-10*np.log10(v[1][o])))
def L(front,cap,E40,h=1.,sf=1.,sc=1.): return [(.2,front,I.bh(front)*sf,E40*(front/40)**2,h),(.025,cap,I.bh(cap)*sc,E40*(cap/40)**2,h)]
fn=lambda r:(lambda f:I.jca(f,I.params(r)))
print("rigid limit, unbonded, mass x1e5:", st(B.solve(F,L(40,160,1e4,1e5),900,6,"slip","slip")))
print("TMM rigid same grid            :", st(I.wall(F,[(.2,fn(40)),(.025,fn(160))],900,6,nth=24,nth_tl=24)))
print("nth 24 vs 64, E40=30k bonded   :", st(B.solve(F,L(40,160,3e4),900,6)), "|", st(B.solve(F,L(40,160,3e4),900,6,nth=64)))
print("front sigma scaling, elastic frame (E40=10,30 kPa; slip)")
for E in (1e4,3e4):
    for s in (.5,.75,1,1.5,2): print(E, s, "40|160", st(B.solve(F,L(40,160,E,sf=s),900,6,"slip","slip")), " 30|160", st(B.solve(F,L(30,160,E,sf=s),900,6,"slip","slip")))
print("frame-only edge stiffness: shear f1 of 0.6 m bay = sqrt(N/rho)/(2*0.6):", {E: round(np.sqrt(E/2/40)/1.2,1) for E in (3e3,1e4,3e4,1e5)}, "Hz")
