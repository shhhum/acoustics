"""Shared helpers for the 2026-12-23 code-review re-analysis. Control reproduced on import; aborts on mismatch."""
from pathlib import Path
import numpy as np
from soundroom import tmm, porous
from soundroom.config import AirGap, Fabric, Plywood, RockwoolLayer, WallSolverSettings, WallStack
from soundroom.constants import AIR
from soundroom.wall import build_layers, compute_wall
OUT = Path(__file__).resolve().parents[3] / "docs/research/figures/2026-12-23-reanalysis/code-review"
S = WallSolverSettings(f_min=20, f_max=10000, n_freq=400, n_theta=64)
def stack(cap=160, fab=None, ply=6, front=40, d1=200, d2=25, reverse=False, **rw):
    L = [RockwoolLayer(density=front, thickness=d1/1000, **rw)] + ([RockwoolLayer(density=cap, thickness=d2/1000, **rw)] if d2 else [])
    return WallStack(fabric=fab or Fabric(thickness=.003), layers=L[::-1] if reverse else L, plywood=Plywood(thickness=ply/1000))
def band(f, y, lo, hi):
    f, y = np.asarray(f), np.asarray(y); return float(np.mean(y[(f >= lo) & (f < hi)]))
def tl_oct(r, fc=125.0): return dict(zip(r["TL"]["octave"]["f"], r["TL"]["octave"]["field"]))[fc]
def control():
    r = compute_wall(stack(160, Fabric(thickness=.001), 9), S)
    a, b = band(r["f"], r["energy"]["reflected"], 50, 300), tl_oct(r)
    print(f"CONTROL refl 50-300 {a:.4f} (0.269-0.270)  TL125 {b:.2f} (22.5-22.6)")
    if not (.2685 <= a <= .2705 and 22.45 <= b <= 22.65): raise SystemExit("control failed")
control()
