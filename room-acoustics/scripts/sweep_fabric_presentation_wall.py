"""Which fabric matches the presentation wall (slide 06C)?

Wall (room -> venue): fabric | 40K x 200 mm | 160K or 100K x 25 mm | plywood 6 mm.
The slide's curves were computed with fabric 3 mm at sigma 300 kPa.s/m2, i.e. a
specific airflow resistance Rs = 900 Pa.s/m and 0.3 kg/m2. This sweeps Rs (and,
separately, areal mass) on that wall and reports reflected-energy band means and
field transmission loss, so a real fabric can be judged against the slide.

Controls (abort on mismatch):
  1. wall A, fabric 1 mm / ply 9 mm: refl 50-300 = 0.269-0.270, TL125 = 22.5-22.6
  2. slide wall, fabric 3 mm: band means of docs/decisions.md 2026-12-06 table

Run:  cd sim && uv run python ../scripts/sweep_fabric_presentation_wall.py
Provenance: written 2026-12-23 (Claude Fable 5.2, asked by Andrew Shum).
Outputs: docs/research/figures/2026-12-23-fabric-on-presentation-wall/
"""
import csv
from pathlib import Path

import numpy as np

from soundroom.config import Fabric, Plywood, RockwoolLayer, WallSolverSettings, WallStack
from soundroom.wall import compute_wall

OUT = Path(__file__).resolve().parent.parent / "docs/research/figures/2026-12-23-fabric-on-presentation-wall"
S = WallSolverSettings(f_min=20, f_max=10000, n_freq=400, n_theta=64)
BANDS = [(20, 30), (30, 50), (50, 100), (100, 150), (150, 300), (300, 1000), (1000, 4000), (4000, 10000)]


def stack(cap, fabric, ply_mm=6):
    return WallStack(fabric=fabric,
                     layers=[RockwoolLayer(name="40K", density=40, thickness=0.200),
                             RockwoolLayer(name=f"{cap}K", density=cap, thickness=0.025)],
                     plywood=Plywood(thickness=ply_mm / 1000))


def band(f, y, lo, hi):
    f, y = np.asarray(f), np.asarray(y)
    return float(np.mean(y[(f >= lo) & (f < hi)]))


def rows(r):
    f = r["f"]
    return ([band(f, r["energy"]["reflected"], lo, hi) for lo, hi in BANDS],
            [band(f, r["TL"]["field"], lo, hi) for lo, hi in BANDS])


def controls():
    r = compute_wall(stack(160, Fabric(thickness=0.001), 9), S)
    refl = band(r["f"], r["energy"]["reflected"], 50, 300)
    tl125 = dict(zip(r["TL"]["octave"]["f"], r["TL"]["octave"]["field"]))[125.0]
    print(f"control 1: refl 50-300 = {refl:.3f} (recorded 0.269/0.270), TL125 = {tl125:.1f} (recorded 22.5/22.6)")
    assert abs(refl - 0.2695) < 0.002 and abs(tl125 - 22.55) < 0.15
    refl_b, _ = rows(compute_wall(stack(160, Fabric(thickness=0.003)), S))
    rec = [0.620, 0.562, 0.401, 0.207, 0.106, 0.111, 0.159]
    print("control 2: slide wall 160 cap refl", [f"{x:.3f}" for x in refl_b[:7]], "recorded", rec)
    assert all(abs(a - b) < 0.002 for a, b in zip(refl_b, rec))


def main():
    controls()
    OUT.mkdir(parents=True, exist_ok=True)
    hdr = ["cap", "Rs_Pa_s_per_m", "areal_mass_kg_m2"] + [f"refl_{lo}-{hi}" for lo, hi in BANDS] + [f"TL_{lo}-{hi}" for lo, hi in BANDS]
    out = []
    for cap in (160, 100):
        print(f"\ncap {cap}K, mass 0.3 kg/m2 -- reflected fraction by band, then TL 50-100 / 100-150")
        print("   Rs | " + " ".join(f"{lo}-{hi}".rjust(9) for lo, hi in BANDS))
        for Rs in (0, 25, 50, 100, 200, 300, 400, 600, 900, 1200, 1800):
            rf, tl = rows(compute_wall(stack(cap, Fabric(Rs=float(Rs), areal_mass=0.3)), S))
            out.append([cap, Rs, 0.3] + [f"{x:.4f}" for x in rf] + [f"{x:.2f}" for x in tl])
            print(f"{Rs:5d} | " + " ".join(f"{x:9.3f}" for x in rf) + f" | TL {tl[2]:.1f} {tl[3]:.1f}")
    print("\ncap 160K -- areal mass at fixed Rs (limp screen: Rs in parallel with j.w.m)")
    for Rs in (200, 900):
        for m in (0.1, 0.2, 0.3, 0.5, 1.0):
            rf, tl = rows(compute_wall(stack(160, Fabric(Rs=float(Rs), areal_mass=m)), S))
            out.append([160, Rs, m] + [f"{x:.4f}" for x in rf] + [f"{x:.2f}" for x in tl])
            print(f"Rs {Rs:4d} m {m:.1f} | " + " ".join(f"{x:9.3f}" for x in rf))
    with open(OUT / "fabric_sweep.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(hdr); w.writerows(out)
    print("\nwrote", OUT / "fabric_sweep.csv")


if __name__ == "__main__":
    main()
