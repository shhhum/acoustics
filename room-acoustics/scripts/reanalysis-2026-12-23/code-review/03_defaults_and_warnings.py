"""Warnings each wall produces; effect of every silent default on the presented wall."""
import csv, json
from common import *
sw = json.loads((OUT.parents[4]/"data/walls/30x200|160x25 winner.json").read_text())
W = {"control A fab1 ply9": stack(160, Fabric(thickness=.001), 9), "presented 160": stack(160), "presented 100": stack(100), "saved winner json": WallStack.model_validate(sw),
     "dense-first (reversed)": stack(160, reverse=True), "schema default": WallStack(), "fabric 3.5 mm": stack(160, Fabric(thickness=.0035))}
for n, w in W.items():
    r = compute_wall(w, S); print(f"\n{n}: Rs {w.fabric.flow_resistance:.0f} ({w.fabric.flow_resistance/AIR.Z0:.2f} rc) sd/rc {r['markers']['total_sigma_d_over_rho_c']:.2f} (fabric not included)\n   ", r["warnings"] or "NO WARNINGS")
print("\nfabric warning threshold = %.0f Pa.s/m = %.2f mm at default sigma" % (2.5*AIR.Z0, 2.5*AIR.Z0/300))
B = [(20,30),(30,50),(50,300),(300,1000),(1000,4000)]; rows = []
def row(n, w):
    r = compute_wall(w, S); f = r["f"]; x = [n]+[round(band(f, r["energy"]["reflected"], *b), 4) for b in B]+[round(tl_oct(r, c), 2) for c in (63., 125., 1000.)]; rows.append(x); print(x)
def ply(**k): return stack(160).model_copy(update={"plywood": Plywood(**{"thickness": .006, **k})})
print("\ncase", [f"refl{a}-{b}" for a,b in B], "TL63 TL125 TL1k")
row("presented (Rs 900, m .3)", stack(160))
row("same cloth as sweeps: Rs 300", stack(160, Fabric(Rs=300)))
row("no fabric", stack(160, Fabric(thickness=0)))
for m in (.1, .26, .9, 1e4): row(f"Rs 900, m {m:g}", stack(160, Fabric(Rs=900, areal_mass=m)))
row("Rs 300, m 1e4 (held rigid)", stack(160, Fabric(Rs=300, areal_mass=1e4)))
row("ply 9 mm", stack(160, ply=9)); row("ply E 2.4 GPa", ply(E=2.4e9)); row("ply E 10.6", ply(E=10.6e9)); row("ply loss .01", ply(loss=.01)); row("ply loss .1", ply(loss=.1)); row("ply limp", ply(model="limp")); row("ply density 500", ply(density=500)); row("ply density 700", ply(density=700))
row("alpha_inf 1.0 both", stack(160, alpha_inf=1.)); row("model jcal", stack(160, model="jcal")); row("model miki", stack(160, model="miki"))
row("d_fibre 6.5um (sigma x1.51)", stack(160, d_fibre=6.5e-6)); row("d_fibre 11.3um (sigma x0.50)", stack(160, d_fibre=11.3e-6))
with open(OUT/"defaults_sensitivity.csv", "w", newline="") as h: csv.writer(h).writerows([["case"]+[f"refl{a}-{b}" for a,b in B]+["TL63","TL125","TL1k"]]+rows)
