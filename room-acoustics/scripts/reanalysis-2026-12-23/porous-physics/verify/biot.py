"""Independent verifier: full Biot (elastic wool frame) field-incidence wall model, 2026-12-23.
Mixed formulation (us, ut) [Dazel/Atalla-Panneton form], frame material incompressible. e^{+jwt}. Not based on the auditor's TMM.
State y=[ux,uz,Uz(total flux displacement),txz,tzz (in-vacuo frame stress),p]; global mode-matching solve, batch numpy.
Limits checked: stiff+heavy frame -> code's rigid result; vanishing stiffness -> limp."""
import sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import indep as I
R0, C, Z0 = I.RHO, I.C, I.Z0
def layer(f, kx, d, rho, sig, E, nu=0., loss=.1, heavy=1.):
    p = I.params(rho, sigma=sig); w = 2*np.pi*f; Z, k = I.jca(f, p); req = (Z*k/w)[:,None]; K = (Z*w/k)[:,None]
    w = w[:,None]; ph = p["phi"]; g = R0/req - 1; r12 = ph*R0 - ph**2*req; r22 = ph**2*req
    rs = rho*heavy - r12 - r12**2/r22 + g**2*req
    E = E*(1+1j*loss); N = E/2/(1+nu); L = E*nu/(1+nu)/(1-2*nu); M = L+2*N; j = 1j; W2 = w**2
    A = np.zeros(kx.shape+(6,6), complex)
    # Ux = -g ux - j kx p/(W2 req);  uz' = tzz/M + j kx L/M ux
    A[...,0,3] = 1/N; A[...,0,1] = j*kx
    A[...,1,4] = 1/M; A[...,1,0] = j*kx*L/M
    A[...,2,5] = -1/K + kx**2/(W2*req); A[...,2,0] = -j*kx*g
    # txz' = j kx txx - W2 rs ux - W2 req g Ux, txx = L uz' - j kx M ux
    A[...,3,0] = j*kx*(L*j*kx*L/M - j*kx*M) - W2*rs + W2*req*g**2; A[...,3,4] = j*kx*L/M; A[...,3,5] = j*kx*g
    A[...,4,3] = j*kx; A[...,4,1] = -W2*rs; A[...,4,2] = -W2*req*g
    A[...,5,1] = W2*req*g; A[...,5,2] = W2*req
    s = np.array([1e-8,1e-8,1e-8,1,1,1.]); A = A*(1/s)[:,None]*s[None,:]   # scaled state y/s
    lam, V = np.linalg.eig(A); o = np.argsort(lam.real, -1)
    lam = np.take_along_axis(lam, o, -1); V = np.take_along_axis(V, o[...,None,:], -1)*s[:,None]
    V = V/np.linalg.norm(V/s[:,None], axis=-2, keepdims=True)
    dec = np.exp(lam[...,:3]*d); gro = np.exp(-lam[...,3:]*d); one = np.ones_like(dec)
    return V*np.concatenate([one, gro], -1)[...,None,:], V*np.concatenate([dec, one], -1)[...,None,:]
