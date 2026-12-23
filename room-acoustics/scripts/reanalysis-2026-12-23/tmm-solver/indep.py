"""Independent wall solver (no soundroom imports). Audit 2026-12-23, key tmm-solver.

Method differs on purpose from soundroom.tmm: a global linear system for the forward/backward
wave AMPLITUDES in every fluid layer (scaled at the interface where each is largest), with fabric
and plate as jump conditions; reflection, transmission AND per-element dissipation are obtained
from the solved fields (dissipation is NOT 1-R-T). Angles: Gauss-Legendre in s=sin^2(theta),
since int f sin(2 theta) d theta = int f ds. e^{+jwt}.
Also: limp frame (derived in notes.md; equals Panneton 2007) and a full isotropic Biot 6-state solver.
"""
import numpy as np
from scipy.linalg import expm
RHO, C, ETA, KAP, GAM, CP, P0 = 1.204, 343.0, 1.82e-5, 0.0257, 1.4, 1006.0, 101325.0
Z0 = RHO*C

def wool(rho, d, sigma=None):  return dict(t="wool", rho=rho, d=d, sigma=sigma or 3.18e-9*rho**1.53/(8e-6)**2)
def gap(d):       return dict(t="air", d=d)
def fabric(Rs, m=0.3): return dict(t="fab", Rs=Rs, m=m)
def ply(h, rho=600., E=8e9, nu=.3, loss=.03, limp=False):
    return dict(t="ply", m=rho*h, D=0 if limp else E*h**3*(1+1j*loss)/12/(1-nu**2))

def jca(L, w):
    """effective density, bulk modulus (equivalent fluid, porosity included)"""
    phi = 1-L["rho"]/2600; s = L["sigma"]; a = 1.05 if L["rho"] >= 90 else 1.0
    lam = np.sqrt(8*a*ETA/(s*phi)); lamp = 2*lam
    wv = s**2*lam**2*phi**2/(4*a**2*ETA*RHO)              # viscous corner (rad/s)
    rho = a*RHO/phi + s/(1j*w)*np.sqrt(1+1j*w/wv)
    wt = 16*KAP/(lamp**2*CP*RHO)                            # thermal corner
    H = 1 + wt/(2j*w)*np.sqrt(1+1j*w/wt)
    return rho, GAM*P0/phi/(GAM-(GAM-1)/H), phi

def limp_rho(req, rho_bulk, phi):
    rt = rho_bulk + phi*RHO
    return (rt*req-RHO**2)/(rt+req-2*RHO)

def fluid(L, w, limp):
    if L["t"] == "air": return np.full(w.shape, RHO, complex), np.full(w.shape, RHO*C*C, complex)
    r, K, phi = jca(L, w)
    return (limp_rho(r, L["rho"], phi) if limp else r), K

def solve(stack, f, s, limp=False, rigid_back=False):
    """R2, tau, dissipation per element; arrays (nf, ns). s = sin^2 theta."""
    f = np.asarray(f, float); s = np.asarray(s, float); w = 2*np.pi*f
    kx = (w/C)[:, None]*np.sqrt(s); ct = np.sqrt(1-s); W = w[:, None]
    fl = [L for L in stack if L["t"] in ("wool", "air")]
    N = len(fl); n = 2+2*N                                   # R, (a,b)*N, T
    A = np.zeros(kx.shape+(n, n), complex); B = np.zeros(kx.shape+(n,), complex)
    Ya = np.broadcast_to(ct/Z0, kx.shape)
    media = []
    for L in fl:
        r, K = fluid(L, w, limp); r = r[:, None]; K = K[:, None]
        kz = np.sqrt(W**2*r/K-kx**2+0j); kz = np.where(kz.imag > 0, -kz, kz)
        media.append((kz/(W*r), np.exp(-1j*kz*L["d"])))     # admittance, one-way factor
    # interface list: jump impedances between consecutive fluid media (series sum of screens/plates)
    jumps = [0]*(N+1); el = [[] for _ in range(N+1)]; i = 0
    for q, L in enumerate(stack):
        if L["t"] in ("wool", "air"): i += 1; continue
        if L["t"] == "fab":
            z = np.broadcast_to(1/(1/L["Rs"]+1/(1j*W*L["m"])), kx.shape)
        else: z = 1j*W*L["m"]+L["D"]*kx**4/(1j*W)
        jumps[i] = jumps[i]+z; el[i].append((q, z))
    def left(i):   # p,v coefficient vectors on the left face of interface i, + rhs (incident)
        p = np.zeros(kx.shape+(n,), complex); v = p.copy(); p0 = v0 = 0
        if i == 0: p[..., 0] = 1; v[..., 0] = -Ya; p0, v0 = 1, Ya
        else:
            Y, e = media[i-1]; p[..., 2*i-1] = e; p[..., 2*i] = 1; v[..., 2*i-1] = Y*e; v[..., 2*i] = -Y
        return p, v, p0, v0
    def right(i):
        p = np.zeros(kx.shape+(n,), complex); v = p.copy()
        if i == N: p[..., n-1] = 1; v[..., n-1] = Ya
        else:
            Y, e = media[i]; p[..., 2*i+1] = 1; p[..., 2*i+2] = e; v[..., 2*i+1] = Y; v[..., 2*i+2] = -Y*e
        return p, v
    for i in range(N+1):
        pl, vl, p0, v0 = left(i); pr, vr = right(i); z = np.asarray(jumps[i])
        if i == N and rigid_back:
            A[..., 2*i, :] = vl; B[..., 2*i] = -v0; A[..., 2*i+1, n-1] = 1; continue
        A[..., 2*i, :] = pl-pr-(z[..., None] if z.ndim else z)*vr; B[..., 2*i] = -p0
        A[..., 2*i+1, :] = (vl-vr)*Z0; B[..., 2*i+1] = -v0*Z0
    x = np.linalg.solve(A, B[..., None])[..., 0]
    R2 = abs(x[..., 0])**2; tau = abs(x[..., n-1])**2; inc = Ya
    diss = {}
    I = lambda p, v: (p*v.conj()).real/inc
    for i in range(N+1):
        pr, vr = right(i); V = (vr*x[..., None, :][..., 0, :]).sum(-1)
        for q, z in el[i]: diss[q] = abs(V)**2*z.real/inc
    idx = [q for q, L in enumerate(stack) if L["t"] in ("wool", "air")]
    for i in range(N):
        pr, vr = right(i); pl, vl, _, _ = left(i+1)
        d = lambda c: (c*x).sum(-1)
        diss[idx[i]] = I(d(pr), d(vr))-I(d(pl), d(vl))
    return R2, tau, diss

