"""Figures from the CSVs, plus the plywood-thickness check at fixed 234 mm (ply.csv)."""
import csv
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import *
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "text.color": "#191919", "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666", "axes.edgecolor": "#cccccc"})
rd = lambda n: list(csv.DictReader(open(OUT / n)))
fr = [r for r in rd("fabric_rs.csv") if r["wall"] == "40x200|160x25|ply6" and float(r["mass"]) == .3]
fig, ax = plt.subplots(1, 5, figsize=(15, 3.9), sharey=False, dpi=160)
for a, c, t in zip(ax, COLS[:5], ["30-50 Hz", "50-100 Hz", "100-300 Hz", "300-1k Hz", "1-4k Hz"]):
    g = {s: np.array([(float(r["Rs"]), float(r[c])) for r in fr if float(r["sigma_scale"]) == s]) for s in (1, .5, 2)}
    a.axvspan(300, 500, color="#eeeeee", lw=0)
    E = np.array([g[k][:, 1] for k in g]); a.fill_between(g[1][:, 0], E.min(0), E.max(0), color="#257de0", alpha=.18, lw=0)
    a.plot(*g[1].T, color="#257de0", lw=2); a.plot(900, g[1][g[1][:, 0] == 900][0, 1], "o", ms=8, color="#f47230", mec="white", mew=2)
    a.set_title(t, loc="left", fontsize=11, fontweight="bold"); a.set_xlim(0, 2000); a.grid(axis="y", color="#eeeeee"); a.set_axisbelow(True); a.set_xlabel("fabric Rs (Pa.s/m)")
    lo, hi = a.get_ylim(); m = (lo + hi) / 2; h = max(hi - lo, .34); a.set_ylim(max(0, m - h / 2), max(0, m - h / 2) + h)
ax[0].set_ylabel("reflected fraction")
fig.suptitle("Reflected energy vs fabric resistance: 40K x 200 | 160K x 25 | ply 6, 0.3 kg/m2.  Shading = envelope of rockwool sigma x0.5, x1, x2; dot = as presented; grey = recommended Rs", fontsize=10.5, x=.01, ha="left")
fig.tight_layout(rect=(0, 0, 1, .98)); fig.savefig(OUT / "fabric_rs.png"); plt.close(fig)
P = rd("pareto_234.csv"); x = np.array([float(r["TL31_125"]) for r in P]); y = np.array([float(r["r50_300"]) for r in P])
fig, a = plt.subplots(figsize=(8.5, 6), dpi=160); a.scatter(x, y, s=9, color="#c4c4c4", lw=0, label="epsilon-Pareto designs (6 objectives)")
F1 = {r["design"]: r for r in rd("finalists.csv") if r["sigma_case"] == "x1"}
for k, l, c, dx, dy in [("P160 p", "presented, 160 cap", "#f47230", 8, 6), ("P100 p", "presented, 100 cap", "#f47230", -8, 8), ("Saved", "saved winner", "#257de0", 8, 4), ("T2", "30x187.5 | 160x37.5, Rs400", "#257de0", 8, -10), ("T1", "30x200 | 160x25, Rs400", "#257de0", -8, -12), ("B1", "40x175 | 160x50, Rs400", "#257de0", 8, 4)]:
    r = next(v for n, v in F1.items() if n.startswith(k)); p = float(r["TL31_125"]), float(r["r50_300"])
    a.plot(*p, "o", ms=9, color=c, mec="white", mew=2, zorder=3); a.annotate(l, p, xytext=(dx, dy), textcoords="offset points", ha="left" if dx > 0 else "right", fontsize=9.5)
a.set_xlim(6, 26); a.set_ylim(.17, .40); a.grid(color="#eeeeee"); a.set_axisbelow(True)
a.set_xlabel("mean TL 31.5-125 Hz (dB), rigid-frame model"); a.set_ylabel("reflected fraction, 50-300 Hz"); a.legend(frameon=False, loc="upper left", fontsize=9.5)
a.set_title("234 mm walls: bass reflection against bass isolation (two of six objectives)", loc="left", fontsize=11, fontweight="bold")
fig.tight_layout(); fig.savefig(OUT / "pareto_234.png")
print("ply at fixed 234 mm, 40K main | 160x25, Rs400: ply,", COLS, "TL octaves 125 250 500 1k"); out = []
for p in (6, 9, 12, 18):
    st = make_stack([("w", 40, 231 - p - 25), ("w", 160, 25)], p, 400, .3); r = compute_wall(st, FINE); o = dict(zip(r["TL"]["octave"]["f"], r["TL"]["octave"]["field"]))
    out.append([p, *np.round(metrics(st), 3), *[round(o[k], 1) for k in (125., 250., 500., 1000.)]]); print(out[-1])
with open(OUT / "ply.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["ply_mm"] + COLS + ["TLoct125", "TLoct250", "TLoct500", "TLoct1k"]); w.writerows(out)