def solve(f, layers, Rs, ply, back="bonded", inter="bonded", nth=24, thmax=78., mf=.3):
    """layers [(d,rho,sigma,E,heavy)]. back: bonded|slip-gap; inter likewise. returns R2, tau (field), """
    f = np.asarray(f, float); th = (np.arange(nth)+.5)/nth*np.deg2rad(thmax); Wt = np.sin(2*th); Wt /= Wt.sum()
    w = 2*np.pi*f[:,None]; kx = w/C*np.sin(th); kz = w/C*np.cos(th); n = len(layers); S = 6*n+2
    M = np.zeros(kx.shape+(S,S), complex); b = np.zeros(kx.shape+(S,), complex); Y = [layer(f, kx, l[0], l[1], l[2], l[3], heavy=l[4] if len(l)>4 else 1.) for l in layers]
    U = 1e-8; r = 0
    jm = 1j*w*mf; Zf = Rs*jm/(Rs+jm); u0 = -1j*kz/(w**2*R0)          # incident U = u0(1-R)
    a = Y[0][0]
    M[...,r,:6] = a[...,2,:]/U; M[...,r,-2] = u0/U; b[...,r] = u0/U; r += 1
    M[...,r,:6] = a[...,5,:]; M[...,r,-2] = -1-Zf*1j*w*u0; b[...,r] = 1-Zf*1j*w*u0; r += 1
    for q in (3,4): M[...,r,:6] = a[...,q,:]; r += 1
    for i in range(n-1):
        e, s = Y[i][1], Y[i+1][0]; A, B = slice(6*i,6*i+6), slice(6*i+6,6*i+12)
        sc = [U,U,U,1,1,1]
        if inter == "bonded":
            for q in range(6): M[...,r,A] = e[...,q,:]/sc[q]; M[...,r,B] = -s[...,q,:]/sc[q]; r += 1
        else:
            for q in (2,5): M[...,r,A] = e[...,q,:]/sc[q]; M[...,r,B] = -s[...,q,:]/sc[q]; r += 1
            for q in (3,4): M[...,r,A] = e[...,q,:]; r += 1; M[...,r,B] = s[...,q,:]; r += 1
    e = Y[-1][1]; A = slice(6*n-6,6*n); h = ply/1e3; D = 8e9*h**3*(1+.03j)/12/.91; Zp = 1j*(w*600*h - D*kx**4/w)
    M[...,r,A] = e[...,2,:]/U; M[...,r,-1] = -u0/U; r += 1
    M[...,r,A] = e[...,5,:]-e[...,4,:]; M[...,r,-1] = -1-Zp*1j*w*u0; r += 1
    if back == "bonded":
        M[...,r,A] = (e[...,1,:]-e[...,2,:])/U; r += 1; M[...,r,A] = e[...,0,:]/U; r += 1
    else:
        for q in (3,4): M[...,r,A] = e[...,q,:]; r += 1
    assert r == S
    x = np.linalg.solve(M, b[...,None])[...,0]
    return abs(x[...,-2])**2@Wt, abs(x[...,-1])**2@Wt
if __name__ == "__main__":
    F = np.geomspace(20, 1000, 160); m = (F>=50)&(F<300); o = (F>=88.4)&(F<176.8); bh = I.bh; fit = lambda r: 66.2*r**1.40
    lo = (F>=50)&(F<100)
    st = lambda v: "R50-300 %.3f  R50-100 %.3f  TL125 %.1f" % (v[0][m].mean(), v[0][lo].mean(), np.mean(-10*np.log10(v[1][o])))
    W = {"40|160":[(.2,40),(.025,160)], "40|100":[(.2,40),(.025,100)], "30|160":[(.2,30),(.025,160)], "40x225":[(.225,40)], "160|40 rev":[(.025,160),(.2,40)]}
    def L(n, ef, sig, heavy=1.): return [(d, r, sig(r), ef(r), heavy) for d, r in W[n]]
    print("# limits, presented wall (Rs900 ply6)")
    print("very stiff, x1e4 mass (rigid)", st(solve(F, L("40|160", lambda r:1e9, bh, 1e4), 900, 6)))
    for lim in (False, True):
        fn = lambda r: (lambda f: I.jca(f, I.params(r), lim)); a = I.wall(F, [(.2, fn(40)), (.025, fn(160))], 900, 6, nth=24, nth_tl=24)
        print("TMM limp" if lim else "TMM rigid", st(a))
    print("E=30 Pa, unbonded (limp)", st(solve(F, L("40|160", lambda r:30., bh), 900, 6, "slip", "slip")))
    print("# elastic frame. E(rho)=E40*(rho/40)^2 ; assumed range")
    for Rs, ply in ((900,6),(300,9)):
        for sn, sig in (("code",bh),("refit",fit)):
            for E40 in (3e3,1e4,3e4,1e5,3e5):
                for bc in ("bonded","slip"):
                    print(Rs, ply, sn, "E40=%d kPa"%(E40/1e3), bc)
                    for n in W: print("    %-10s"%n, st(solve(F, L(n, lambda r:E40*(r/40)**2, sig), Rs, ply, bc, bc)))