def gl(n, thmax=78.):
    x, g = np.polynomial.legendre.leggauss(n); S = np.sin(np.radians(thmax))**2
    return S*(x+1)/2, g/2                                    # normalised average over s

def field(stack, f, n=400, thmax=78., **k):
    s, g = gl(n, thmax); out = [solve(stack, ff, s, **k) for ff in np.array_split(np.asarray(f), max(1, len(f)//40))]
    R = np.concatenate([o[0]@g for o in out]); T = np.concatenate([o[1]@g for o in out])
    D = {q: np.concatenate([o[2][q]@g for o in out]) for q in out[0][2]}
    return R, T, D

def biot(stack, f, s, E, loss=.3, nu=0., bonded=True, heavy=1.):
    """Full isotropic Biot, incompressible fibres. stack = fab, wool..., ply. E: function(rho)->Pa.
    Wool layers bonded to one another; free (unbonded) at the fabric; wool-plate bonded or not.
    state y=[ux,uz,wz(total flux displ),sigma_zz total,tau,p]"""
    fab, *ws, pl = stack; w = 2*np.pi*np.asarray(f, float); s = np.asarray(s, float)
    W = w[:, None]; kx = W/C*np.sqrt(s); Q = -1j*kx; o2 = W**2; sh = kx.shape
    T = np.broadcast_to(np.eye(6, dtype=complex), sh+(6, 6))
    for L in ws:
        r, K, phi = jca(L, w); r = r[:, None]; K = K[:, None]; rb = L["rho"]*heavy; rt = rb+phi*RHO
        Ec = E(L["rho"])*(1+1j*loss); G = Ec/2/(1+nu); lam = Ec*nu/(1+nu)/(1-2*nu); P = lam+2*G
        M = np.zeros(sh+(6, 6), complex)
        M[..., 0, 1] = -Q; M[..., 0, 4] = 1/G                          # ux'
        M[..., 1, 0] = -lam*Q/P; M[..., 1, 3] = 1/P; M[..., 1, 5] = 1/P   # uz'
        M[..., 2, 0] = -Q*(1-RHO/r); M[..., 2, 5] = -1/K-Q**2/(o2*r)   # wz'
        M[..., 3, 1] = -o2*(rt-RHO); M[..., 3, 2] = -o2*RHO; M[..., 3, 4] = -Q
        # tau' = -o2(rt ux + rho0 rx) - Q(sxx - p); rx=(Q p/o2 - rho0 ux)/r ; sxx=P Q ux+lam uz'
        M[..., 4, 0] = -o2*(rt-RHO**2/r)-Q*(P*Q-lam**2*Q/P)
        M[..., 4, 3] = -Q*lam/P; M[..., 4, 5] = -RHO*Q/r-Q*lam/P+Q
        M[..., 5, 1] = o2*(RHO-r); M[..., 5, 2] = o2*r                  # p'
        T = expm(M*L["d"])@T
    ct = np.sqrt(1-s); Zt = Z0/ct; jw = 1j*W
    zf = 1/(1/fab["Rs"]+1/(jw*fab["m"])); zp = jw*pl["m"]+pl["D"]*kx**4/jw
    # unknowns: ux0,uz0,R | back unknowns wp, a, b, pb ; bonded: sig=a,tau=b,ux=0,uz=wp ; unbonded: ux=a,uz=b,sig=-pb,tau=0
    A = np.zeros(sh+(7, 7), complex); B = np.zeros(sh+(7,), complex)
    # front state: wz=(1-R)/(jw Zt); p=1+R-zf*(1-R)/Zt ; sig=-p; tau=0
    c1 = T[..., :, 2]/(jw*Zt)[..., None]; dp = T[..., :, 5]-T[..., :, 3]
    A[..., :6, 0] = T[..., :, 0]; A[..., :6, 1] = T[..., :, 1]
    A[..., :6, 2] = -c1+dp*(1+zf/Zt)[..., None]
    B[..., :6] = -(c1+dp*(1-zf/Zt)[..., None])
    A[..., 2, 3] = -1; A[..., 5, 6] = -1
    if bonded: A[..., 1, 3] = -1; A[..., 3, 4] = -1; A[..., 4, 5] = -1
    else: A[..., 0, 4] = -1; A[..., 1, 5] = -1; A[..., 3, 6] = 1
    A[..., 6, 3] = (zp+Zt)*jw
    if bonded: A[..., 6, 4] = 1        # plate: (zp+Zt) v = -sigma_t
    else: A[..., 6, 6] = -1
    r_ = np.abs(A).max(-1, keepdims=True); A = A/r_; B = B/r_[..., 0]; cs = np.abs(A).max(-2, keepdims=True); A = A/cs
    x = np.linalg.solve(A, B[..., None])[..., 0]/cs[..., 0, :]
    return abs(x[..., 2])**2, abs(x[..., 3]*jw*Zt)**2
