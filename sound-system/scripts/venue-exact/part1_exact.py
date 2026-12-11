# Part 1: corrected geometry (front = 6.2 m face, depth 5.8 m, side openings at 2.8 m from the front).
# Configs: old* (old orientation, same source/seat conventions as the new runs - isolates the rotation),
# P (2 side openings, 4.2 m2), R (2 side + rear opening, 6.3 m2); P-pos/R-pos = position-resolved opening damping.
import numpy as np, json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
TAG = os.environ.get('TAG', 'run')
from geom import *
FT = np.array([25, 28, 30, 35, 40, 45, 50, 55, 59, 63, 70, 80.])
FO = np.arange(25, 60.01, 0.5)
Z = [0.3, 0.9, 1.6]
CFG = [('P', 'new', 'P', False), ('P-pos', 'new', 'P', True)]   # venue-exact: solid rear wall confirmed -> P only
if len(sys.argv) > 1: CFG = [c for c in CFG if c[0] in sys.argv[1:]]
TAUS = np.arange(0.012, 0.02201, 0.0005); AS = np.arange(0.40, 1.001, 0.05)
def Jfun(h):
    Ld = 20 * np.log10(np.abs(h)); G = 10 * np.log10(np.mean(10 ** (Ld / 10), 1))
    return Ld.std(1).mean() + G.std(), Ld.std(1).mean(), G.std()
def scan(Rm, g, S, pols=(-1,)):
    Hf = Rm.H(FO, front_corners(g), S); Hr = Rm.H(FO, rear_corners(g), S)
    best = None; grid_J = {}
    for pol in pols:
        for a in AS:
            for tau in TAUS:
                k = a * pol * np.exp(-2j * np.pi * FO * tau)
                J = Jfun(Hf + k[:, None] * Hr)
                grid_J[(pol, round(a, 2), round(tau * 1e3, 1))] = J[0]
                if best is None or J[0] < best[0]: best = (J[0], pol, round(a, 2), round(tau, 4), J[1], J[2])
    J0 = Jfun(Hf)
    return best, J0, grid_J, Hf, Hr
def metrics(Rm, g, variant, srcs):
    srcs = norm(srcs)
    S = np.concatenate([seats(g, z) for z in Z]); nz = len(seats(g, 1.6))
    h = Rm.H(FT, srcs, S); Ld = 20 * np.log10(np.abs(h) / p_half(FT)[:, None])
    pm = lambda L: 10 * np.log10(np.mean(10 ** (L / 10), 1))
    st = slice(2 * nz, 3 * nz)
    out = dict(G_stand=pm(Ld[:, st]), G_pool=pm(Ld), G_seat=pm(Ld[:, nz:2 * nz]), G_lie=pm(Ld[:, :nz]),
               sd_pool=Ld.std(1), sd_stand=Ld[:, st].std(1),
               dec_pool=pm(Ld) - np.percentile(Ld, 10, axis=1), dec_stand=pm(Ld[:, st]) - np.percentile(Ld[:, st], 10, axis=1))
    Fa = np.arange(25, 80.01, 1.)
    ha = Rm.H(Fa, srcs, S); Ga = 10 * np.log10(np.mean(np.abs(ha) ** 2, 1))
    leak = {}
    for k, Pp in openings(g, variant).items():
        hp = Rm.H(FT, srcs, Pp); hpa = Rm.H(Fa, srcs, Pp)
        lev = 10 * np.log10(np.mean(np.abs(hp) ** 2, 1)) - 10 * np.log10(np.mean(np.abs(h) ** 2, 1))
        band = 10 * np.log10(np.mean(np.mean(np.abs(hpa) ** 2, 1))) - 10 * np.log10(np.mean(10 ** (Ga / 10)))
        leak[k] = dict(rel=lev, band25_80=band)
    out['leak'] = leak
    return out
