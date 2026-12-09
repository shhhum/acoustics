"""Geometry-correction wrapper around the UNCHANGED roomphys/room.py (imported, not edited).

room.py's box is Lx=6.2 (x) by Ly=5.8 (y). Old (wrong) orientation: front wall = x=0 face (5.8 m wide),
depth along x (6.2 m). Corrected orientation: front wall = y=0 face (6.2 m wide), depth along y (5.8 m).
Because the shoebox is the same, the corrected room is obtained by placing sources/receivers/openings in the
rotated frame - the mode set, wall/floor admittances and modal damping are bit-identical.

What changes with the opening count (variant P: 2 openings, 4.2 m2; variant R: 3 openings, 6.3 m2):
  * ap_frac (aperture share folded into the uniform wall admittance): 0.09 * n/3
  * lumped zero-order (Helmholtz) leak: n parallel aperture impedances instead of 3
RoomG reproduces RM.Room exactly for n_ap=3, beta_scale=1, pos_resolved=False (asserted in selftest()).

Optional pos_resolved=True: removes the apertures from the uniform wall fold-in and adds them back as
patches at their actual positions (modal damping term 0.75*A_k*(beta_ap-beta_wall)*<psi_n^2>_k/Lambda_n),
so a mode with a pressure node at an opening is no longer damped by it. This is an extension, not part of
the original model, used only as a sensitivity on 'what the opening position does'.
"""
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# venue-exact copy: Lx/Ly come from room.py (env ROOM_LX/ROOM_LY); opening centre from env OPEN_C (m from front wall).
OPEN_C = float(os.environ.get('OPEN_C', '2.8'))
import room as RM
from room import Lx, Ly, c, rho, p_half

class RoomG(RM.Room):
    def __init__(s, Lz=2.84, n_ap=3, beta_scale=1.0, pos_resolved=False, ap_pts=None, afloor=0.03, fmax=450):
        s.n_ap = n_ap; s.af = 0.09 * n_ap / 3; s.bs = beta_scale
        s.Lz = Lz; s.V = Lx * Ly * Lz; Sx = Ly * Lz; Sy = Lx * Lz; Sz = Lx * Ly; s.Sx, s.Sy, s.Sz = Sx, Sy, Sz
        ML = []
        for nx in range(16):
            for ny in range(15):
                for nz in range(9):
                    if nx == ny == nz == 0: continue
                    fn = c / 2 * np.sqrt((nx / Lx) ** 2 + (ny / Ly) ** 2 + (nz / Lz) ** 2)
                    if fn < fmax: ML.append((fn, nx, ny, nz))
        s.ML = np.array(ML)
        r = lambda k: np.where(k > 0, 2, 1)
        s.Lam = np.prod(np.where(s.ML[:, 1:] > 0, 0.5, 1.0), axis=1)
        s.Sw = 2 * (Sx + Sy)
        bf = afloor / 8
        if not pos_resolved:
            bw = np.array([s.rb(f) for f in s.ML[:, 0]])
            s.d = c / (2 * s.V) * (bw * 2 * Sx * r(s.ML[:, 1]) + bw * 2 * Sy * r(s.ML[:, 2]) + bf * 2 * Sz * r(s.ML[:, 3]))
        else:
            bw0 = np.array([s.bs * RM.rebeta(min(RM.alpha_wall(f), 0.9)) for f in s.ML[:, 0]])
            d = c / (2 * s.V) * (bw0 * 2 * Sx * r(s.ML[:, 1]) + bw0 * 2 * Sy * r(s.ML[:, 2]) + bf * 2 * Sz * r(s.ML[:, 3]))
            Ak = s.af * s.Sw / n_ap
            for P in ap_pts:
                psi2 = np.mean(s.psi(P) ** 2, axis=0) / s.Lam
                d = d + c / (2 * s.V) * 0.75 * Ak * (s.bs * RM.beta_ap - bw0) * psi2
            s.d = d
        s.Sap = 6.3 / 3; s.a_eq = np.sqrt(s.Sap / np.pi); s.leff = 0.234 + 2 * 0.85 * s.a_eq
    def rb(s, f):
        return s.bs * ((1 - s.af * 0.75) * RM.rebeta(min(RM.alpha_wall(f), 0.9)) + s.af * 0.75 * RM.beta_ap)
    def Y0(s, f):
        w = 2 * np.pi * f; C = s.V / (rho * c ** 2); k = w / c
        Rr = rho * c * (k * s.a_eq) ** 2 / 2 / s.Sap; Zap = Rr + 1j * w * rho * s.leff / s.Sap
        rbw = np.array([s.rb(x) for x in np.atleast_1d(f)])
        Gw = rbw * (s.Sw * (1 - s.af * 0.75)) / (rho * c) + 2 * s.Sz * (0.03 / 8) / (rho * c)
        return 1j * w * C + s.n_ap / Zap + Gw

