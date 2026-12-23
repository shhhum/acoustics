"""234 mm: epsilon-Pareto set (0.01 in energy, 0.5 dB in TL), position of reference walls,
restricted (40K main, 100/160 cap, buildable) study, sigma x0.5/x2 re-optimisation.
Writes pareto_234.csv, dominance.csv, best_by_rule.csv."""
import sys, csv, importlib
from common import *
g01 = importlib.import_module("01_grid"); e02 = None
FABS = np.array(g01.FABS); cache = Path(sys.argv[1])
EPS = np.array([.01] * 5 + [.5])
def lab(s, q):
    mr, mm, cr, ct, o, gf, gm, gb, p = s
    a, b = f"{mr:g}x{mm:g}", (f"{cr:g}x{ct:g}" if ct else "")
    if o: a, b = b, a
    return " | ".join(x for x in [f"Rs{q[0]:g} m{q[1]:g}", f"gap{gf:g}" if gf else "", a, f"gap{gm:g}" if gm else "", b, f"gap{gb:g}" if gb else "", f"ply{p:g}"] if x)
def cost(M): C = M[..., :6].copy(); C[..., 5] *= -1; return C
def eps_front(M):
    C = np.floor(cost(M).reshape(-1, 6) / EPS + 1e-6).astype(np.int16)
    U, idx = np.unique(C, axis=0, return_index=True)
    order = np.argsort(U.sum(1), kind="stable"); U, idx = U[order], idx[order]
    keep = []
    alive = np.arange(len(U))
    while len(alive):
        i = alive[0]; keep.append(idx[i])
        alive = alive[~(U[alive] >= U[i]).all(1)]
    return np.array(keep), len(U)
