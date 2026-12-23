"""Shared evaluator for the 2026-12-23 wall re-optimisation (key: re-optimise).
Uses soundroom unmodified: build_layers + tmm.layer_matrix. The only shortcut is that
the fabric screen T=[[1,Zf],[0,1]] is applied in closed form so many fabrics share one stack.
check_fast() proves the shortcut equals compute_wall. Reflected/TL band values are means over
the log-spaced grid, [lo,hi), exactly as scripts/compare_caps_presentation.py band().
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
from functools import lru_cache
from pathlib import Path
import numpy as np
from soundroom import tmm
from soundroom.config import AirGap, Fabric, Plywood, RockwoolLayer, WallSolverSettings, WallStack
from soundroom.constants import AIR
from soundroom.materials import sigma_bies_hansen
from soundroom.wall import build_layers, compute_wall

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "docs/research/figures/2026-12-23-reanalysis/re-optimise"
FAB_ALLOW = 3.0   # mm of depth reserved for the cloth, so the presented wall is exactly 234
COLS = ["r30_50", "r50_100", "r100_300", "r300_1k", "r1k_4k", "TL31_125", "r20_30", "r50_300"]
RB = [(30, 50), (50, 100), (100, 300), (300, 1000), (1000, 4000)]
OBJ = slice(0, 6)
FINE = WallSolverSettings(f_min=20, f_max=10000, n_freq=400, n_theta=64)

def wool(rho, mm, sc=1.0):
    return RockwoolLayer(density=rho, thickness=mm / 1000, sigma=None if sc == 1 else sc * sigma_bies_hansen(rho))

def make_stack(layers, ply, Rs, m, sc=1.0, cap_sc=None):
    """layers: list of ('w',rho,mm) | ('g',mm), room side first. sc scales wool sigma
    (cap_sc: separate scale for wool >= 100 kg/m3)."""
    L = []
    for x in layers:
        if x[0] == "g":
            if x[1] > 0: L.append(AirGap(thickness=x[1] / 1000))
        elif x[2] > 0:
            L.append(wool(x[1], x[2], cap_sc if (cap_sc is not None and x[1] >= 100) else sc))
    return WallStack(fabric=Fabric(Rs=float(Rs), areal_mass=m), layers=L, plywood=Plywood(thickness=ply / 1000))

def metrics(st, s=FINE):
    r = compute_wall(st, s)
    f = np.array(r["f"]); R = np.array(r["energy"]["reflected"]); T = np.array(r["TL"]["field"])
    b = lambda y, lo, hi: float(y[(f >= lo) & (f < hi)].mean())
    return np.array([b(R, *x) for x in RB] + [b(T, 31.5, 125), b(R, 20, 30), b(R, 50, 300)])

# ---- fast path -----------------------------------------------------------
F_ALL = np.geomspace(20, 10000, 150)
F = F_ALL[F_ALL < 4000]
TH, WT = tmm.paris_angles(32, 78.0)
Z0T = AIR.Z0 / np.cos(TH)
IT = np.where((F >= 31.5) & (F < 125))[0]
MB = np.array([((F >= lo) & (F < hi)) / ((F >= lo) & (F < hi)).sum() for lo, hi in RB + [(20, 30), (50, 300)]])

@lru_cache(maxsize=4000)
def _lm(kind, a, b, sc):
    if kind == "p":
        st = WallStack(fabric=Fabric(thickness=0), layers=[], plywood=Plywood(thickness=a / 1000))
    else:
        st = WallStack(fabric=Fabric(thickness=0), plywood=Plywood(thickness=0),
                       layers=[AirGap(thickness=a / 1000) if kind == "g" else wool(a, b, sc)])
    (L,), _ = build_layers(st)
    return tmm.layer_matrix(L, F, TH)

def fast(layers, ply, fabrics, sc=1.0):
    """-> array (n_fabric, 8) in COLS order."""
    T = _lm("p", ply, 0, 1.0)
    for x in reversed(layers):
        if x[-1] > 0:
            T = (_lm("g", x[1], 0, 1.0) if x[0] == "g" else _lm("w", x[1], x[2], sc)) @ T
    A, B, C, D = T[..., 0, 0], T[..., 0, 1], T[..., 1, 0], T[..., 1, 1]
    Z = (A * Z0T + B) / (C * Z0T + D)
    Rs = np.array([q[0] for q in fabrics], float)[:, None]; m = np.array([q[1] for q in fabrics], float)[:, None]
    jwm = 2j * np.pi * F[None] * m
    Zf = (Rs * jwm / (Rs + jwm))[..., None]
    X = Z[None] + Zf
    R = ((np.abs((X - Z0T) / (X + Z0T)) ** 2) @ WT) @ MB.T
    a, b, c, d = (q[IT] for q in (A, B, C, D)); z = Zf[:, IT]
    den = (a + z * c) + (b + z * d) / Z0T + Z0T * c + d
    tl = (-10 * np.log10((4 / np.abs(den) ** 2) @ WT)).mean(1)
    return np.column_stack([R[:, :5], tl, R[:, 5:]])

REFS = {  # name: (layers, ply, Rs, mass)
    "presented 160 cap": ([("w", 40, 200), ("w", 160, 25)], 6, 900, .3),
    "presented 100 cap": ([("w", 40, 200), ("w", 100, 25)], 6, 900, .3),
    "saved winner": ([("w", 30, 200), ("w", 160, 25)], 9, 300, .3),
    "wall A (control)": ([("w", 40, 200), ("w", 160, 25)], 9, 300, .3),
}

def control():
    st = WallStack(fabric=Fabric(thickness=.001), layers=[RockwoolLayer(density=40, thickness=.2), RockwoolLayer(density=160, thickness=.025)], plywood=Plywood(thickness=.009))
    r = compute_wall(st, FINE); x = metrics(st)
    tl = dict(zip(r["TL"]["octave"]["f"], r["TL"]["octave"]["field"]))[125.0]
    print(f"CONTROL refl50-300={x[7]:.4f} (0.269-0.270)  TL125={tl:.2f} (22.5-22.6)")
    if not (.2685 < x[7] < .2705 and 22.45 < tl < 22.65): raise SystemExit("control failed")
    p = metrics(make_stack(*REFS["presented 160 cap"][:2], 900, .3))
    if abs(p[0] - .562) > .001 or abs(p[4] - .159) > .001: raise SystemExit("presented wall mismatch")

def check_fast():
    s = WallSolverSettings(f_min=20, f_max=10000, n_freq=150, n_theta=32)
    tests = [v for v in REFS.values()] + [([("g", 25), ("w", 100, 25), ("g", 50), ("w", 50, 120)], 18, 0, .1), ([("w", 60, 150), ("g", 75)], 12, 2000, 1.0)]
    worst = np.zeros(8)
    for sc in (1, .5, 2):
        for L, p, Rs, m in tests:
            worst = np.maximum(worst, abs(fast(L, p, [(Rs, m)], sc)[0] - metrics(make_stack(L, p, Rs, m, sc), s)))
    print("fast vs compute_wall max abs diff:", np.array2string(worst, precision=2))
    if worst.max() > .02: raise SystemExit("fast path mismatch")
    worst = np.zeros(8)
    for L, p, Rs, m in tests:
        worst = np.maximum(worst, abs(fast(L, p, [(Rs, m)])[0] - metrics(make_stack(L, p, Rs, m))))
    print("150/32 vs 400/64 max abs diff:", np.array2string(worst, precision=2))
