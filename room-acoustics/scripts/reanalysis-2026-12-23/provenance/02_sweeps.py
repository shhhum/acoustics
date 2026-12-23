"""Regenerate the 2026-09-01/03 rankings (supersets where the original enumeration is not recorded) and the margins."""
import csv, contextlib, io, runpy, sys
import numpy as np
from common import *
control()
F = Fast(); f = F.f
# coarse grid (96 pts 20-1000 Hz, 32 angles) vs compute_wall
for L in [((40,200),(160,25)), ((30,200),(0,15),(160,25)), ((20,200),(140,40))]:
    a, b = bm(f, F.refl(L), 50, 300), metrics(wall(L))["lo"]; assert abs(a-b) < .003, (L, a, b)
    print(f"fast-engine check {name(L):22s} fast {a:.4f} engine {b:.4f}")
def rank(c, F=F): return sorted(((bm(f, F.refl(s), 50, 300), s) for s in dict.fromkeys(c)), key=lambda x: x[0])
W = csv.writer(open(OUT/"sweep_rankings.csv","w",newline="")); W.writerow("sweep rank stack refl_50_300 refl_20_50 margin_to_best".split())
def show(lab, r, n=12, extra=()):
    print(f"\n== {lab}: {len(r)} stacks; within .005 of best: {sum(x[0]<r[0][0]+.005 for x in r)}; within .01: {sum(x[0]<r[0][0]+.01 for x in r)}; within .02: {sum(x[0]<r[0][0]+.02 for x in r)}")
    for i, (v, s) in enumerate(r):
        W.writerow([lab, i+1, name(s), f"{v:.4f}", f"{bm(f,F.refl(s),20,50):.4f}", f"{v-r[0][0]:.4f}"])
        if i < n or s in extra: print(f"{i+1:5d} {name(s):34s} {v:.4f}  +{v-r[0][0]:.4f}  20-50Hz {bm(f,F.refl(s),20,50):.3f}")

# A. reflection-first 250/ply9: 2 fronts x 3 backs x 4 back depths x 5 gaps + 2 all-light = 122 = documented count
c = [tuple(x for x in ((fr,240-b-g),(0,g),(bk,b)) if x[1]) for fr in (20,30) for bk in (60,100,140) for b in (40,60,80,100) for g in (0,15,25,40,60)] + [((20,240),),((30,240),)]
print("\ncount A =", len(c), "(documented 122)"); show("A refl-first 122", rank(c), 8)
r = rank([((20,240-b),(140,b)) for b in range(5,85,5)]+[((20,240),)]); print("  dense-back thickness, 20+140, no gap:", [(s[-1][1], round(v,4)) for v, s in sorted(r, key=lambda x: x[1][-1][1])])
D6 = (30,40,60,80,100,160)
for tot, n, k, doc in ((200,7,3,322),(250,9,3,1244),(400,15,3,9566)):
    c = [t for s in seqs(D6, n, k) for t in with_gap(s, 15)]
    show(f"B buildable {tot} (gap 15 everywhere; doc count {doc})", rank(c), 6, (((30,25*(n-1)),(160,25),(0,15)),))
nog = list(seqs(D6, 9, 3)); saved, A, B = ((30,200),(160,25)), ((40,200),(160,25)), ((40,175),(160,50))
show("C buildable 225 wool, no gap, light-first", rank(nog), 15, (saved, A, B))
allo = rank(seqs(D6, 9, 3, monotone=False)); show("D same, any order", allo, 5)
print("   best stack that is not light-to-dense:", next((name(s), round(v,4)) for v, s in allo if any(a[0]>b[0] for a, b in zip(s, s[1:]))))
print("   best without 30K:", *[(name(s), round(v,4)) for v, s in rank(nog) if all(d != 30 for d, _ in s)][:3])
for tot, n in ((200,7),(250,9),(400,15)):
    c = [t for s in seqs((40,160), n, 2) for t in with_gap(s, 15)]
    show(f"E 40/160 only {tot}, gap 15", rank(c), 5)
show("F 40/160 only, 225 wool, no gap", rank(seqs((40,160), 9, 2)), 9)
# presented 'bread': Rs 900, ply 6
F9 = Fast(fab=(900.,.3), ply_mm=6); r = rank(nog, F9); print("\n== C re-ranked with the presented fabric/ply (Rs 900, ply 6)")
for i,(v,s) in enumerate(r):
    if i < 8 or s in (saved, A, B): print(f"{i+1:5d} {name(s):30s} {v:.4f} +{v-r[0][0]:.4f}")
r = rank(seqs((40,160), 9, 2), F9); print("   40/160 only:", [(name(s), round(v,4)) for v, s in r[:4]])
# gradient claim: best-case tapers
for lab, ds in (("3-step 30/60/160",(30,60,160)),("5-step 30/40/60/100/160",(30,40,60,100,160))):
    import itertools
    v = sorted((bm(f,F.refl(s),50,150), name(s)) for cut in itertools.combinations(range(1,9),len(ds)-1) for e in [(0,)+cut+(9,)] for s in [tuple((ds[i],25*(e[i+1]-e[i])) for i in range(len(ds)))])
    print(f"gradient {lab}: best split 50-150 = {v[0]}, worst {v[-1]}; sharp 30x200|160x25 = {bm(f,F.refl(saved),50,150):.4f}")
# objective sensitivity: which stack wins if the band changes?
print("\n== winner by objective (225 wool, no gap, fabric 300, ply 9)")
R = {s: F.refl(s) for s in nog}
for set_, lab in ((nog,"6 densities"),(list(seqs((40,160),9,2)),"40/160")):
    for lo, hi in ((20,50),(20,100),(30,100),(50,100),(50,300),(100,300),(20,300)):
        q = sorted((bm(f,R[s],lo,hi), name(s)) for s in set_); g = lambda s: next(v for v,n_ in q if n_==name(s))
        print(f"{lab:12s} {lo}-{hi}: best {q[0][1]} {q[0][0]:.3f} | saved {g(saved) if set_ is nog else float('nan'):.3f} | A {g(A):.3f} | B {g(B):.3f} | worst {q[-1][0]:.3f}")
