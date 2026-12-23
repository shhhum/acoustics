"""Fabric Rs (and mass) sweep on fixed walls, sigma x0.5/1/2, n_freq 400 / n_theta 64. fabric_rs.csv"""
import csv
from common import *
RS = [0, 50, 100, 150, 200, 300, 400, 500, 600, 750, 900, 1200, 1500, 2000]
W = {"40x200|160x25|ply6": ([("w", 40, 200), ("w", 160, 25)], 6), "40x200|100x25|ply6": ([("w", 40, 200), ("w", 100, 25)], 6),
     "30x200|160x25|ply6": ([("w", 30, 200), ("w", 160, 25)], 6), "40x175|160x50|ply6": ([("w", 40, 175), ("w", 160, 50)], 6)}
if __name__ == "__main__":
    control(); out = []
    for n, (L, p) in W.items():
        for sc in (1, .5, 2):
            for m in ((.3,) if sc != 1 else (.3, .1, .5, 1.0)):
                X = np.array([metrics(make_stack(L, p, r, m, sc)) for r in RS])
                print(f"\n{n} sigma x{sc} mass {m}   Rs | {COLS}  mean5")
                for r, x in zip(RS, X):
                    out.append([n, sc, m, r, *np.round(x, 4), round(x[:5].mean(), 4)]); print(f"{r:5d} | {np.round(x,3)} {x[:5].mean():.4f}")
    with open(OUT / "fabric_rs.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["wall", "sigma_scale", "mass", "Rs"] + COLS + ["mean5"]); w.writerows(out)
