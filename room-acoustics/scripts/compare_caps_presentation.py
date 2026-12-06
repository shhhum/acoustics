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

    plot_en(f, res)
    plot_zh_tw(f, res)
    print("\nwrote", OUT)


COL = {160: "#1f4e79", 100: "#d9822b"}
LAB = {160: "40K × 200 mm + 160K × 25 mm", 100: "40K × 200 mm + 100K × 25 mm"}
TICKS = [20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]


def _style(axes):
    for a in axes:
        a.set_xlim(20, 10000)
        a.set_xticks(TICKS, [str(t) if t < 1000 else f"{t // 1000}k" for t in TICKS])
        a.minorticks_off()
        a.grid(True, color="#e3e3e3", lw=0.8)
        a.set_axisbelow(True)
        a.title.set_fontweight("bold")


def _curves(a1, a2, f, res):
    for c in (160, 100):
        a1.semilogx(f, 100 * np.array(res[c]["energy"]["reflected"]), color=COL[c], lw=2.6, label=LAB[c])
        a2.semilogx(f, res[c]["TL"]["field"], color=COL[c], lw=2.6, label=LAB[c])
    a1.set_ylim(0, 100)
    a2.set_ylim(0, None)


def plot_en(f, res):
    """Side by side, English."""
    plt.rcParams.update({"font.size": 13, "font.family": "Helvetica Neue", "axes.spines.top": False, "axes.spines.right": False})
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(15, 6), dpi=200)
    _curves(a1, a2, f, res)
    a1.set(title="Reflected back into the room", ylabel="% of incident sound energy", xlabel="Frequency (Hz)")
    a2.set(title="Transmission loss (room to venue)", ylabel="dB (higher = less leaks out)", xlabel="Frequency (Hz)")
    _style((a1, a2))
    a1.legend(frameon=False, loc="upper right")
    fig.suptitle("Wall: fabric 3 mm | 40K rockwool 200 mm | dense cap 25 mm | plywood 6 mm   (diffuse-field, venue behind)",
                 fontsize=12, color="#555", y=0.02, va="bottom")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(OUT / "reflection_transmission.png")
    fig.savefig(OUT / "reflection_transmission_transparent.png", transparent=True)
    plt.close(fig)


def plot_zh_tw(f, res):
    """Stacked, shared x-axis, Traditional Chinese (added 2026-12-06 for the presentation)."""
    plt.rcParams.update({"font.size": 13, "font.family": ["PingFang TC", "Heiti TC", "Arial Unicode MS"],
                         "axes.unicode_minus": False, "axes.spines.top": False, "axes.spines.right": False})
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 10.5), dpi=200, sharex=True)
    _curves(a1, a2, f, res)
    a1.set(title="反射回室內的聲能", ylabel="佔入射聲能比例（%）")
    a2.set(title="穿透損失（室內 → 場館）", ylabel="dB（越高＝外洩越少）", xlabel="頻率（Hz）")
    _style((a1, a2))
    a1.tick_params(labelbottom=True)
    a1.legend(frameon=False, loc="upper right")
    fig.align_ylabels((a1, a2))
    fig.suptitle("牆體：布料 3 mm｜40K 岩棉 200 mm｜高密度背層 25 mm｜夾板 6 mm（擴散聲場入射，牆後為場館空間）",
                 fontsize=11, color="#555", y=0.012, va="bottom")
    fig.tight_layout(rect=(0, 0.035, 1, 1), h_pad=2.0)
    fig.savefig(OUT / "reflection_transmission_zh-TW.png")
    fig.savefig(OUT / "reflection_transmission_zh-TW_transparent.png", transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    main()
