"""Adversarial check of tmm-solver audit. Own mixed (u,p) finite-element Biot model (Atalla form), quadratic elements,
oblique incidence; limp model by feeding a limp density into the simulator's OWN tmm. No import of the auditor's code.
Run: cd sim && uv run python ../scripts/reanalysis-2026-12-23/tmm-solver/verify/fem_biot.py"""
import numpy as np
from soundroom import tmm, porous, materials as mat
from soundroom.constants import AIR
R0, C, Z0 = AIR.rho0, AIR.c0, AIR.Z0
E0 = lambda r: 398e3*(r/100)**2.64
def pars(rho, sig=1.): 
    s = mat.jca_from_density(rho).sigma*sig
    return mat.jca_from_density(rho, sigma=s)
def eq(rho, f, limp, sig=1.):
    p = pars(rho, sig); r = porous.jca_density(f, p); K = porous.jca_bulk_modulus(f, p)
    if limp: rt = rho+p.phi*R0; r = (rt*r-R0**2)/(rt+r-2*R0)
    return r, K, p.phi
def tm(Rs, wools, h, f, th, limp=False, sig=1., m=.3):
    L = [tmm.ScreenLayer(Rs, m)]
    for rho, d in wools: L.append(tmm.FluidLayer(d, lambda f, rho=rho: porous.characteristic(*eq(rho, f, limp, sig)[:2], f)))
    L.append(tmm.PlateLayer(600*h, mat.plate_bending_stiffness(8e9, h, .3, .03)))
    return abs(tmm.reflection(tmm.surface_impedance(L, f, th, "air"), th))**2, abs(tmm.transmission_coefficient(L, f, th))**2
xg, wg = np.polynomial.legendre.leggauss(3)
def fem(Rs, wools, h, f, th, E=E0, loss=.3, bonded=True, Ks=lambda r: 0., le=.005, m=.3):
    """Ks(rho): distributed lateral restraint N/m4 on uz (batt gripped at studs); 0 = free."""
    els = []
    for rho, d in wools: n = max(3, int(np.ceil(d/le))); els += [(rho, d/n)]*n
    N = 2*len(els)+1; nd = 3*N; R = np.zeros((f.size, th.size)); T = R.copy(); D = mat.plate_bending_stiffness(8e9, h, .3, .03)
    for i, fr in enumerate(f):
        w = 2*np.pi*fr; k = w/C*np.sin(th); Zt = Z0/np.cos(th); nt = th.size; blk = {}
        for (rho, l) in set(els):
            r, K, phi = eq(rho, np.array([fr]), False); r = r[0]; K = K[0]; g = R0/r; rt = rho+phi*R0; rr = rt-R0**2/r
            Ec = E(rho)*(1+1j*loss); G = Ec/2; P = Ec; ks = Ks(rho)*(1+1j*loss)     # nu = 0
            A = np.zeros((nt, 9, 9), complex)
            for x, wt in zip(xg, wg):
                n = np.array([x*(x-1)/2, 1-x*x, x*(x+1)/2]); dn = np.array([x-.5, -2*x, x+.5])*2/l; q = wt*l/2
                nn, dd, dnn, ndn = np.outer(n, n), np.outer(dn, dn), np.outer(dn, n), np.outer(n, dn)   # test, trial
                kk = k[:, None, None]; X, Z, Q = slice(0, 9, 3), slice(1, 9, 3), slice(2, 9, 3)
                A[:, X, X] += q*(P*kk**2*nn+G*dd-w*w*rr*nn)
                A[:, X, Z] += q*G*(-1j*kk)*dnn
                A[:, Z, X] += q*G*(1j*kk)*ndn
                A[:, Z, Z] += q*(P*dd+G*kk**2*nn-w*w*rr*nn+ks*nn)
                A[:, X, Q] += q*(-g*(-1j*kk)*nn-(1j*kk)*nn)          # -g grad p.v - p div v
                A[:, Z, Q] += q*(-g*ndn-dnn)
                A[:, Q, Q] += q*((dd+kk**2*nn)/(w*w*r)-nn/K)
                A[:, Q, X] += q*(1-g)*(1j*kk)*nn; A[:, Q, Z] += q*(1-g)*dnn
            blk[(rho, l)] = A
        M = np.zeros((nt, nd, nd), complex); b = np.zeros((nt, nd), complex)
        for e, key in enumerate(els): s = slice(6*e, 6*e+9); M[:, s, s] += blk[key]
        zf = 1/(1/Rs+1/(1j*w*m)); zp = 1j*w*600*h+D*k**4/(1j*w); a = zp+Zt; uL, pL = nd-2, nd-1
        M[:, 1, 2] -= 1; y = 1/(1j*w*(Zt+zf)); M[:, 2, 2] -= -y; b[:, 2] = -2*y*-1
        # weak eq: ... + v/(jw) q = 0 with v=(2-p0)/(Zt+zf)  ->  -y p0 on LHS, RHS -2y
        M[:, 2, 2] -= 2*y; b[:, 2] = -2*y
        if bonded:
            M[:, pL, uL] -= 1; M[:, uL, uL] += a*1j*w; M[:, nd-3, :] = 0; M[:, nd-3, nd-3] = 1
        else: M[:, uL, pL] += 1; M[:, pL, pL] -= 1/(a*1j*w)
        sc = 1/np.sqrt(abs(np.einsum('tii->ti', M))+1e-30); M = M*sc[:, :, None]*sc[:, None, :]
        x = np.linalg.solve(M, (b*sc)[..., None])[..., 0]*sc
        v = (2-x[:, 2])/(Zt+zf); vb = 1j*w*x[:, uL] if bonded else x[:, pL]/a
        R[i] = abs(1-Zt*v)**2; T[i] = abs(Zt*vb)**2
    return R, T
