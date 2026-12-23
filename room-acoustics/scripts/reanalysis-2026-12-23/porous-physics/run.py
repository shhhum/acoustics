"""All porous-physics audit numbers. cd sim && uv run python ../scripts/reanalysis-2026-12-23/porous-physics/run.py"""
import sys, csv, itertools
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent; ROOT = H.parents[2]
sys.path[:0] = [str(H), str(ROOT / "scripts")]
import indep as I
import compare_caps_presentation as cc
from soundroom import porous, materials as mat
from soundroom.wall import compute_wall
from soundroom.config import WallStack
import json
OUT = ROOT / "docs/research/figures/2026-12-23-reanalysis/porous-physics"
def save(n, rows):
    with open(OUT / n, "w", newline="") as fh: csv.writer(fh).writerows(rows)

print("## 1 control"); refl, tl = cc.control()
assert .2685 <= refl <= .2705 and 22.45 <= tl <= 22.65, "CONTROL FAILED"
fl = lambda rho, limp=False, **k: (lambda f: I.jca(f, I.params(rho, **k), limp))
R2, tau, TL = I.wall(I.F, [(.2, fl(40)), (.025, fl(160))], 300, 9)
r = compute_wall(cc.stack(160, 1, 9), cc.S)
print("own TMM+JCA control 50-300:", round(I.band(R2, 50, 300), 4), " max|dR2| vs code", np.max(abs(R2 - r["energy"]["reflected"])), " max|dTL| dB", np.max(abs(TL - r["TL"]["field"])))
win = json.load(open(ROOT / "data/walls/30x200|160x25 winner.json"))
rw = compute_wall(WallStack(**win), cc.S)["energy"]["reflected"]

print("\n## 2 Zc,k code vs independent, 20-10k"); f = np.geomspace(20, 1e4, 600); rows = [["rho","sigma","model","max_rel_Zc","max_rel_k"]]
rel = lambda a, b: float(np.max(abs(a - b) / abs(b)))
for rho in (30, 40, 100, 160):
    p = mat.jca_from_density(rho); q = I.params(rho)
    for n, a, b in [("jca", porous.jca(f, p), I.jca(f, q)), ("miki", porous.miki(f, p.sigma), I.miki(f, q["s"])),
                    ("db_vs_1970", porous.delany_bazley(f, p.sigma), I.db70(f, q["s"])),
                    ("jca_vs_miki", porous.jca(f, p), I.miki(f, q["s"]))]:
        rows.append([rho, round(p.sigma), n, f"{rel(a[0], b[0]):.2e}", f"{rel(a[1], b[1]):.2e}"]); print(rows[-1])
    print("   f/sigma>0.01 needs f >", round(.01 * p.sigma), "Hz ; rho0 f/sigma>0.01 needs f >", round(.01 * p.sigma / 1.204), "Hz; Lambda um", round(p.Lambda*1e6), "phi", round(p.phi, 4),
          "; limp decoupling sigma phi^2/(2 pi rho1) =", round(p.sigma * p.phi**2 / 2 / np.pi / rho), "Hz")
save("zc_k_comparison.csv", rows)
for R in (60e-6, 100e-6, 200e-6):
    ph = .98; q = dict(s=8*I.ETA/(ph*R*R), phi=ph, a=1., L=R, Lp=R, rho=40)
    a, b = I.jca(f, q), I.zk(f, R, ph); print(f"JCA vs exact circular pores R={R*1e6:.0f}um: max rel Zc {rel(a[0],b[0]):.3f} k {rel(a[1],b[1]):.3f}")