if __name__ == "__main__":
    control()
    G = {sc: np.load(cache / f"grid_234_{sc}.npz") for sc in ("1", "0.5", "2")}
    S = G["1"]["S"]; M = {k: g["M"] for k, g in G.items()}; m1 = M["1"]; nF = len(FABS)
    k, nu = eps_front(m1); a, b = np.unravel_index(k, m1.shape[:2])
    print(f"{m1.shape[0]*nF} designs -> {nu} distinct eps-cells -> {len(k)} eps-Pareto")
    with open(OUT / "pareto_234.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["design", "main_rho", "main_mm", "cap_rho", "cap_mm", "dense_first", "gap_front", "gap_mid", "gap_back", "ply_mm", "Rs", "mass"] + COLS)
        for i, j in zip(a, b): w.writerow([lab(S[i], FABS[j]), *S[i], *FABS[j], *np.round(m1[i, j], 4)])
    P = S[a]; Q = FABS[b]
    share = lambda x, n: print(f"  front share by {n}: " + ", ".join(f"{v:g}:{100*(x==v).mean():.0f}%" for v in np.unique(x)))
    for n, x in [("main density", P[:, 0]), ("cap mm", P[:, 3]), ("cap density", P[:, 2]), ("dense first", P[:, 4]), ("gap front", P[:, 5]), ("gap mid", P[:, 6]), ("gap back", P[:, 7]), ("ply", P[:, 8]), ("Rs", Q[:, 0]), ("mass", Q[:, 1])]: share(x, n)
    good = (m1[a, b, 7] <= .27)
    print(f"  of which r50_300<=0.27: {good.sum()}")
    P, Q = P[good], Q[good]
    for n, x in [("main density", P[:, 0]), ("cap mm", P[:, 3]), ("dense first", P[:, 4]), ("gap front", P[:, 5]), ("gap mid", P[:, 6]), ("gap back", P[:, 7]), ("ply", P[:, 8]), ("Rs", Q[:, 0])]: share(x, n)
    # dominance
    sets = {"all": np.ones(len(S), bool), "40K main, cap 100/160 or none, order light-first": (S[:, 0] == 40) & np.isin(S[:, 2], (0, 100, 160)) & (S[:, 4] == 0)}
    rows = []
    for n, (L, p, r, m) in REFS.items():
        for sn, sm in sets.items():
            for sc in M:
                v = fast(L, p, [(r, m)], float(sc))[0]
                X = M[sc][sm]; Ss = S[sm]
                d = v[:5] - X[..., :5]; dT = X[..., 5] - v[5]
                dom = (d >= -1e-6).all(-1) & (dT >= -1e-6)
                near = (d >= -.01).all(-1) & (dT >= -.5)
                marg = np.where(dT >= -1e-6, d.min(-1), -9); u = np.unravel_index(marg.argmax(), marg.shape)
                gain = np.where(near, d.sum(-1), -9); g = np.unravel_index(gain.argmax(), gain.shape)
                rows.append([n, sn, sc, int(dom.sum()), round(float(marg.max()), 4), lab(Ss[u[0]], FABS[u[1]]), *np.round(X[u], 3), int(near.sum()), lab(Ss[g[0]], FABS[g[1]]) if near.any() else "", *(np.round(X[g], 3) if near.any() else [""] * 8)])
                print(f"\n{n} | {sn} | sigma x{sc}: ref {np.round(v,3)}\n   dominators {dom.sum()}; largest uniform reflection margin {marg.max():+.4f}: {rows[-1][5]} {np.round(X[u],3)}\n   within tol(0.01,0.5dB) on every objective, biggest total gain: {rows[-1][15]} {np.round(X[g],3) if near.any() else ''}")
    with open(OUT / "dominance.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["reference", "design_space", "sigma_scale", "n_dominators", "max_uniform_reflection_margin", "that_design"] + COLS + ["n_within_tol", "biggest_gain_design"] + COLS); w.writerows(rows)
    # best by rule, per sigma; and regret of picking the nominal optimum
    rules = {"min r50_300": lambda X: X[..., 7], "min mean of 5 bands": lambda X: X[..., :5].mean(-1),
             "min mean of 5, TL>=ref presented160": None, "min r50_300, r1k_4k<=0.08": lambda X: np.where(X[..., 4] <= .08, X[..., 7], 9)}
    R0 = {sc: fast(*REFS["presented 160 cap"][:2], [(900, .3)], float(sc))[0] for sc in M}
    out = []
    for sn, sm in sets.items():
        for rn, fn in rules.items():
            pick = {}
            for sc in M:
                X = M[sc][sm]; val = fn(X) if fn else np.where(X[..., 5] >= R0[sc][5], X[..., :5].mean(-1), 9)
                pick[sc] = np.unravel_index(val.argmin(), val.shape); best = val.min()
                i, j = pick[sc]; n = pick["1"]
                reg = (fn(X)[n] if fn else X[n][:5].mean()) - best
                out.append([sn, rn, sc, lab(S[sm][i], FABS[j]), *np.round(X[i, j], 3), round(float(reg), 4)])
                print(sn[:8], "|", rn, "| x" + sc, "|", *out[-1][3:4], np.round(X[i, j], 3), "nominal pick loses", out[-1][-1])
    # minimax over sigma on mean of 5 and r50_300
        for rn, fn in (("minimax regret, mean of 5", lambda X: X[..., :5].mean(-1)), ("minimax regret, r50_300 with r1k_4k<=0.08", rules["min r50_300, r1k_4k<=0.08"])):
            reg = np.max([fn(M[sc][sm]) - fn(M[sc][sm]).min() for sc in M], axis=0); i, j = np.unravel_index(reg.argmin(), reg.shape)
            out.append([sn, rn, "all", lab(S[sm][i], FABS[j]), *np.round(m1[sm][i, j], 3), round(float(reg.min()), 4)]); print(sn[:8], out[-1])
    with open(OUT / "best_by_rule.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["design_space", "rule", "sigma_scale", "design"] + COLS + ["regret_of_nominal_pick"]); w.writerows(out)
