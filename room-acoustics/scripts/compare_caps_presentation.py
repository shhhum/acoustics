"""Presentation curves: 160K cap vs 100K cap behind 200 mm of 40K.

Stacks (room -> venue), "bread" = fabric 3 mm + plywood 6 mm:
  160 cap: fabric 3 | 40x200 | 160x25 | ply 6
  100 cap: fabric 3 | 40x200 | 100x25 | ply 6

Outputs reflected energy fraction (venue-backed, field incidence, = 1 - alpha_air)
and field-incidence transmission loss, as PNG + CSV.

Fabric: thickness is the only change from the saved walls, exactly as the Wall tab
would do it (sigma 300 kPa.s/m2 -> Rs = 900 Pa.s/m; areal mass left at 0.3 kg/m2).

Control: first reproduces the recorded 2026-09-03 wall A numbers (fabric 1, ply 9)
and aborts if they do not match.

Run:  cd sim && uv run python ../scripts/compare_caps_presentation.py
Provenance: written 2026-12-06; outputs in docs/research/figures/2026-12-06-cap-160-vs-100/
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from soundroom.config import Fabric, Plywood, RockwoolLayer, WallSolverSettings, WallStack
from soundroom.wall import compute_wall

OUT = Path(__file__).resolve().parent.parent / "docs/research/figures/2026-12-06-cap-160-vs-100"
S = WallSolverSettings(f_min=20, f_max=10000, n_freq=400, n_theta=64)


def stack(cap, fabric_mm, ply_mm):
    return WallStack(
        fabric=Fabric(thickness=fabric_mm / 1000),
        layers=[RockwoolLayer(name="40K", density=40, thickness=0.200),
                RockwoolLayer(name=f"{cap}K", density=cap, thickness=0.025)],
        plywood=Plywood(thickness=ply_mm / 1000),
    )


def band(f, y, lo, hi):
    f, y = np.asarray(f), np.asarray(y)
    return float(np.mean(y[(f >= lo) & (f < hi)]))


def control():
    r = compute_wall(stack(160, 1, 9), S)
    refl = band(r["f"], r["energy"]["reflected"], 50, 300)
    tl125 = dict(zip(r["TL"]["octave"]["f"], r["TL"]["octave"]["field"]))[125.0]
    print(f"control (fabric 1, ply 9, 160 cap): refl 50-300 = {refl:.3f} (recorded 0.269), TL125 = {tl125:.1f} dB (recorded 22.6)")
    return refl, tl125


def main():
    control()
    OUT.mkdir(parents=True, exist_ok=True)
    res = {cap: compute_wall(stack(cap, 3, 6), S) for cap in (160, 100)}
    f = np.array(res[160]["f"])

    with open(OUT / "curves.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["f_hz", "reflected_160", "reflected_100", "transmitted_160", "transmitted_100", "TL_dB_160", "TL_dB_100"])
        for i, fi in enumerate(f):
            w.writerow([f"{fi:.2f}"] + [f"{res[c]['energy'][k][i]:.5f}" for k in ("reflected", "transmitted") for c in (160, 100)]
                       + [f"{res[c]['TL']['field'][i]:.2f}" for c in (160, 100)])

    print("\nband            | refl 160  refl 100 | TL 160   TL 100")
    for lo, hi in [(20, 30), (30, 50), (50, 100), (100, 150), (150, 300), (300, 1000), (1000, 4000)]:
        row = [band(f, res[c]["energy"]["reflected"], lo, hi) for c in (160, 100)] + [band(f, res[c]["TL"]["field"], lo, hi) for c in (160, 100)]
        print(f"{lo:>5}-{hi:<5} Hz  |  {row[0]:.3f}     {row[1]:.3f}   | {row[2]:5.1f}    {row[3]:5.1f}")
    for c in (160, 100):
        print(c, "warnings:", res[c]["warnings"])

    col = {160: "#1f4e79", 100: "#d9822b"}
    lab = {160: "40K × 200 mm + 160K × 25 mm", 100: "40K × 200 mm + 100K × 25 mm"}
    plt.rcParams.update({"font.size": 13, "font.family": "Helvetica Neue", "axes.spines.top": False, "axes.spines.right": False})
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 6), dpi=200)
    for c in (160, 100):
        a1.semilogx(f, 100 * np.array(res[c]["energy"]["reflected"]), color=col[c], lw=2.6, label=lab[c])
        a2.semilogx(f, res[c]["TL"]["field"], color=col[c], lw=2.6, label=lab[c])
    a1.set(title="Reflected back into the room", ylabel="% of incident sound energy", ylim=(0, 100))
    a2.set(title="Transmission loss (room to venue)", ylabel="dB (higher = less leaks out)", ylim=(0, None))
    ticks = [20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
    for a in (a1, a2):
        a.set_xlim(20, 10000)
        a.set_xticks(ticks, [str(t) if t < 1000 else f"{t // 1000}k" for t in ticks])
        a.minorticks_off()
        a.set_xlabel("Frequency (Hz)")
        a.grid(True, color="#e3e3e3", lw=0.8)
        a.set_axisbelow(True)
        a.title.set_fontweight("bold")
    a1.legend(frameon=False, loc="upper right")
    fig.suptitle("Wall: fabric 3 mm | 40K rockwool 200 mm | dense cap 25 mm | plywood 6 mm   (diffuse-field, venue behind)",
                 fontsize=12, color="#555", y=0.02, va="bottom")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(OUT / "reflection_transmission.png")
    print("\nwrote", OUT)


if __name__ == "__main__":
    main()