print("\n## 3 sigma vs published table (jochenschulz.me, stone wool rows, fetched 2026-12-23)")
D = [("Knauf KR S",32,9500),("Knauf KR SK",40,10300),("Knauf KR L",50,13800),("Knauf KR M",60,14300),("Termarock 30",30,7000),("Sonorock 035",23,8000),("RW 201",35,10000),("Termarock 40",40,10000),("ProRox SL920/RWA45",40,10000),("Airrock LD",40,10800),("Airrock ND",50,14400),("RW 225",46,16000),("Termarock 50",50,16000),("Airrock HD",70,20700),("RW 221",55,22000),("ProRox SL930/RW3",60,28000),("ProRox SL950/RW4",80,42000),("Termarock 100",100,43000),("ProRox SL960/RW5",100,50000)]
ro = np.array([d[1] for d in D], float); sg = np.array([d[2] for d in D], float)
rb, rs = I.bh(ro) / sg, I.strutt(ro) / sg
save("sigma_published.csv", [["product","rho","sigma_pub","BH8um","BH/pub","Strutt","Strutt/pub"]] + [[d[0], d[1], d[2], round(I.bh(d[1])), round(a,2), round(I.strutt(d[1])), round(b,2)] for d, a, b in zip(D, rb, rs)])
b, a = np.polyfit(np.log(ro), np.log(sg), 1); res = np.exp(np.std(np.log(sg) - a - b*np.log(ro), ddof=2)); fit = lambda r: np.exp(a) * r**b
gd = np.sqrt(np.mean(np.log(rb)))if 0 else np.exp(np.mean(np.log(rb)))
print(f"BH8/pub: geomean {gd:.2f} range {rb.min():.2f}-{rb.max():.2f}; Strutt/pub geomean {np.exp(np.mean(np.log(rs))):.2f} range {rs.min():.2f}-{rs.max():.2f}")
print(f"refit sigma={np.exp(a):.1f}*rho^{b:.2f}, scatter x/{res:.2f}; effective BH d = {8*np.sqrt(gd):.1f} um; max published density {ro.max():.0f}")
for q in (30, 40, 100, 160): print(q, "BH8", round(I.bh(q)), "BH6", round(I.bh(q, 6e-6)), "BH4", round(I.bh(q, 4e-6)), "Strutt", round(I.strutt(q)), "refit", round(fit(q)))

print("\n## 4 sigma scaling: mean reflected")
W = {"saved 30x200|160x25 F300 ply9": (30, 160, 300, 9), "presented 40|160 F900 ply6": (40, 160, 900, 6), "presented 40|100 F900 ply6": (40, 100, 900, 6)}
hdr = ["wall","case"] + [f"R {x}-{y}" for x, y in I.BANDS] + ["TL125oct"]; rows = [hdr]; print(hdr)
def ev(fr, cap, Rs, ply, sf=1, sc=1, limp=False, kf={}, kc={}, sig=I.bh, fn=None):
    m = fn or (lambda rho, s, kw: fl(rho, limp, sigma=s, **kw))
    R, _, T = I.wall(I.F, [(.2, m(fr, sig(fr)*sf, kf)), (.025, m(cap, sig(cap)*sc, kc))], Rs, ply)
    return [round(I.band(R, x, y), 3) for x, y in I.BANDS] + [round(I.band(T, 125/2**.5, 125*2**.5), 1)]
mk = lambda rho, s, kw: (lambda f: I.miki(f, s))
for n, w in W.items():
    base = I.params
    cases = {"base": {}, "front x0.5": dict(sf=.5), "front x2": dict(sf=2), "cap x0.5": dict(sc=.5), "cap x2": dict(sc=2), "both x0.5": dict(sf=.5, sc=.5), "both x2": dict(sf=2, sc=2),
             "front x2 cap x0.5": dict(sf=2, sc=.5), "front x0.5 cap x2": dict(sf=.5, sc=2), "both BH d=4um (x4)": dict(sf=4, sc=4), "Strutt": dict(sig=I.strutt), "published refit": dict(sig=fit),
             "limp frame": dict(limp=True), "limp, both x2": dict(limp=True, sf=2, sc=2), "Miki": dict(fn=mk), "Lambda x0.67": dict(kf=dict(lam_mult=.67), kc=dict(lam_mult=.67)), "Lambda x1.5": dict(kf=dict(lam_mult=1.5), kc=dict(lam_mult=1.5)),
             "Lambda' = Lambda": dict(kf=dict(lp_mult=.5), kc=dict(lp_mult=.5)), "alpha_inf 1.1 both": dict(kf=dict(a=1.1), kc=dict(a=1.1)), "phi -0.01": dict(kf=dict(phi=1-w[0]/2600-.01), kc=dict(phi=1-w[1]/2600-.01))}
    for c, kw in cases.items(): rows.append([n, c] + ev(*w, **kw)); print(rows[-1])
