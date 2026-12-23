"""Finalists at n_freq 400 / n_theta 64 through compute_wall, five sigma cases (common x0.5/x1/x2 and
main/cap independent), paired differences vs the presented 160-cap wall, and a side probe with a LIMP
(moving) wool frame -- outside the 'simulator is correct' brief, to test which conclusions lean on the
rigid-frame assumption. finalists.csv, limp_probe.csv"""
import csv
from common import *
N = lambda *L: list(L); w = lambda r, t: ("w", r, t); g = lambda t: ("g", t)
CAND = {
 "P160 presented: 40x200|160x25|ply6 Rs900": (N(w(40,200), w(160,25)), 6, 900, .3),
 "P100 presented: 40x200|100x25|ply6 Rs900": (N(w(40,200), w(100,25)), 6, 900, .3),
 "P160 with Rs400": (N(w(40,200), w(160,25)), 6, 400, .3),
 "P100 with Rs400": (N(w(40,200), w(100,25)), 6, 400, .3),
 "Saved winner 30x200|160x25|ply9 Rs300 (235 mm)": (N(w(30,200), w(160,25)), 9, 300, .3),
 "B1 40x175|160x50|ply6 Rs400": (N(w(40,175), w(160,50)), 6, 400, .3),
 "B2 gap25|40x175|160x25|ply6 Rs400": (N(g(25), w(40,175), w(160,25)), 6, 400, .3),
 "B3 40x200|gap25|ply6 Rs400 (no cap)": (N(w(40,200), g(25)), 6, 400, .3),
 "B4 40x225|ply6 Rs400 (no cap)": (N(w(40,225)), 6, 400, .3),
 "T1 30x200|160x25|ply6 Rs400": (N(w(30,200), w(160,25)), 6, 400, .3),
 "T2 30x187.5|160x37.5|ply6 Rs400": (N(w(30,187.5), w(160,37.5)), 6, 400, .3),
 "T3 gap25|30x175|160x25|ply6 Rs400": (N(g(25), w(30,175), w(160,25)), 6, 400, .3),
 "T4 30x175|160x50|ply6 Rs400": (N(w(30,175), w(160,50)), 6, 400, .3),
 "X reversed 160x25|40x200|ply6 Rs400": (N(w(160,25), w(40,200)), 6, 400, .3),
 "200mm 40x166|160x25|ply6 Rs400": (N(w(40,166), w(160,25)), 6, 400, .3),
 "300mm 40x266|160x25|ply6 Rs400": (N(w(40,266), w(160,25)), 6, 400, .3),
}
CASES = {"x1": (1, 1), "x0.5": (.5, .5), "x2": (2, 2), "main0.5 cap2": (.5, 2), "main2 cap0.5": (2, .5)}

def limp_metrics(st, s=FINE):
    """Same integrals as compute_wall but each wool layer's rho_eq -> limp-frame value
    (Panneton 2007, from memory): (M rho_eq - rho0^2)/(M + rho_eq - 2 rho0), M = rho_bulk + phi rho0."""
    lay, tab = build_layers(st); new = []
    for L, t in zip(lay, tab):
        if "density" in t:
            Mt = t["density"] + t["phi"] * AIR.rho0
            def fn(f, m=L.model, Mt=Mt):
                Zc, k = m(f); om = 2 * np.pi * np.asarray(f); rho = Zc * k / om; K = Zc * om / k
                rl = (Mt * rho - AIR.rho0**2) / (Mt + rho - 2 * AIR.rho0)
                Z = np.sqrt(rl * K); kk = om * np.sqrt(rl / K)
                return np.where(Z.real < 0, -Z, Z), np.where(kk.imag > 0, -kk, kk)
            L = tmm.FluidLayer(d=L.d, model=fn, name="limp")
        new.append(L)
    f = np.geomspace(s.f_min, s.f_max, s.n_freq); th, wt = tmm.paris_angles(s.n_theta, 78.)
    R = tmm.paris_average(np.abs(tmm.reflection(tmm.surface_impedance(new, f, th, "air"), th))**2, wt)
    T = tmm.field_transmission_loss(new, f, 256, 78.); b = lambda y, lo, hi: float(y[(f >= lo) & (f < hi)].mean())
    return np.array([b(R, *x) for x in RB] + [b(T, 31.5, 125), b(R, 20, 30), b(R, 50, 300)])

if __name__ == "__main__":
    control(); rows = []; X = {}
    for cn, (sm, sc) in CASES.items():
        print(f"\n== {cn}   {COLS} mean5")
        for n, (L, p, r, m) in CAND.items():
            x = metrics(make_stack(L, p, r, m, sm, sc)); X[n, cn] = x
            rows.append([n, cn, *np.round(x, 4), round(x[:5].mean(), 4)]); print(n.ljust(48), np.round(x, 3), f"{x[:5].mean():.4f}")
    with open(OUT / "finalists.csv", "w", newline="") as fh:
        q = csv.writer(fh); q.writerow(["design", "sigma_case"] + COLS + ["mean5"]); q.writerows(rows)
    ref = list(CAND)[0]; print(f"\nPaired difference vs {ref}: min..max over the five sigma cases (reflection: negative = better)")
    for n in list(CAND)[1:]:
        d = np.array([X[n, c] - X[ref, c] for c in CASES]); print(n.ljust(48), "  ".join(f"{a:+.3f}..{b:+.3f}" for a, b in zip(d.min(0)[:6], d.max(0)[:6])))
    ref2 = "P160 with Rs400"; print(f"\nPaired difference vs {ref2}")
    for n in list(CAND):
        d = np.array([X[n, c] - X[ref2, c] for c in CASES]); print(n.ljust(48), "  ".join(f"{a:+.3f}..{b:+.3f}" for a, b in zip(d.min(0)[:6], d.max(0)[:6])))
    print("\n== LIMP-FRAME PROBE (sigma x1)"); lr = []
    for n, (L, p, r, m) in CAND.items():
        x = limp_metrics(make_stack(L, p, r, m)); lr.append([n, *np.round(x, 4), round(x[:5].mean(), 4)]); print(n.ljust(48), np.round(x, 3), f"{x[:5].mean():.4f}")
    for r in (0, 100, 200, 300, 400, 500, 600, 900, 1500):
        x = limp_metrics(make_stack(*CAND[ref][:2], r, .3)); lr.append([f"P160 Rs{r}", *np.round(x, 4), round(x[:5].mean(), 4)]); print(f"P160 limp Rs{r}".ljust(48), np.round(x, 3), f"{x[:5].mean():.4f}")
    big = limp_metrics(make_stack(*CAND[ref][:3], .3)); st = make_stack(*CAND[ref][:3], .3)
    print("decoupling freq sigma*phi^2/(2 pi rho): ", {t["density"]: round(t["sigma"] * t["phi"]**2 / (2 * np.pi * t["density"]), 0) for t in build_layers(st)[1] if "density" in t})
    with open(OUT / "limp_probe.csv", "w", newline="") as fh:
        q = csv.writer(fh); q.writerow(["design"] + COLS + ["mean5"]); q.writerows(lr)