# ---------------- geometry definitions ----------------
ZS = [0.5, 1.05, 1.6]; OFF = [-0.35, 0, 0.35]   # opening sample points (1.0 m wide x 2.1 m high, sill at floor)
def seats(geom, z, nx=8, ny=8):
    if geom == 'old':   # old frame: depth along x (1.5..5.0 from front wall x=0), width along y (1.0..4.8)
        return np.array([(d, w, z) for d in np.linspace(1.5, 5.0, nx) for w in np.linspace(1.0, 4.8, ny)])
    return np.array([(w, d, z) for d in np.linspace(1.5, Ly - 0.8, ny) for w in np.linspace(1.0, Lx - 1.0, nx)])  # same wall margins
def openings(geom, variant):
    if geom == 'old':
        return {'side y=0': np.array([(3.1 + o, 0.02, z) for o in OFF for z in ZS]),
                'side y=5.8': np.array([(3.1 + o, 5.78, z) for o in OFF for z in ZS]),
                'rear x=6.2': np.array([(6.18, 2.9 + o, z) for o in OFF for z in ZS])}
    A = {'side L (x=0)': np.array([(0.02, OPEN_C + o, z) for o in OFF for z in ZS]),
         'side R (x=Lx)': np.array([(Lx - 0.02, OPEN_C + o, z) for o in OFF for z in ZS])}
    if variant == 'R':
        A['rear (y=Ly)'] = np.array([(Lx / 2 + o, Ly - 0.02, z) for o in OFF for z in ZS])
    return A
def room(geom, variant, beta_scale=1.0, pos_resolved=False, Lz=2.84):
    n = 3 if (geom == 'old' or variant == 'R') else 2
    return RoomG(Lz, n_ap=n, beta_scale=beta_scale, pos_resolved=pos_resolved,
                 ap_pts=list(openings(geom, variant).values()))
# source convention (review scripts): acoustic centre 0.78 m out from the front (rear) wall, 0.5 m from the
# side wall, z = 0.25 m for a single low driver; 2 drivers per corner at z 0.25 + 0.90.
DF = 0.78; DS = 0.5
def P(geom, depth, across, z):
    return (depth, across, z) if geom == 'old' else (across, depth, z)
def width(geom): return 5.8 if geom == 'old' else Lx
def depth(geom): return 6.2 if geom == 'old' else Ly
def front_corners(g, z=0.25): W = width(g); return [(P(g, DF, DS, z), 1), (P(g, DF, W - DS, z), 1)]
def rear_corners(g, w=1, z=0.25): D = depth(g); W = width(g); return [(P(g, D - DF, DS, z), w), (P(g, D - DF, W - DS, z), w)]
def front_quarter(g, z=0.25): W = width(g); return [(P(g, DF, W / 4, z), 1), (P(g, DF, 3 * W / 4, z), 1)]
def rear_quarter(g, z=0.25): D = depth(g); W = width(g); return [(P(g, D - DF, W / 4, z), 1), (P(g, D - DF, 3 * W / 4, z), 1)]
def canc(a, tau): return (lambda F, a=a, tau=tau: -a * np.exp(-2j * np.pi * np.asarray(F, float) * tau))
def layouts(g, a, tau):
    return {
        'a front corners (2 drv)': front_corners(g),
        'b front corners 2/corner (4 drv, z.25+.90)': front_corners(g, 0.25) + front_corners(g, 0.90),
        'c front corners + rear-corner canceller': front_corners(g) + rear_corners(g, canc(a, tau)),
        'd front corners + rear quarter pair in phase': front_corners(g) + rear_quarter(g),
        'dH layout H (front+rear quarter pts, in phase)': front_quarter(g) + rear_quarter(g),
        'e front pair at quarter points of front wall': front_quarter(g),
    }
def norm(srcs):  # equal total volume velocity: sum |g| (at 40 Hz) = 1
    t = sum(abs(g(np.array([40.]))[0]) if callable(g) else abs(g) for _, g in srcs)
    return [(p, (lambda F, g=g, t=t: g(F) / t) if callable(g) else g / t) for p, g in srcs]

def selftest():
    F = np.array([25, 28, 30, 35, 40, 50, 60, 80.]); S = RM.grid(1.6)
    src = [((0.5, 0.5, 0.5), 1), ((0.5, 5.3, 0.5), 1)]
    a = RM.Room(2.84).H(F, src, S); b = RoomG(2.84, n_ap=3).H(F, src, S)
    err = np.max(np.abs(a - b) / np.abs(a)); assert err < 1e-12, err
    return err
if __name__ == '__main__':
    print('selftest RoomG(n_ap=3) vs unchanged room.Room: max rel diff', selftest())
