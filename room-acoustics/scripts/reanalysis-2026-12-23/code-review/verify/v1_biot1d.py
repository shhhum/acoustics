"""Independent verifier (code-review), 2026-12-23. Normal-incidence 1-D Biot finite elements, no transfer matrices.
Derived from the u-W form (total momentum + fluid momentum), frame material incompressible; unknowns: frame us, total flux ut.
Purposes: (a) derive/verify the limp density used from memory; (b) test the claim that real (elastic) wool lies BETWEEN rigid and limp."""
import numpy as np
from soundroom import materials as mat, porous, tmm
from soundroom.constants import AIR
r0, Z0 = AIR.rho0, AIR.Z0
F = np.geomspace(20, 1000, 120)
def props(f, rho):
    p = mat.jca_from_density(rho); return porous.jca_density(f, p), porous.jca_bulk_modulus(f, p), rho + p.phi*r0
def fem(f, ws, E, Rs=900., ply=.006, bonded=True, mode="elastic", mf=.3, loss=.1, h0=.005):
    """ws [(rho,d)], E(rho) Pa. Returns R2, tau at normal incidence. mode rigid: us=0."""
    w = 2*np.pi*f; ne = [max(4, round(d/h0)) for _, d in ws]; n = sum(ne)
    ut = list(range(n+1)); us = []; c = n+1
    for i, k in enumerate(ne):                      # frame dofs; shared at interface only if bonded
        if i and bonded: us.append([us[-1][-1]] + list(range(c, c+k))); c += k
        else: us.append(list(range(c, c+k+1))); c += k+1
    K = np.zeros((c, c), complex); e = 0
    for (rho, d), k, su in zip(ws, ne, us):
        req, Kf, rt = props(np.array([f]), rho); req, Kf = req[0], Kf[0]; P = E(rho)*(1+1j*loss); h = d/k
        S = np.array([[1,-1],[-1,1]])/h; M = np.array([[2,1],[1,2]])*h/6
        for q in range(k):
            a, b = su[q:q+2], ut[e:e+2]; e += 1
            K[np.ix_(a,a)] += P*S - w*w*(rt-2*r0+req)*M
            K[np.ix_(a,b)] += -w*w*(r0-req)*M; K[np.ix_(b,a)] += -w*w*(r0-req)*M
            K[np.ix_(b,b)] += Kf*S - w*w*req*M
    jm = 1j*w*mf; Zf = Rs*jm/(Rs+jm); K[0,0] += 1j*w*(Z0+Zf)     # p_wool = 2 - (Z0+Zf) jw ut
    K[n,n] += 1j*w*(Z0 + 1j*w*600*ply)
    keep = np.arange(c)
    if mode == "rigid": keep = np.arange(n+1)
    b = np.zeros(c, complex); b[0] = 2
    T = np.eye(c)[:, keep]
    if mode != "rigid" and bonded:                  # us(ply)=ut(ply)
        last = us[-1][-1]; T = np.eye(c); T[last, n] = 1; T = np.delete(T, last, 1)
    x = T@np.linalg.solve(T.T@K@T, T.T@b)
    return abs(1-1j*w*Z0*x[0])**2, abs(1j*w*Z0*x[n])**2
def run(ws, E, **k):
    v = np.array([fem(f, ws, E, **k) for f in F]); return v[:,0], v[:,1]
def engine(ws, limp, Rs=900., ply=.006):
    L = [tmm.ScreenLayer(Rs, .3)]
    for rho, d in ws:
        def fn(f, rho=rho):
            q, K, rt = props(f, rho)
            if limp: q = (rt*q-r0**2)/(rt+q-2*r0)
            return porous.characteristic(q, K, f)
        L.append(tmm.FluidLayer(d, fn))
    L.append(tmm.PlateLayer(600*ply)); z = np.array([0.])
    return abs(tmm.reflection(tmm.surface_impedance(L, F, z, "air"), z)[:,0])**2, abs(tmm.transmission_coefficient(L, F, z)[:,0])**2
b = lambda y, lo, hi: y[(F>=lo)&(F<hi)].mean()
def show(n, v):
    T = -10*np.log10(v[1]); print(f"{n:34s} R50-300 {b(v[0],50,300):.3f} R50-100 {b(v[0],50,100):.3f} R20-50 {b(v[0],20,50):.3f} | TL20-30 {b(T,20,30):.1f} 50-100 {b(T,50,100):.1f} 100-150 {b(T,100,150):.1f}")
W = {"40|160":[(40,.2),(160,.025)], "40|100":[(40,.2),(100,.025)], "40 no cap":[(40,.225)], "30|160":[(30,.2),(160,.025)]}
if __name__ == "__main__":
    w = W["40|160"]; print("== checks, presented wall, normal incidence")
    show("engine rigid", engine(w, False)); show("FEM rigid", run(w, lambda r: 0., mode="rigid"))
    show("engine limp", engine(w, True)); show("FEM E->0 slip (limp)", run(w, lambda r: 1e-3, bonded=False))
    show("FEM E=100k mesh/2 check", run(w, lambda r: 1e5*(r/40)**2, h0=.0025))
    print("== elastic frame, E(rho)=E40 (rho/40)^2, ASSUMED range")
    for E40 in (3e3, 1e4, 3e4, 1e5, 3e5):
        for bo in (True, False):
            print(f"-- E40 {E40/1e3:.0f} kPa, {'bonded' if bo else 'slip'}")
            for n in W: show(n, run(W[n], lambda r: E40*(r/40)**2, bonded=bo))
