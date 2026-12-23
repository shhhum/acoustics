"""Independent equivalent-fluid + TMM (no soundroom imports). e^{+jwt}. Audit 2026-12-23, key porous-physics.
Written from Johnson et al. 1987 / Champoux-Allard 1991 in dynamic-tortuosity form (not the code's form),
Miki in original f/sigma units, Delany-Bazley in ORIGINAL 1970 units (rho0 f/sigma), Stinson/Zwikker-Kosten
circular-pore exact solution, Panneton (2007) limp-frame density."""
import numpy as np
from scipy.special import jve
RHO, C, ETA, KAP, GAM, CP, P0 = 1.204, 343.0, 1.82e-5, 0.0257, 1.4, 1006.0, 101325.0
Z0 = RHO * C

def bh(rho, d=8e-6): return 3.18e-9 * rho**1.53 / d**2
def strutt(rho, a=3e-6, rf=2700.): return 4.4 * ETA * (rho / rf)**1.59 / a**2

def params(rho, sigma=None, phi=None, a=None, L=None, Lp=None, lam_mult=1.0, lp_mult=1.0):
    s = bh(rho) if sigma is None else sigma
    phi = 1 - rho / 2600. if phi is None else phi
    a = (1.05 if rho >= 90 else 1.0) if a is None else a
    L = np.sqrt(8 * a * ETA / (s * phi)) * lam_mult if L is None else L
    Lp = 2 * L * lp_mult if Lp is None else Lp
    return dict(s=s, phi=phi, a=a, L=L, Lp=Lp, rho=rho)

def jca(f, p, limp=False):
    w = 2 * np.pi * np.asarray(f, float); nu = ETA / RHO; Pr = ETA * CP / KAP
    q0 = ETA / p["s"]                       # static viscous permeability
    al = p["a"] + nu * p["phi"] / (1j * w * q0) * np.sqrt(1 + 1j * w / nu * (2 * p["a"] * q0 / (p["phi"] * p["L"]))**2)
    qt = p["phi"] * p["Lp"]**2 / 8          # thermal permeability, JCA assumption
    nut = nu / Pr
    alt = 1 + nut * p["phi"] / (1j * w * qt) * np.sqrt(1 + 1j * w / nut * (2 * qt / (p["phi"] * p["Lp"]))**2)
    r = RHO * al / p["phi"]
    K = GAM * P0 / p["phi"] / (GAM - (GAM - 1) / alt)
    if limp:
        rt = p["rho"] + p["phi"] * RHO
        r = (rt * r - RHO**2) / (rt + r - 2 * RHO)
    k = w * np.sqrt(r / K); k = np.where(k.imag > 0, -k, k)
    return r * w / k, k                     # Zc = rho*w/k keeps Zc,k on the same branch

def miki(f, s):
    x = np.asarray(f, float) / s; w = 2 * np.pi * np.asarray(f, float)
    m = 1e3
    return (Z0 * (1 + 5.50 * (m*x)**-.632 - 8.43j * (m*x)**-.632),
            w / C * (1 + 7.81 * (m*x)**-.618 - 11.41j * (m*x)**-.618))

def db70(f, s):
    x = RHO * np.asarray(f, float) / s; w = 2 * np.pi * np.asarray(f, float)
    return Z0 * (1 + .0571 * x**-.754 - .087j * x**-.732), w / C * (1 + .0978 * x**-.700 - .189j * x**-.595)

def zk(f, R, phi):
    """exact circular pores radius R (straight, alpha=1): sigma = 8 eta/(phi R^2), L = L' = R"""
    w = 2 * np.pi * np.asarray(f, float)
    G = lambda s: (lambda u: 2 / u * jve(1, u) / jve(0, u))(s * np.sqrt(-1j))
    sv = R * np.sqrt(w * RHO / ETA); st = sv * np.sqrt(ETA * CP / KAP)
    r = RHO / (1 - G(sv)) / phi; K = GAM * P0 / (1 + (GAM - 1) * G(st)) / phi
    k = w * np.sqrt(r / K); k = np.where(k.imag > 0, -k, k)
    return r * w / k, k

def wall(f, layers, Rs, ply_mm, m_f=0.3, nth=64, thmax=78., nth_tl=256, E=8e9, nu=.3, eta=.03, rp=600.):
    """layers: list of (d, fn or 'air'). Returns reflected fraction (nth angles), tau field, TL field (nth_tl)."""
    f = np.asarray(f, float); w = 2 * np.pi * f
    def abcd(th):
        kx = w[:, None] / C * np.sin(th); A = np.ones_like(kx, complex); B = 0*A; Cc = 0*A; D = 1+0*A
        def mul(a, b, c, d):
            nonlocal A, B, Cc, D
            A, B, Cc, D = A*a + B*c, A*b + B*d, Cc*a + D*c, Cc*b + D*d
        jm = 1j * w[:, None] * m_f
        mul(1, Rs * jm / (Rs + jm), 0, 1)
        for d, fn in layers:
            Zc, k = (np.full(f.size, Z0, complex), (w / C).astype(complex)) if isinstance(fn, str) else fn(f)
            Zc, k = Zc[:, None], k[:, None]
            kz = np.sqrt(k**2 - kx**2 + 0j); kz = np.where(kz.imag > 0, -kz, kz); Z = Zc * k / kz
            mul(np.cos(kz*d), 1j*Z*np.sin(kz*d), 1j*np.sin(kz*d)/Z, np.cos(kz*d))
        h = ply_mm / 1000; Db = E * h**3 * (1 + 1j*eta) / 12 / (1 - nu**2)
        mul(1, 1j * (w[:, None] * rp * h - Db * kx**4 / w[:, None]), 0, 1)
        zt = Z0 / np.cos(th); den = A + B/zt + Cc*zt + D
        return (A + B/zt - Cc*zt - D) / den, 2 / den
    def avg(n):
        th = (np.arange(n) + .5) / n * np.deg2rad(thmax); W = np.sin(2*th); W /= W.sum(); r, t = abcd(th)
        return abs(r)**2 @ W, abs(t)**2 @ W
    R2, tau = avg(nth); _, t2 = avg(nth_tl)
    return R2, tau, -10 * np.log10(t2)

F = np.geomspace(20, 10000, 400)
BANDS = [(20, 50), (50, 100), (100, 300), (300, 1000), (1000, 4000), (50, 300)]
def band(y, lo, hi, f=F): m = (f >= lo) & (f < hi); return float(np.mean(np.asarray(y)[m]))