save("sigma_sensitivity.csv", rows)
code = {n: s for n, s in zip(W, [rw, compute_wall(cc.stack(160,3,6), cc.S)["energy"]["reflected"], compute_wall(cc.stack(100,3,6), cc.S)["energy"]["reflected"]])}
print("code base for same walls:", {n: [round(I.band(v, x, y), 3) for x, y in I.BANDS] for n, v in code.items()})

print("\n## 5 does the ranking survive? 225 mm of wool+gap, refl 50-300 (R300, ply 9; and R900, ply 6)")
C = {}
for fr in (30, 40):
    C[f"{fr}x225"] = [(.225, fr)]
    for cap, t in itertools.product((100, 160), (.025, .05)): C[f"{fr}x{round((.225-t)*1000)}|{cap}x{int(t*1000)}"] = [(.225-t, fr), (t, cap)]
    for g in (.05, .1): C[f"{fr}x{round((.225-g)*1000)}|gap{int(g*1000)}"] = [(.225-g, fr), (g, 0)]; C[f"{fr}x{round((.2-g)*1000)}|gap{int(g*1000)}|160x25"] = [(.2-g, fr), (g, 0), (.025, 160)]
C["160x25|40x200 (reversed)"] = [(.025, 160), (.2, 40)]
sigs = {"BH8": I.bh, "BH8x0.5": lambda r: .5*I.bh(r), "BH8x2": lambda r: 2*I.bh(r), "BH8x4(d4)": lambda r: 4*I.bh(r), "refit": fit}
hdr = ["fabric/ply","sigma","frame"] + list(C); rows = [hdr]
for (Rs, ply), (sn, sf), limp in itertools.product(((300, 9), (900, 6)), sigs.items(), (False, True)):
    v = [I.band(I.wall(I.F, [(d, "air" if q == 0 else fl(q, limp, sigma=sf(q))) for d, q in L], Rs, ply, nth_tl=8)[0], 50, 300) for L in C.values()]
    rows.append([f"{Rs}/{ply}", sn, "limp" if limp else "rigid"] + [round(x, 3) for x in v]); o = np.argsort(v); k = list(C)
    g = lambda s: round(v[k.index(s)], 3)
    print(rows[-1][:3], "top3:", [(k[i], round(v[i], 3)) for i in o[:3]], "| 30|160:", g("30x200|160x25"), "40|160:", g("40x200|160x25"), "40|100:", g("40x200|100x25"), "40 nocap:", g("40x225"), "rev:", g("160x25|40x200 (reversed)"))
save("ranking.csv", rows)

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), dpi=140)
ax[0].loglog(ro, sg, "o", color="#222", label="published stone wool"); x = np.linspace(20, 170, 100)
for y, l, c in ((I.bh(x), "code: Bies-Hansen d=8 um", "#1f4e79"), (I.strutt(x), "Strutt a=3 um", "#d9822b"), (fit(x), "fit to published", "#3a8f5c")): ax[0].loglog(x, y, label=l, color=c)
ax[0].set(xlabel="density (kg/m3)", ylabel="flow resistivity (Pa s/m2)", title="Flow resistivity: code vs published"); ax[0].legend(frameon=False)
for s, c in ((.5, "#3a8f5c"), (1, "#1f4e79"), (2, "#b03a2e")): ax[1].semilogx(I.F, I.wall(I.F, [(.2, fl(40, sigma=s*I.bh(40))), (.025, fl(160, sigma=s*I.bh(160)))], 900, 6)[0], color=c, label=f"sigma x{s}")
ax[1].semilogx(I.F, I.wall(I.F, [(.2, fl(40, True)), (.025, fl(160, True))], 900, 6)[0], "--", color="#1f4e79", label="x1, limp frame")
ax[1].set(xlabel="Hz", ylabel="reflected fraction", ylim=(0, 1), title="Presented wall 40|160"); ax[1].legend(frameon=False); fig.tight_layout(); fig.savefig(OUT / "summary.png")
