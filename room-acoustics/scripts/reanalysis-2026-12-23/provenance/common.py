"""Shared fast engine for the provenance re-analysis (2026-12-23, Claude Opus 5.6).

Uses soundroom's own layer matrices (cached per density x thickness) so thousands of stacks
can be ranked; check_fast() asserts equality with soundroom.wall.compute_wall.
Control (abort on mismatch): wall A = fabric 1 mm | 40K x 200 | 160K x 25 | ply 9 mm.
"""
import itertools
from functools import lru_cache
from pathlib import Path
import numpy as np
from soundroom import materials as mat, porous, tmm
from soundroom.config import AirGap, Fabric, Plywood, RockwoolLayer, WallSolverSettings, WallStack
from soundroom.constants import AIR
from soundroom.wall import compute_wall

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "docs/research/figures/2026-12-23-reanalysis/provenance"
S_UI = WallSolverSettings(f_min=20, f_max=10000, n_freq=400, n_theta=64)      # compare_caps settings
S_SW = WallSolverSettings(f_min=31.5, f_max=8000, n_freq=160, n_theta=32)     # sweep_wall.py settings


def wall(layers, fab_mm=1.0, ply_mm=9.0, Rs=None):
    """layers: list of (density, mm); density 0 = air gap. Room side first."""
    ls = [AirGap(thickness=t / 1000) if d == 0 else RockwoolLayer(density=d, thickness=t / 1000) for d, t in layers]
    return WallStack(fabric=Fabric(thickness=fab_mm / 1000, Rs=Rs), layers=ls, plywood=Plywood(thickness=ply_mm / 1000))


def bm(f, y, lo, hi):
    f, y = np.asarray(f), np.asarray(y); m = (f >= lo) & (f < hi)
    return float(y[m].mean())


def metrics(st, S=S_UI):
    r = compute_wall(st, S)
    f, R, tau = r["f"], r["energy"]["reflected"], r["energy"]["transmitted"]
    oc = dict(zip(r["TL"]["octave"]["f"], r["TL"]["octave"]["field"]))
    ao = dict(zip(r["alpha_air"]["octave"]["f"], r["alpha_air"]["octave"]["field"]))
    return dict(f=np.array(f), R=np.array(R), tau=np.array(tau), TLf=np.array(r["TL"]["field"]), TLo=oc, ao=ao,
                lo=bm(f, R, 50, 300), tl=float(np.mean([oc[63.0], oc[125.0], oc[250.0]])),
                sd=r["markers"]["total_sigma_d_over_rho_c"], warn=r["warnings"], raw=r)


def control():
    m = metrics(wall([(40, 200), (160, 25)]))
    ok = 0.2685 <= m["lo"] <= 0.2705 and 22.4 <= m["TLo"][125.0] <= 22.7
    print(f"CONTROL wall A: refl50-300={m['lo']:.4f} (rec .269-.270)  TL125={m['TLo'][125.0]:.2f} (rec 22.5-22.6)  {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("control failed")


class Fast:
    """Reflected fraction on a coarse grid; sig(density)->flow resistivity; porous model jca|miki."""
    def __init__(s, sig=None, fab=(300.0, 0.3), ply_mm=9.0, f=None, nt=32, model="jca"):
        s.f = np.geomspace(20, 1000, 96) if f is None else f
        s.th, s.w = tmm.paris_angles(nt, 78.0)
        s.sig = sig or (lambda d: mat.sigma_bies_hansen(d)); s.model = model
        s.Z0 = (AIR.Z0 / np.cos(s.th))[None, :]
        p = Plywood(thickness=ply_mm / 1000)
        D = mat.plate_bending_stiffness(p.E, p.thickness, p.nu, p.loss)
        s.ply = tmm.layer_matrix(tmm.PlateLayer(p.surface_mass, D), s.f, s.th)
        s.set_fabric(*fab); s.c = {}
    def set_fabric(s, Rs, m): s.fab = tmm.layer_matrix(tmm.ScreenLayer(Rs, m), s.f, s.th)
    def M(s, d, t):
        if (d, t) not in s.c:
            if d == 0: fn = tmm.air_model()
            elif s.model == "miki": fn = lambda f, q=s.sig(d): porous.miki(f, q)
            else:
                p = mat.jca_from_density(d, sigma=s.sig(d)); fn = lambda f: porous.jca(f, p)
            s.c[d, t] = tmm.layer_matrix(tmm.FluidLayer(t / 1000, fn), s.f, s.th)
        return s.c[d, t]
    def refl(s, layers):
        Z = np.broadcast_to(s.Z0, (len(s.f), len(s.th))) + s.ply[..., 0, 1]
        for d, t in reversed(layers):
            T = s.M(d, t); Z = (T[..., 0, 0] * Z + T[..., 0, 1]) / (T[..., 1, 0] * Z + T[..., 1, 1])
        Z = Z + s.fab[..., 0, 1]
        return (np.abs((Z - s.Z0) / (Z + s.Z0)) ** 2) @ s.w


def seqs(dens, n, kmax, monotone=True):
    """All stacks of n 25-mm panels in 1..kmax contiguous blocks (adjacent blocks differ)."""
    for k in range(1, kmax + 1):
        ds = itertools.combinations(sorted(dens), k) if monotone else \
            (p for p in itertools.product(dens, repeat=k) if all(a != b for a, b in zip(p, p[1:])))
        for d in ds:
            for cut in itertools.combinations(range(1, n), k - 1):
                e = (0,) + cut + (n,)
                yield tuple((d[i], 25 * (e[i + 1] - e[i])) for i in range(k))


def with_gap(st, g):
    """st, plus a gap g mm at every interface behind at least one wool layer."""
    for i in range(1, len(st) + 1):
        yield st[:i] + ((0, g),) + st[i:]


def name(st): return "|".join(f"g{t}" if d == 0 else f"{d}x{t}" for d, t in st)
