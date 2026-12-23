"""Exploration: best designs by each stated rule, dominance of reference walls, per grid."""
import sys, importlib
from common import *
g01 = importlib.import_module("01_grid"); FABS = np.array(g01.FABS); cache = Path(sys.argv[1])
np.set_printoptions(linewidth=200, suppress=True, precision=3)
def lab(s, q):
    mr, mm, cr, ct, o, gf, gm, gb, p = s
    a, b = f"{mr:g}x{mm:g}", (f"{cr:g}x{ct:g}" if ct else "")
    if o: a, b = b, a
    return "|".join(x for x in [f"F{q[0]:g}/{q[1]:g}", f"g{gf:g}" if gf else "", a, f"g{gm:g}" if gm else "", b, f"g{gb:g}" if gb else "", f"ply{p:g}"] if x)
def show(S, M, score, n=5, mask=None):
    sc = score(M).copy()
    if mask is not None: sc[~mask] = np.inf
    for i in np.argsort(sc, axis=None)[:n]:
        a, b = np.unravel_index(i, sc.shape); print("  ", lab(S[a], FABS[b]).ljust(46), M[a, b], f"{sc[a,b]:.4f}")
refs = {n: fast(L, p, [(r, m)])[0] for n, (L, p, r, m) in REFS.items()}
print(COLS)
for n, v in refs.items(): print(n.ljust(20), v)
for depth in (234, 200, 300):
    z = np.load(cache / f"grid_{depth}_1.npz"); S, M = z["S"], z["M"]
    print(f"\n#### {depth} mm"); T = M[..., 5]
    print("min r50_300"); show(S, M, lambda M: M[..., 7])
    print("min r50_300 with a cap"); show(S, M, lambda M: M[..., 7], 5, np.repeat((S[:, 3] > 0)[:, None], 65, 1))
    print("min mean of 5 bands"); show(S, M, lambda M: M[..., :5].mean(-1))
    print("min mean of 5, TL>=16.7"); show(S, M, lambda M: M[..., :5].mean(-1), 5, T >= 16.7)
    print("min mean of 5, TL>=16.7, no ply above 9"); show(S, M, lambda M: M[..., :5].mean(-1), 5, (T >= 16.7) & (S[:, -1] <= 9)[:, None])
    print("min r50_300, TL>=20"); show(S, M, lambda M: M[..., 7], 5, T >= 20)
    print("max TL"); show(S, M, lambda M: -M[..., 5], 2)
    if depth != 234: continue
    for n, v in refs.items():
        print("\nREF", n)
        for tag, pm in (("any ply", S[:, -1] > 0), ("ply<=9", S[:, -1] <= 9), ("ply<=6", S[:, -1] <= 6)):
            dm = (M[..., :5] <= v[:5] + 1e-6).all(-1) & (T >= v[5] - 1e-6) & pm[:, None]
            print(tag, "designs at least as good on all six:", dm.sum(), " by layer count nogap/gap:", dm[S[:, 5:8].sum(1) == 0].sum())
            if dm.sum():
                show(S, M, lambda M: M[..., :5].mean(-1), 2, dm)
                print("    best per objective without losing any other:", np.r_[(v[:5] - np.where(dm[..., None], M[..., :5], 9).min((0, 1))), np.where(dm, T, 0).max() - v[5]])
