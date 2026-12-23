"""Do committed scripts reproduce committed numbers? Can sweep_wall.py reach the chosen wall? Does control() abort?"""
import csv, importlib.util, itertools
from common import *
R = OUT.parents[4]
def load(n): s = importlib.util.spec_from_file_location(n, R/"scripts"/f"{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
sw, cc = load("sweep_wall"), load("compare_caps_presentation")
print("sweep_wall: ply", sw.PLY_MM, "fabric", sw.FAB_MM, "densities", sw.DENS, "| 160 in search:", 160 in sw.DENS, "| ply 9 or 6:", sw.PLY_MM in (6, 9), "| objective: a_lo+0.5*a_mean, wools split equally")
rows = list(csv.reader(open(R/"docs/research/figures/2026-12-06-cap-160-vs-100/curves.csv")))[1:]; c = np.array(rows, float)
for k, cap in enumerate((160, 100)):
    r = compute_wall(stack(cap), S); print(f"curves.csv cap {cap}: max |d refl| {np.max(abs(c[:,1+k]-r['energy']['reflected'])):.1e}, max |d TL| {np.max(abs(c[:,5+k]-r['TL']['field'])):.1e} dB")
real = cc.compute_wall
def broken(*a): r = real(*a); r["energy"]["reflected"] = [0.9]*len(r["f"]); return r
cc.compute_wall = broken
try: cc.control(); print("control() with a deliberately broken engine (refl 0.9): DID NOT ABORT")
except BaseException as e: print("control() aborted", e)
P = lambda ls, ply=9: compute_wall(WallStack(fabric=Fabric(thickness=.001), layers=ls, plywood=Plywood(thickness=ply/1000)), S)
r3, r4, c160, g = RockwoolLayer(density=30, thickness=.2), RockwoolLayer(density=40, thickness=.2), RockwoolLayer(density=160, thickness=.025), AirGap(thickness=.015)
for n, ls, d in (("30x200|160x25|g15|ply9", [r3,c160,g], "doc table 0.229 / 23 dB"), ("30x200|g15|160x25|ply9", [r3,g,c160], "doc: mid gap better by .003-.008"), ("30x200|160x25|ply9 (saved wall, no gap)", [r3,c160], "never ranked in doc"), ("40x200|160x25|ply9", [r4,c160], "doc 0.269")):
    r = P(ls); print(f"{n}: refl 50-300 {band(r['f'],r['energy']['reflected'],50,300):.3f} TL63-250 {np.mean([tl_oct(r,x) for x in (63.,125.,250.)]):.1f} | {d}")
print("sweep_wall 250 mm best row (doc: 20x237, 0.48/0.84/0.96, mean 0.86, 20 dB):"); sw.sweep(250)
print("sigma used at 160 kg/m3 %.0f; highest density with a measured sigma in repo data/docs: 100 kg/m3" % (3.18e-9*160**1.53/64e-12))
