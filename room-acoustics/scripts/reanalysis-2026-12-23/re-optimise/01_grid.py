"""Full factorial grid. args: cache dir. 234 mm at sigma x0.5,1,2; 200 and 300 mm at x1.
Caches raw metrics (npz, regenerable, not a deliverable)."""
import sys, time, itertools
from multiprocessing import Pool
from common import *
MAIN = (30, 40, 50, 60, 80, 100); CAPR = (60, 80, 100, 130, 160); CAPT = (12.5, 25, 37.5, 50, 75)
PLY = (6, 9, 12, 18); G = (0, 25, 50, 100)
GAPS = [g for g in itertools.product(G, G, G) if sum(g) <= 100]   # front, middle, back
RS = (0, 50, 100, 200, 300, 400, 500, 600, 750, 900, 1200, 1500, 2000); MASS = (.1, .2, .3, .5, 1.0)
FABS = [(r, m) for r in RS for m in MASS]

def stacks(depth):
    """rows: main_rho, main_mm, cap_rho, cap_mm, order(0=main to room), gf, gm, gb, ply"""
    out = []
    for mr in MAIN:
        for cr, ct in [(0, 0)] + list(itertools.product(CAPR, CAPT)):
            for o in ((0, 1) if ct else (0,)):
                for g in GAPS:
                    if ct == 0 and g[1] > 0: continue
                    for p in PLY:
                        mm = depth - FAB_ALLOW - p - ct - sum(g)
                        if mm >= 25: out.append((mr, mm, cr, ct, o, *g, p))
    return np.array(out, float)

def layers_of(s):
    mr, mm, cr, ct, o, gf, gm, gb, p = s
    a, b = ("w", mr, mm), ("w", cr, ct)
    if o: a, b = b, a
    return [("g", gf), a, ("g", gm), b, ("g", gb)]

def _job(a):
    s, sc = a
    return fast(layers_of(s), s[-1], FABS, sc).astype(np.float32)

if __name__ == "__main__":
    control(); check_fast(); cache = Path(sys.argv[1])
    with Pool() as P:
        for depth, sc in [(234, 1), (234, .5), (234, 2), (200, 1), (300, 1)]:
            t = time.time(); S = stacks(depth)
            M = np.stack(P.map(_job, [(s, sc) for s in S], chunksize=64))
            assert np.isfinite(M).all() and M[..., :5].min() >= 0 and M[..., :5].max() <= 1
            np.savez(cache / f"grid_{depth}_{sc}.npz", S=S, M=M)
            print(depth, sc, M.shape, "designs", M.shape[0] * M.shape[1], f"{time.time()-t:.0f}s", flush=True)