fi = lambda f: int(np.argmin(abs(FT - f)))
RES = {}
for name, g, var, pr in CFG:
    Rm = room(g, var, pos_resolved=pr)
    S = np.concatenate([seats(g, z) for z in Z]); S2 = np.concatenate([seats(g, z) for z in (1.6, 0.9)])
    best, J0, gridJ, Hf, Hr = scan(Rm, g, S, pols=(-1, 1))
    best2, _, _, _, _ = scan(Rm, g, S2)
    _, pol, a, tau, sdm, fl = best
    print(f"\n[{TAG}] Lx {Lx} Ly {Ly} opening centre {OPEN_C} m  beta_ap {RM.beta_ap}")
    lo = np.argsort(Rm.ML[:, 0]); lo = lo[Rm.ML[lo, 0] < 65]
    print("modes <65 Hz (f Hz (nx,ny,nz) Q): " + '; '.join(f"{Rm.ML[i,0]:.2f} ({int(Rm.ML[i,1])},{int(Rm.ML[i,2])},{int(Rm.ML[i,3])}) Q{np.pi*Rm.ML[i,0]/Rm.d[i]:.1f}" for i in lo))
    print(f"\n==================== {name} (geom {g}, openings {var}, pos-resolved {pr}) ====================")
    print(f"canceller optimum (3 heights pooled, both polarities scanned): pol {pol:+d} a {a:.2f} tau {tau*1e3:.1f} ms  J {best[0]:.2f} (mean seat-sd {sdm:.2f} + flat-sd {fl:.2f}); front-only J {J0[0]:.2f} ({J0[1]:.2f}+{J0[2]:.2f})")
    print(f"canceller optimum (1.6+0.9 only, old objective seats): a {best2[2]:.2f} tau {best2[3]*1e3:.1f} ms J {best2[0]:.2f}")
    # robustness (fixed a): delay +-1, +-3 ms; beta +-30 %
    rob = {}
    for dt in (-3, -1, 0, 1, 3):
        t = tau + dt * 1e-3; k = a * pol * np.exp(-2j * np.pi * FO * t)
        rob[f'tau{dt:+d}'] = Jfun(Hf + k[:, None] * Hr)[0]
    for bsc in (0.7, 1.3):
        Rb = RoomG(2.84, n_ap=Rm.n_ap, beta_scale=bsc, pos_resolved=pr, ap_pts=list(openings(g, var).values()))
        k = a * pol * np.exp(-2j * np.pi * FO * tau)
        Hfb = Rb.H(FO, front_corners(g), S); Hrb = Rb.H(FO, rear_corners(g), S)
        rob[f'beta x{bsc} (fixed a,tau)'] = Jfun(Hfb + k[:, None] * Hrb)[0]
        rob[f'beta x{bsc} front-only'] = Jfun(Hfb)[0]
        bb, _, _, _, _ = scan(Rb, g, S)
        rob[f'beta x{bsc} re-opt'] = (bb[0], bb[2], bb[3] * 1e3)
    print("robustness J (lower=better; front-only %.2f): " % J0[0] + '; '.join(f"{k}: " + (f"{v:.2f}" if np.isscalar(v) else f"J {v[0]:.2f} @ a {v[1]:.2f} tau {v[2]:.1f}") for k, v in rob.items()))
    # J map along tau at a, and along a at tau
    print("  J vs tau (a fixed): " + ' '.join(f"{t:.1f}:{gridJ[(pol, a, t)]:.1f}" for t in np.round(TAUS * 1e3, 1)[::2]))
    print("  J vs a (tau fixed): " + ' '.join(f"{x:.2f}:{gridJ[(pol, round(x,2), round(tau*1e3,1))]:.1f}" for x in AS[::2]))
    L = layouts(g, a, tau)
    RES[name] = dict(canc=dict(pol=pol, a=a, tau_ms=tau * 1e3, J=best[0], J_front=J0[0], a_2h=best2[2], tau_2h=best2[3] * 1e3), rob={k: (v if np.isscalar(v) else list(v)) for k, v in rob.items()}, lay={})
    for ln, srcs in L.items():
        m = metrics(Rm, g, var, srcs)
        RES[name]['lay'][ln] = {k: (v.tolist() if isinstance(v, np.ndarray) else {kk: dict(rel=vv['rel'].tolist(), band25_80=float(vv['band25_80'])) for kk, vv in v.items()}) for k, v in m.items()}
        print(f"\n### {ln}")
        print("  G stand 1.6 : " + ' '.join(f"{x:+5.1f}" for x in m['G_stand']))
        print("  G pooled    : " + ' '.join(f"{x:+5.1f}" for x in m['G_pool']))
        print("  G seat 0.9  : " + ' '.join(f"{x:+5.1f}" for x in m['G_seat']))
        print("  G lie 0.3   : " + ' '.join(f"{x:+5.1f}" for x in m['G_lie']))
        print("  pooled sd @28/40/45/50: " + '/'.join(f"{m['sd_pool'][fi(f)]:.1f}" for f in (28, 40, 45, 50)) +
              " | decile deficit @28/40/45/50: " + '/'.join(f"{m['dec_pool'][fi(f)]:.1f}" for f in (28, 40, 45, 50)) +
              " | standing sd " + '/'.join(f"{m['sd_stand'][fi(f)]:.1f}" for f in (28, 40, 45, 50)) +
              " dec " + '/'.join(f"{m['dec_stand'][fi(f)]:.1f}" for f in (28, 40, 45, 50)))
        for k, v in m['leak'].items():
            print(f"  opening {k:15s} rel seat-avg @28/40/50: " + '/'.join(f"{v['rel'][fi(f)]:+.1f}" for f in (28, 40, 50)) + f" | band 25-80 {v['band25_80']:+.1f}")
print("\nfreqs", FT.tolist())
json.dump(RES, open(os.path.join(HERE, 'out', f'part1_{TAG}.json'), 'w'), indent=1, default=float)
