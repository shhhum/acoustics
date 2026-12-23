"""Is the ranking resolvable given sigma +-50 %? Monte Carlo, factor uniform on [0.5, 1.5]; seed 20261223, N=400."""
import csv
import numpy as np
from collections import Counter
from common import *
control()
D6=(30,40,60,80,100,160); nog=list(seqs(D6,9,3)); s2=list(seqs((40,160),9,2))
saved, A, B = ((30,200),(160,25)), ((40,200),(160,25)), ((40,175),(160,50)); C100=((40,200),(100,25)); u30=((30,225),); u40=((40,225),)
base=mat.sigma_bies_hansen; g=np.geomspace(50,300,28); rng=np.random.default_rng(20261223); N=400
def ev(sig, sets, **k):
    F=Fast(sig, f=g, nt=16, **k); return {s: float(F.refl(s).mean()) for s in sets}
n0=ev(base,nog); print(f"nominal: best {name(min(n0,key=n0.get))} {min(n0.values()):.4f} saved {n0[saved]:.4f} A {n0[A]:.4f} B {n0[B]:.4f} (28-pt band grid)")
rows=[]
for mode in ("common","independent"):
    win=Counter(); win2=Counter(); reg=[]; regA=[]; vals={s:[] for s in (saved,A,B,C100,u30,u40)}
    for _ in range(N):
        u=rng.uniform(.5,1.5) ; k={d:(u if mode=="common" else rng.uniform(.5,1.5)) for d in D6}
        v=ev(lambda d:base(d)*k[d],nog); b=min(v,key=v.get); win[name(b)]+=1; reg.append(v[saved]-v[b])
        b2=min(s2,key=v.get); win2[name(b2)]+=1; regA.append(v[A]-v[b2])
        for s in vals: vals[s].append(v[s])
    V={s:np.array(x) for s,x in vals.items()}; q=lambda x:"/".join(f"{y:.3f}" for y in np.percentile(x,[5,50,95]))
    print(f"\n[{mode}] N={N}, {len(nog)} candidates"); print("  winners:",[(a,f"{100*c/N:.0f}%") for a,c in win.most_common(6)],"distinct",len(win))
    print("  40/160-only winners:",[(a,f"{100*c/N:.0f}%") for a,c in win2.most_common(5)])
    print("  regret of saved winner 5/50/95:",q(reg)," regret of A in 40/160 set:",q(regA))
    for s in V: print(f"  refl50-300 {name(s):16s} 5/50/95 = {q(V[s])}"); rows.append([mode,name(s)]+list(np.round(np.percentile(V[s],[5,50,95]),4)))
    for a,b in ((saved,A),(A,B),(A,C100),(saved,u30),(A,u40)):
        d=V[a]-V[b]; print(f"  {name(a)} minus {name(b)}: 5/50/95 {q(d)}; P(first better) {np.mean(d<0):.2f}"); rows.append([mode,name(a)+" minus "+name(b)]+list(np.round(np.percentile(d,[5,50,95]),4)))
with open(OUT/"sigma_uncertainty.csv","w",newline="") as fh: c=csv.writer(fh); c.writerow("mode quantity p5 p50 p95".split()); c.writerows(rows)
print("\none-at-a-time common factor:")
for k in (.5,.75,1,1.25,1.5):
    v=ev(lambda d:base(d)*k,nog); b=min(v,key=v.get); print(f"  x{k}: best {name(b)} {v[b]:.3f}; saved {v[saved]:.3f}; A {v[A]:.3f}; B {v[B]:.3f}; u30 {v[u30]:.3f}")
v=ev(base,nog,model="miki"); r=sorted(v,key=v.get); print("Miki model, same candidates: best 4",[(name(s),round(v[s],3)) for s in r[:4]],"saved rank",r.index(saved)+1,round(v[saved],3),"A",round(v[A],3),"B",round(v[B],3))
