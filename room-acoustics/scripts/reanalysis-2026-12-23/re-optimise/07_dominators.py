"""List every grid design that dominates each presented wall (sigma x1). arg: cache dir."""
import sys, importlib
from common import *
g = importlib.import_module("01_grid"); p3 = importlib.import_module("03_pareto"); z = np.load(Path(sys.argv[1]) / "grid_234_1.npz"); S, M = z["S"], z["M"]
for n in ("presented 160 cap", "presented 100 cap", "saved winner"):
    L, p, r, m = REFS[n]; v = fast(L, p, [(r, m)])[0]
    d = np.argwhere((M[..., :5] <= v[:5] + 1e-6).all(-1) & (M[..., 5] >= v[5] - 1e-6))
    print(n, len(d), "main densities:", {k: int((S[d[:, 0], 0] == k).sum()) for k in np.unique(S[d[:, 0], 0])} if len(d) else "")
    if len(d) < 20:
        for i, j in d: print("  ", p3.lab(S[i], g.FABS[j]), np.round(M[i, j], 3))
